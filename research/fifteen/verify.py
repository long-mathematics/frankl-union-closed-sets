"""Replay the fifteen-point reductions above the 601-set theorem."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAIRED = HERE.parent / "finite601" / "paired"
COMPANIONS = HERE.parent / "finite203" / "companions"
TRIPLES = ROOT / "entropy" / "finite" / "fifteen" / "triples"
PYTHON = (sys.executable, "-IB")
ARCHIVES = {
    "four-certificates": "db8dd5d536a4679adbbaf9b2a187eb07d714f475dcafb702b97bbe4104c4ebba",
    "ten-orders": "fabe2c8f0355eca784d6bfdcffebc1f3e661ecf51c0af7ef3123651cb1a8b931",
    "deletion": "4dd23a9008a90c1982136a249214224283ba8d135a3e9da0b9a4b788d6afbda7",
    "normalized-upper": "9c45fdff5d86a6f34125d701f9d9105586bc1683df9b2513b6f11512e9ba9049",
}
EXAMPLES = (
    ("check_subfaces", "subfaces"),
    ("direct", "direct"),
    ("examples", "examples"),
    ("status_examples", "status_examples"),
    ("overlap_examples", "overlap_examples"),
    ("joint_examples", "joint_examples"),
    ("check_values", "check_values"),
    ("product_examples", "product_examples"),
)
EXTRA_EXAMPLES = (
    ("star_examples", "star_examples"),
    ("entropy_examples", "entropy_examples"),
    ("threshold_examples", "threshold_examples"),
    ("representation_examples", "representation_examples"),
    ("extension_examples", "extension_examples"),
    ("transition_examples", "transition_examples"),
)
INTERVALS = (
    ("verify_upper", "upper"),
    ("verify", "."),
    ("verify_sections", "second"),
    ("verify_status", "third"),
    ("verify_overlap", "fourth"),
    ("verify_joint", "fifth"),
    ("verify_final", "sixth"),
)


def check_digest(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Checksum mismatch for {path}")


def check_manifest(path):
    for line in (path / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        check_digest(path / name, digest)


def compare(path, reference, *commands):
    actual = b"".join(subprocess.check_output([*PYTHON, *cmd], cwd=path)
                      for cmd in commands)
    if (path / reference).read_bytes() != actual:
        raise ValueError(f"Output differs for {path.name}/{reference}")
    return actual.decode()


def reductions(tmp):
    check_manifest(TRIPLES)
    compare(TRIPLES, "replay.txt", ["run_all.py"])
    print("Triple classification PASS", flush=True)
    for tag, digest in ARCHIVES.items():
        archive = COMPANIONS / f"Frankl-{tag}-verification.zip"
        check_digest(archive, digest)
        path = tmp / tag
        with zipfile.ZipFile(archive) as z:
            z.extractall(path)
        check_manifest(path)
        audit = ["check.py", "--audit"] if tag == "four-certificates" else ["audit.py"]
        compare(path, "replay.txt", ["check.py"], audit)
        print(tag, "PASS", flush=True)
    path = HERE / "reductions"
    check_manifest(path)
    compare(path, "replay.txt", ["verify.py"])
    print("Eleven structural reductions PASS", flush=True)


def profiles(tmp):
    prior = HERE.parent / "finite551"
    outputs = []
    programs = (
        ("fibres6", "profiles", "3c24e8236d72cea1724f49f3618a2441ddfa75cf75cb4dd0fa732f83097e1c23"),
        ("sixranks", "rank6", "cd133f0e4cd52b5348ac1205da23a1a57e77e3fcce8e6c5c5113c2a0f4e39ee5"),
    )
    for folder, source, digest in programs:
        check_manifest(prior / folder)
        cpp = prior / folder / (source + ".cpp")
        exe = tmp / source
        subprocess.run(["g++", "-O3", "-std=c++20", "-Wall", "-Wextra",
                        cpp, "-o", exe], check=True)
        output = tmp / (source + ".txt")
        with output.open("wb") as f:
            subprocess.run([exe], stdout=f, check=True)
        check_digest(output, digest)
        print(source, "PASS", len(output.read_bytes().splitlines()), "profiles", flush=True)
        outputs.append(output)
    return outputs


def excluded(result, possible):
    lo, hi = map(int, re.search(r"^Odd sizes (\d+) to (\d+) ", result, re.M).groups())
    p, q = map(int, re.search(r"^Upper numerator (-?\d+) denominator (\d+)$",
                              result, re.M).groups())
    assert q > 0 and lo <= hi and lo % 2 == hi % 2 == 1
    return {m for m in possible if lo <= m <= hi and m*q > p}


def intervals(tmp, jobs, short):
    check_manifest(PAIRED)
    examples = EXAMPLES if short else EXAMPLES + EXTRA_EXAMPLES
    # The arithmetic replays are independent. Apply their conclusions in order.
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        tests = [pool.submit(compare, PAIRED, name + ".txt", [program + ".py"])
                 for program, name in examples]
        for (program, _), task in zip(examples, tests, strict=True):
            task.result()
            print(program, "PASS", flush=True)
        args = profiles(tmp)
        checks = [pool.submit(compare, PAIRED, directory + "/replay.txt",
                              [program + ".py", *args])
                  for program, directory in INTERVALS]
        if not short:
            second = pool.submit(compare, PAIRED, "strengthened/replay.txt",
                                 ["verify_strengthened.py", *args])
    # Mathematical inputs from the size theorem and the six-pattern reduction.
    possible = set(range(601, 1416, 2))
    for (program, _), task in zip(INTERVALS, checks, strict=True):
        removed = excluded(task.result(), possible)
        if program == "verify_final":
            assert possible == set(range(601, 634, 2))
            assert removed == possible
        assert removed
        possible.difference_update(removed)
        print(program, "PASS", len(removed), "odd sizes excluded,", len(possible),
              "left", flush=True)
    assert not possible
    print("All 408 odd sizes from 601 through 1415 excluded", flush=True)
    if not short:
        last = set(range(601, 634, 2))
        assert excluded(second.result(), last) == last
        print("verify_strengthened PASS on the same 17 odd sizes")


if __name__ == "__main__":
    if not __debug__ or sys.version_info < (3, 11):
        raise SystemExit("Use Python 3.11 or later with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", nargs="?", choices=("reductions", "intervals"))
    parser.add_argument("--jobs", type=int, default=1, help="simultaneous interval checks")
    parser.add_argument("--short", action="store_true",
                        help="omit the extra checks for the strengthened certificate")
    options = parser.parse_args()
    if options.jobs < 1:
        parser.error("--jobs must be positive")
    with tempfile.TemporaryDirectory() as work:
        if options.part in (None, "reductions"):
            reductions(Path(work))
        if options.part in (None, "intervals"):
            intervals(Path(work), options.jobs, options.short)
