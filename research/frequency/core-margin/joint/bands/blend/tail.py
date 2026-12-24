"""Repeat the joint tail estimates at the updated clock rate."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"tail"))
from check import SHA, B, GAMMA, S, verify_inputs, boxes

if not __debug__ or len(sys.argv) != 2:
    raise SystemExit("Use python3 -IBS tail.py /path/to/certificate.zip")
archive = Path(sys.argv[1])
if sha256(archive.read_bytes()).hexdigest() != SHA:
    raise SystemExit("Unexpected upstream archive")
rate = Q(".000048")
assert rate < Q(".00005")
with TemporaryDirectory() as d, ZipFile(archive) as source:
    source.extractall(d)
    boxes(*verify_inputs(Path(d)), rate=rate)
K = B+GAMMA+Q(".5")
delta, nu = rate/K, 1-Q(".5")/K
bound = (1-S)/(1-delta)
assert delta == Q(2,57875) and nu == Q(889,1389)
assert bound == Q(935723,2314920) > Q(".40421396851")
assert bound-Q(3742892,9259699) > Q(".00000082940")
print("Rate", rate, "delta",delta, "nu", nu, "frequency", bound)
