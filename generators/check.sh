#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'import sys; sys.exit(0 if __debug__ else "Enable Python assertions")'
check_result() {
    python3 "$1" | diff -u "$2" -
    echo "Passed $1"
}
check_result dualgen/verify_cubic.py dualgen/verification_cubic.txt
check_result dualgen/verify_dual.py dualgen/verification.txt
check_result check_root.py verification.txt
check_result girth14/verify.py girth14/verification.txt
check_result plot_bounds.py bounds.svg
