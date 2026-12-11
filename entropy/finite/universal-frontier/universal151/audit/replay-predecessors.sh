#!/usr/bin/env bash
set -eu
frontier=$(cd "$(dirname "$0")/../.." && pwd)
for script in size137/check.py marked/check.py sixteen/check.py size139/check.py \
    size139/check_cones.py grouped-cones/check.py higher-ranks/disjoint139/check.py \
    grouped-cones/sixteen141/check.py sixteen151/seventeen141/check.py \
    universal143/check.py universal145/check.py universal147/check.py \
    universal147/higher/check.py sixteen151/check.py sixteen149/check.py
do
    python3 -B "$frontier/$script"
done
