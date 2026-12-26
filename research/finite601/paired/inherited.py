"""Check the earlier generators and their dependencies before loading them."""
import hashlib
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
prior=Path(__file__).resolve().parents[2]/"finite551"/"sixranks"
manifest=(prior/"SHA256SUMS").read_bytes()
if hashlib.sha256(manifest).hexdigest()!="bbfeaee12b1d483701d19c3cc80c82a48adff2cb7e577eb7564741a26d82a790":
    raise ValueError("wrong version of sixranks")
for line in manifest.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((prior/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(prior))
import replay
