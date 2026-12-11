#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'import sys; sys.exit(0 if __debug__ else "Enable Python assertions")'
check_result() {
    python3 -B "$1" | diff -u "$2" -
    echo "Passed $1"
}
check_result check_intervals.py checks6.txt
check_result checks7.py checks7.txt
check_result checks_lines.py checks_lines.txt
check_result checks_bounds.py checks_bounds.txt
check_result check_transfer.py checks_transfer.txt
check_result check_five.py checks_five.txt
check_result check_local_lines.py checks_local_lines.txt
