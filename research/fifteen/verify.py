"""Replay the fifteen-point reductions above the 601-set theorem."""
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
)
INTERVALS = (
    ("verify_upper", "upper"),
    ("verify", "."),
    ("verify_sections", "second"),
    ("verify_status", "third"),
    ("verify_overlap", "fourth"),
    ("verify_joint", "fifth"),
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
    for folder, source in (("fibres6", "profiles"), ("sixranks", "rank6")):
        check_manifest(prior / folder)
        cpp = prior / folder / (source + ".cpp")
        exe = tmp / source
        subprocess.run(["g++", "-O3", "-std=c++20", "-Wall", "-Wextra",
                        cpp, "-o", exe], check=True)
        output = tmp / (source + ".txt")
        with output.open("wb") as f:
            subprocess.run([exe], stdout=f, check=True)
        outputs.append(output)
    return outputs


def intervals(tmp):
    check_manifest(PAIRED)
    for program, expected in EXAMPLES:
        compare(PAIRED, expected + ".txt", [program + ".py"])
        print(program, "PASS", flush=True)
    args = profiles(tmp)
    # Mathematical inputs from the size theorem and the six-pattern reduction.
    possible = set(range(601, 1416, 2))
    for program, directory in INTERVALS:
        result = compare(PAIRED, directory + "/replay.txt", [program + ".py", *args])
        lo, hi = map(int, re.search(r"^Odd sizes (\d+) to (\d+) ", result, re.M).groups())
        p, q = map(int, re.search(r"^Upper numerator (-?\d+) denominator (\d+)$",
                                  result, re.M).groups())
        assert q > 0 and lo <= hi and lo % 2 == hi % 2 == 1
        removed = {m for m in possible if lo <= m <= hi and m*q > p}
        assert removed
        possible.difference_update(removed)
        print(program, "PASS", len(removed), "odd sizes excluded,", len(possible),
              "left", flush=True)
    assert possible == set(range(601, 634, 2))
    print("All odd sizes above 633 through 1415 excluded")


if __name__ == "__main__":
    if not __debug__ or sys.version_info < (3, 11):
        raise SystemExit("Use Python 3.11 or later with assertions enabled.")
    mode = sys.argv[1:]
    if mode not in ([], ["reductions"], ["intervals"]):
        raise SystemExit("Use no argument, reductions, or intervals.")
    with tempfile.TemporaryDirectory() as work:
        if not mode or mode == ["reductions"]:
            reductions(Path(work))
        if not mode or mode == ["intervals"]:
            intervals(Path(work))
