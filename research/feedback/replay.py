"""Replay all new certificates with standard Python, and hulls with C++17."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without Python optimization")
commands = [
    ("ranks", ["proof.py"]),
    ("ranks", ["check_profiles.py"]),
    ("orders", ["star_test.py"]),
    ("caps", ["verify_cap.py", "--quiet"]),
    ("feedback", ["verify.py"]),
    ("feedback", ["verify_joins.py"]),
    ("feedback", ["check_fiber_feedback.py"]),
]
for directory, arguments in commands:
    subprocess.run([sys.executable, "-B", *arguments], cwd=root / directory, check=True)
print("PASS. All rank, star, degree-cap and feedback checks passed.")
