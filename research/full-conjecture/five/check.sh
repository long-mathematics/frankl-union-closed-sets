#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra -pedantic verify.cpp -o "$tmp/check"
python3 -EBs cases.py >"$tmp/cases"
"$tmp/check" <"$tmp/cases" | tee "$tmp/log"
diff -u replay.txt "$tmp/log"
g++ -std=c++17 -O3 -Wall -Wextra -pedantic endgame.cpp -o "$tmp/endgame"
"$tmp/endgame" | tee "$tmp/endgame-log"
diff -u endgame.txt "$tmp/endgame-log"
