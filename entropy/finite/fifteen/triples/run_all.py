"""Replay the fourteen triple-system checks included in this directory."""
from pathlib import Path
import subprocess
import sys


CHECKS = (
    ("verify.py",),
    ("check_expanded.py",),
    ("verify_sharp.py",),
    ("check_sharp_expanded.py",),
    ("sharp_upper.py",),
    ("alternative/verify_local.py",),
    ("verify_base.py",),
    ("layers/verify_p4_layers.py",),
    ("layers/verify_d4_layers.py",),
    ("seventeen/verify_p4_17.py",),
    ("seventeen/verify_d4_17.py",),
    ("seventeen/verify_exterior9.py",),
    ("table6.py",),
    ("classify.py", "--test"),
)


if __name__ == "__main__":
    if sys.version_info < (3, 10) or not __debug__:
        raise SystemExit("Use Python 3.10 or later with assertions enabled.")
    root = Path(__file__).resolve().parent
    for command in CHECKS:
        print("\n---", *command, flush=True)
        subprocess.run([sys.executable, "-B", *command], cwd=root, check=True)
    print(f"PASS {len(CHECKS)} triple-system checks")
