"""Reproduce the deletion and triple reductions in this directory."""
import difflib
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STAGES = {
    "marked-deletion": ["check", "audit", "endpoints"],
    "marked-intervals": ["check", "audit", "endpoints", "normal"],
    "extension-partners": ["check", "audit", "disjoint"],
    "paths": ["check", "audit", "mixed", "upper/check", "upper/disjoint"],
    "disjoint-triples": ["check", "audit"],
    "intersecting-triples": ["singles", "fibres", "check", "audit"],
    "nine-patterns": ["replay"],
    "eight-patterns": ["replay"],
    "six-patterns": ["replay"],
    "host-deletion": ["replay"],
    "interior": ["replay"],
}


def check_files(path):
    for line in (path / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        if hashlib.sha256((path / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Checksum mismatch for {path.name}/{name}")


def compare(path, scripts, name):
    observed = b"".join(
        subprocess.check_output(
            [sys.executable, "-IB", script + ".py"], cwd=path
        )
        for script in scripts
    )
    expected = (path / name).read_bytes()
    if observed != expected:
        sys.stderr.writelines(difflib.unified_diff(
            expected.decode().splitlines(True), observed.decode().splitlines(True),
            fromfile=name, tofile="new output"
        ))
        raise ValueError(f"Output changed for {path.name}/{name}")


def run(stage):
    path = ROOT / stage
    check_files(path)
    compare(path, STAGES[stage], "replay.txt")
    if stage == "disjoint-triples":
        compare(path, ["Frankl-five-disjoint"], "Frankl-five-disjoint-replay.txt")
    if stage in ("host-deletion", "interior"):
        compare(path, ["test_host"], "test_host.txt")
    if stage == "interior":
        compare(path, ["test_inside"], "test_inside.txt")
    print(stage, "PASS", flush=True)


if __name__ == "__main__":
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or later with assertions enabled.")
    for stage in sys.argv[1:] or STAGES:
        if stage not in STAGES:
            raise SystemExit(f"Unknown reduction {stage}")
        run(stage)
