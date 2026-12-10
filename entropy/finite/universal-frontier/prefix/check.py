"""Audit the archived prefix records, optionally repeating each unsharded run."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
BASE = HERE / "../../rank-entropy/large/finite135.cpp"
PATCH = HERE / "prefix149.patch"
LOG = HERE / "prefix.log"
BASE_SHA = "1156c133fb7dabf50423dc53da1278823d96888bf7f1f369c3b15b341fb1143e"
RESULT_SHA = "13176a224c1c7f8e84c4dc5e18a5bd690b245ac584e810122deb0543ce524af8"
PATCH_SHA = "3c1b469f3a5274169ab1dfe6ed36905dfda6439d72ab0a6c26e6fc51a21b8263"
LOG_SHA = "d0ac8c5fcccf400827286caafba2ff2b285237cff2e740269f6be9cd224edfbc"
COUNTS = re.compile(r"n=(\d+) m=(\d+)" + r" (\d+)/(\d+)" * 5)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_hash(path, expected):
    require(hashlib.sha256(path.read_bytes()).hexdigest() == expected,
            f"Unexpected SHA-256 for {path.name}")


def load_runs(path):
    runs = []
    counts = []
    for line in path.read_text().splitlines():
        if line.startswith("PASS "):
            lo, hi, size, last, depth, shard, total = map(int, line.split()[1:])
            require(19 <= lo <= hi <= 74 and 137 <= size == last <= 149
                    and size % 2 == 1 and (depth, shard, total) == (5, 0, 1),
                    f"Unexpected invocation: {line}")
            columns = set()
            for row in counts:
                match = COUNTS.fullmatch(row)
                require(match, f"Malformed count row: {row}")
                n, m, *levels = map(int, match.groups())
                require(m == size and lo <= n <= hi and n not in columns,
                        f"Unexpected parameter pair: {row}")
                columns.add(n)
                require(all(0 <= p <= t for t, p in zip(levels[::2], levels[1::2]))
                        and levels[-1] == 0, f"Unexpected depth counts: {row}")
            output = "\n".join(counts + [line, ""]).encode()
            runs.append(((lo, hi, size, last, depth), output))
            counts = []
        else:
            counts.append(line)
    require(runs and not counts, f"Incomplete log: {path.name}")
    return runs


def scalar_cutoff(size):
    t = (size - 1) // 2
    survivors = [n for n in range(19, t + 1)
                 if (size - n - 1) ** (55 * t) <= size ** (34 * (size - n - 1))]
    return max(survivors, default=18)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true",
                        help="compile and repeat the six new sizes sequentially")
    parser.add_argument("--sanitize", action="store_true",
                        help="enable undefined-behavior checks during --replay")
    args = parser.parse_args()
    if args.sanitize and not args.replay:
        parser.error("--sanitize requires --replay")

    check_hash(BASE, BASE_SHA)
    check_hash(PATCH, PATCH_SHA)
    check_hash(LOG, LOG_SHA)
    records = load_runs(LOG)
    earlier = load_runs(HERE / "../size137/prefix.log")
    require(all(run[0][2] == 137 for run in earlier), "Invalid size-137 source")
    require(all(run[0][2] > 137 for run in records), "Size 137 has its own replay")
    require(55**2 < 55*34 + 34**2, "Invalid rational bound on Phi")

    for size in range(137, 150, 2):
        intervals = [(lo, hi) for (lo, hi, m, _, _), _output in earlier + records
                     if m == size]
        require(intervals, f"Missing size {size}")
        lo = min(lower for lower, _ in intervals)
        t = (size - 1) // 2
        require(all(any(start <= n <= end for start, end in intervals)
                    for n in range(lo, t + 1)), f"Interval gap at size {size}")
        print(f"m={size}  prefix n<={lo-1}  scalar n<={scalar_cutoff(size)}")

    if args.replay:
        with tempfile.TemporaryDirectory() as dest:
            source = Path(dest) / "prefix149.cpp"
            exe = Path(dest) / "prefix149"
            with PATCH.open("rb") as patch:
                subprocess.run(["patch", "-s", "-o", source, BASE], stdin=patch,
                               check=True)
            check_hash(source, RESULT_SHA)
            flags = ["-O3", "-std=c++17"]
            if args.sanitize:
                flags += ["-fsanitize=undefined", "-fno-sanitize-recover=undefined"]
            subprocess.run([os.environ.get("CXX", "g++"), *flags, source, "-o", exe],
                           check=True)
            for invocation, expected in records:
                fresh = subprocess.run([exe, *map(str, invocation)], check=True,
                                       stdout=subprocess.PIPE)
                require(fresh.stdout == expected, f"Replay differed: {invocation}")
        print(f"Replayed {len(records)} complete records")


if __name__ == "__main__":
    main()
