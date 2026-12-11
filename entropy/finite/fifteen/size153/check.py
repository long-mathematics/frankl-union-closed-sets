"""Replay the 153-member cases and earlier multiple-triple certificates on fifteen points."""
from pathlib import Path
import argparse
import gzip
import json
from importlib.util import module_from_spec, spec_from_file_location
import subprocess
import sys

HERE = Path(__file__).resolve().parent

def check_multiple_triples():
    source = HERE.parent / "integer-ranks"
    sys.path.insert(0, str(source))
    spec = spec_from_file_location("integer_rank_check", source / "check.py")
    ranks = module_from_spec(spec)
    spec.loader.exec_module(ranks)
    with gzip.open(source / "certificates.json.gz", "rt") as stream:
        cases = [case for case in json.load(stream) if case[0] == 153 and len(case) == 4]
    assert sorted(ranks.verify(case)[1] for case in cases) == [2, 3, 4]
    with gzip.open(ranks.base.HERE / "certificates.json.gz", "rt") as stream:
        ranks.base.verify(15, 153, 5, (), json.load(stream)["15-153-5"])
    print("Two through five triples at 153 members verified by integer certificates.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--rebuild", action="store_true", help="also regenerate the triple-free CBF with MOSEK Fusion")
    args = p.parse_args()
    if not __debug__:
        p.error("Run with assertions enabled")
    for script, extra in [("zero/check.py", ["--rebuild"] if args.rebuild else []),
                         ("one/check.py", [])]:
        subprocess.run([sys.executable, "-B", HERE / script, *extra], check=True)
    check_multiple_triples()
