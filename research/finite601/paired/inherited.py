"""Check the earlier generators and their dependencies before loading them."""
import hashlib
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
prior=Path(__file__).resolve().parents[2]/"finite551"/"residual"
manifest=(prior/"SHA256SUMS").read_bytes()
if hashlib.sha256(manifest).hexdigest()!="b425d1515c286e627f3cbf8a0608f926f153c6717455c7a542b8a184c40e9380":
    raise ValueError("wrong version of residual")
for line in manifest.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((prior/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(prior))
import replay
