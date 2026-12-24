"""Replace one posterior group on the upper end of M."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import check as bands

RATE = Q(".000048")


def verify(core):
    ar = core.Archive()
    s0,groups,mix = bands.masks(core)
    # Repeat the eight unchanged cases, retaining their wider intervals.
    old = (HERE.parent/"witness.txt").read_text().splitlines()
    assert len(old) == 10
    for k,line in enumerate(old):
        i,j = divmod(k,5)
        if j == 1:
            continue
        values = [Q(int(t),bands.SCALE) for t in line.split()]
        price = bands.prices(values[:4])
        bands.posterior(core,s0,groups[j],mix,price,values[4:-324])
        rate = bands.ordinary(core,ar,i,price,values[-324:])
        assert rate >= RATE
        print("Retained",i,j,"rate x 10^11 floored",rate*bands.SCALE//1,flush=True)
    (start,end,_,_,grid), = groups[1]
    assert (start,end) == (Q(".30"),Q(".305"))
    split = (start+end)/2
    lines = (HERE/"posterior.txt").read_text().splitlines()
    interval = (Q(".57725"),Q(".58"))
    for (l,h),line in zip([(start,split),(split,end)],lines,strict=True):
        z = bands.P/(bands.P+l)
        group = [(l,h,core.log(z).lo,core.log(1-z).lo,grid)]
        values = [Q(int(t),bands.SCALE) for t in line.split()]
        price = bands.prices(values[:4])
        used = bands.posterior(core,s0,group,mix,price,values[4:-324])
        rate = bands.ordinary(core,ar,0,price,values[-324:],interval=interval)
        print("Band",l,h,"mixed uses",used,"rate x 10^11 floored",rate*bands.SCALE//1,flush=True)
        assert rate >= RATE


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use python3 -IBS posterior.py /path/to/certificate.zip")
    archive = Path(sys.argv[1])
    if sha256(archive.read_bytes()).hexdigest() != bands.SHA:
        raise SystemExit("Unexpected upstream archive")
    with TemporaryDirectory() as d, ZipFile(archive) as source:
        source.extractall(d)
        sys.path.insert(0, str(Path(d)/"certificate"))
        import core
        verify(core)
