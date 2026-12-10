#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for p in short verify_frequency verify_polynomials verify_scalar; do
    python3 -IB "$p.py"
done
for p in verify_kernel verify_linear verify_quadratic; do
    python3 -IB "$p.py" | diff -u "$p.txt" -
    echo "Passed $p"
done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all tiny.cpp -o "$tmp/tiny"
"$tmp/tiny"
