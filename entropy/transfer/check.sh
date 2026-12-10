#!/usr/bin/env bash
# With no argument, run the checks that do not need the external price file.
set -euo pipefail
if (( $# > 1 )); then echo "Usage: bash $0 [clock0905.json.gz]" >&2; exit 2; fi
if (( $# )); then
    certificate=$(realpath "$1")
fi
cd "$(dirname "$0")"
for p in verify_clusters verify_eight; do
    python3 -IB "$p.py" | diff -u "$p.txt" -
    echo "Passed $p"
done
if (( $# )); then
    for p in verify_prices verify_boost2; do
        python3 -IB "$p.py" "$certificate" | diff -u "$p.txt" -
        echo "Passed $p"
    done
else
    python3 -IB verify_prices.py
    echo "External price and envelope checks skipped. Pass the pinned clock0905.json.gz to run them."
fi
