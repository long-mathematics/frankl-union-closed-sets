#!/usr/bin/env bash
# Arithmetic proofs, archived totals, and a small live run of both C++ verifiers.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'import sys; sys.exit(0 if __debug__ else "Enable Python assertions")'
for program in frequency/verify.py symmetric/verify403.py asymptotic/verify.py; do
    python3 "$program" | diff -u "${program%/*}/verification.txt" -
    echo "Passed $program"
done
python3 -IB frequency/strict_cutoffs.py | diff -u frequency/strict_cutoffs.txt -
echo "Passed the strict maximum-frequency cutoffs"
python3 -IB frequency/check_runner_up.py
python3 finite/check_receipts.py
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for size in 109 111; do
    "${CXX:-g++}" -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all \
        "finite/finite$size.cpp" -o "$temp/run"
    "$temp/run" 16 18 "$size" "$size" 5 > "$temp/actual"
    sed -n "/^n=16 m=$size /,/^PASS 16 18 $size $size 5 0 1$/p" "finite/$size.log" > "$temp/expected"
    diff -u "$temp/expected" "$temp/actual"
    echo "Passed m=$size for 16 <= n <= 18"
done
python3 -IB finite/extended/check_finite.py
bash deletion/check.sh
bash transfer/check.sh "$@"
echo 'Entropy checks passed. The full finite search has a separate replay command.'
