"""Audit the 87 new finite-search runs. By default rerun one small case."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
LOG_SHA = "dc85f50a6e3f5f47df2bdba03e2e5a08d9ce26055e609f5188f0daa92e8a2afe"
# n_low, n_high, m_low, m_high, shard count. Odd m only.
GROUPS = [
    (13, 14, 95, 95, 1), (13, 13, 97, 97, 1), (14, 48, 97, 97, 1),
    (13, 13, 99, 99, 2), (14, 49, 99, 99, 1), (15, 15, 109, 109, 1),
    (15, 15, 111, 111, 1), (16, 56, 109, 113, 1), (15, 15, 113, 113, 4),
    (16, 57, 115, 115, 1), (15, 15, 115, 115, 72), (16, 58, 117, 117, 1),
]
SHORT = (14, 48, 97, 97, 5, 0, 1)
TOTALS = (30, 30, 1841, 1428, 539268, 176233, 800642561, 168230590, 0, 0)


def require(ok, message):
    if not ok:
        raise SystemExit(f"FAIL {message}")


def audit():
    log = (ROOT / "finite_plus.log").read_text(encoding="ascii")
    lines = iter(log.splitlines())
    runs, rows, covered = {}, {}, set()
    for lo, hi, start, end, parts in GROUPS:
        scope = {(n, m) for n in range(lo, hi + 1) for m in range(start, end + 1, 2)}
        require(covered.isdisjoint(scope), "overlapping groups")
        covered.update(scope)
        for shard in range(parts):
            args = (lo, hi, start, end, 5, shard, parts)
            block, seen = [], set()
            for line in lines:
                block.append(line)
                if line.startswith("PASS "):
                    require(line == "PASS " + " ".join(map(str, args)), line)
                    break
                match = re.fullmatch(r"n=(\d+) m=(\d+)((?: \d+/\d+){5})", line)
                require(match, line)
                key = int(match[1]), int(match[2])
                require(key in scope and key not in seen, line)
                seen.add(key)
                counts = list(map(int, re.findall(r"\d+", match[3])))
                require(all(x >= y for x, y in zip(counts[::2], counts[1::2])), line)
                require(counts[:2] == [1, 1] and counts[4] and counts[-2:] == [0, 0], line)
                if shard == 0:
                    rows[key] = counts
                else:
                    require(key in rows and rows[key][:6] == counts[:6], line)
                    for i in range(6, 10):
                        rows[key][i] += counts[i]
            else:
                require(False, f"missing PASS for {args}")
            if parts > 1:
                require(seen == scope, f"incomplete shard {args}")
            runs[args] = block

    require(len(runs) == 87 and next(lines, None) is None, "wrong run count or trailing text")
    # The baseline covers m <= 93 and n >= 15 through m = 107.
    for minimum, largest in [(13, 99), (15, 115), (16, 117)]:
        for m in range(95, largest + 1, 2):
            for n in range(minimum, m // 2 + 1):
                require((n >= 15 and m <= 107) or (n, m) in covered, f"gap at {(n, m)}")
    require((15, 117) not in covered and len(covered) == 287, "incorrect scope")
    require(tuple(map(sum, zip(*rows.values()))) == TOTALS, "wrong totals")
    require(rows[15, 115][6:8] == [495286108, 110902101], "wrong m=115 totals")
    require(sha256(log.encode("ascii")).hexdigest() == LOG_SHA, "altered archived log")
    print("PASS 87 archived runs, 287 parameter pairs, 30 pairs with printed counts")
    print("Depth four across reported pairs, tested / accepted", TOTALS[6], "/", TOTALS[7])
    return runs


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--replay", action="store_true", help="rerun all 87 commands")
    mode.add_argument("--logs-only", action="store_true", help="skip compilation and all live runs")
    cli.add_argument("-j", "--jobs", type=int, default=4, help="parallel replay workers")
    options = cli.parse_args()
    if options.jobs < 1:
        cli.error("use at least one worker")
    runs = audit()
    if options.logs_only:
        return
    with TemporaryDirectory() as temp:
        exe = Path(temp) / "finite_plus"
        subprocess.run([os.environ.get("CXX", "g++"), "-O3", "-std=c++17",
                        ROOT / "finite_plus.cpp", "-o", exe], check=True)

        def replay(args):
            result = subprocess.run([exe, *map(str, args)], check=True,
                                    stdout=subprocess.PIPE, text=True)
            require(result.stdout.splitlines() == runs[args], f"output differs for {args}")
            print("PASS live run", *args, flush=True)

        with ThreadPoolExecutor(max_workers=options.jobs) as pool:
            list(pool.map(replay, runs if options.replay else [SHORT]))
    print("PASS all 87 live runs" if options.replay else "PASS one live run")


if __name__ == "__main__":
    main()
