#!/usr/bin/env bash
# Work on a temporary copy. The argument is the path to the original mixture directory.
set -euo pipefail
base=$(cd "$(dirname "$0")" && pwd)
src=${1:?Pass the original research/frequency/resampling/mixture directory}
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
mkdir -p "$work/anchor"
cp "$src/check.cpp" "$work/"
cp "$src/anchor/check.py" "$src/anchor/anchor.hpp" "$work/anchor/"
if test -f "$src/anchor/weights.txt.gz"; then
  gzip -dc "$src/anchor/weights.txt.gz" >"$work/anchor/weights"
else
  gzip -dc "$src/anchor/weights.gz" >"$work/anchor/weights"
fi
cd "$work"
sha256sum -c <<'HASH'
99db159553be55b1765b9e7033639deb1acb8f6b24eb38ec9c9deb772f4c5623  check.cpp
cf5546da70dedfd32b6c2dc86086b7aca6be61062ab9d7ace79b0f22d1038607  anchor/check.py
1cb9293199a99b4051d4bed5dd2e36e054bcfc7412906f4890fd95f7698285b1  anchor/anchor.hpp
cefb644283cb05d183e19a1bb5edc43c25e6f661cb052e3d61457f8186d844dd  anchor/weights
HASH
patch -p1 <"$base/envelope.patch"
cp "$base/mix.hpp" .
cd anchor
python3 -IB check.py >tiny
diff -u "$base/tiny.txt" tiny
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -fopenmp -DANCHOR_CERTIFICATE \
    -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all ../check.cpp -o check
OMP_NUM_THREADS=${OMP_NUM_THREADS:-8} ./check <weights | tee result
if test -f "$base/shifted.txt"; then diff -u "$base/shifted.txt" result; fi
