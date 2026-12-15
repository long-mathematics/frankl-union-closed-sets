#!/usr/bin/env bash
# Run from anywhere in a checkout. Use --extension only after verifying finite501.
set -euo pipefail
cd "$(dirname "$0")"
workers=${WORKERS:-8}
python=${PYTHON:-python3}
if [[ $# == 0 ]]; then
    stages=(../finite401 ../finite501/stages/{425,433,441,451,461,471} ../finite501)
elif [[ $# == 1 && $1 == --extension ]]; then
    stages=()
else
    echo "Usage: bash verify.sh [--extension]" >&2
    exit 2
fi

for stage in "${stages[@]}" columns/30 columns/26 columns/25 .; do
    echo "Checking $stage"
    (
        cd "$stage"
        sha256sum --quiet -c SHA256SUMS
        "$python" -IB replay.py "$workers" | diff -u replay.txt -
        case "$stage" in
            ../finite501)
                "$python" -IB coverage.py
                "$python" -IB example.py | diff -u example.txt -
                "$python" -IB Frankl-fixed-entropy.py | diff -u Frankl-fixed-entropy-replay.txt -
                ;;
            columns/30) "$python" -IB trimming.py | diff -u trimming.txt - ;;
            columns/26) "$python" -IB witness.py | diff -u witness.txt - ;;
        esac
    )
done
echo "All selected replays matched."
