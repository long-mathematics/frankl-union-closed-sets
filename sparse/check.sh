#!/usr/bin/env bash
# Short checks only. The full finite replay is described in README.md.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 -c 'import sys; sys.exit(0 if __debug__ else "Enable Python assertions")'
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
python3 endpoint/parameters.py
python3 frequency/check.py
for name in Boundary Sharp Slim
do
  g++ -std=c++17 -O3 -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all "$name.cpp" -o "$temp/$name"
  "$temp/$name" > "$temp/$name.log"
  tail -n 2 "$temp/$name.log"
done
python3 fibers15.py
python3 check_logs.py
python3 milp/test_milp.py
g++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all finite.cpp -o "$temp/finite"
"$temp/finite" 16 54 107 107 5 | diff -u logs/n16_107.log -
echo 'Short checks passed. The full finite search requires the separate replay.'
