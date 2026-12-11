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
check_result projection/every_point.py projection/every_point.log
check_result projection/verify_projection.py projection/verify_projection.txt
check_result projection/verify_degree.py projection/verify_degree.txt
check_result prediction/verify_generators.py prediction/verify_generators.txt
check_result mixed/trees.py mixed/trees.txt
check_result plot_bounds.py bounds.svg
{
    python3 -B two-laws/check.py
    python3 -B two-laws/example.py
} | diff -u two-laws/replay.txt -
echo "Passed the two-law certificates, parameter ranges and cyclic example"
check_result two-laws/plot_ranges.py two-laws/ranges.svg
{
    python3 -B two-laws/refinements/verify_nine.py
    python3 -B two-laws/refinements/verify_triangle.py
} | diff -u two-laws/refinements/replay.txt -
echo "Passed the nine-element and triangle-corrected integer certificates"
