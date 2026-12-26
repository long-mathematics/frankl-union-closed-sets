"""Joint interpolation of the early SZ clock rows. Run with assertions."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from clock import check as clock
from verify_joint_grid import SCALE, SHA

RATE = Q(".000048")


def early(rows, j, u):
    # j and j+1 are the two possible indices at the outer node.
    # The corresponding half-node must have the same index and entropy.
    return min((1-u)*z+u*w-RATE*min(h,b)
               for k in (0,1)
               for l,h,z in rows[j+k] for a,b,w in rows[6+k]
               if max(l,a) <= min(h,b))


def verify(core, root):
    ar = core.Archive()
    rows = dict(clock.collect(core,root,range(8)))
    for i, table in rows.items():
        assert all(h == a for (_,h,_),(a,_,_) in zip(table,table[1:]))
        print("Table",i,"range",table[0][0],table[-1][1],flush=True)
    other = [z/h for l,h,z in rows[0] if h <= Q(".575") and l != Q(".47")]
    assert len(other) == 74 and min(other) >= RATE
    assert [(l,h) for l,h,_ in rows[0] if l == Q(".47")] == [(Q(".47"),Q(".47666667"))]
    print("Other M rate x 10^11 floored",min(other)*SCALE//1)
    config = [("M-b01c",3,Q(".47"),Q(".471")),
              ("M-b01d",0,Q(".471"),Q(".47666667")),
              ("M-b042",2,Q(".575"),Q(".57725"))]
    lines = (HERE/"coefficients.txt").read_text().splitlines()
    for args,line in zip(config,lines,strict=True):
        diff = clock.corner_rate(core,ar,*args,line)
        assert diff >= (RATE-clock.RATE)*args[-1]
    assert [(l,h) for l,h,_ in rows[1][:2]] == [
        (Q(".58"),Q(".5825")),(Q(".5825"),Q(".585"))]
    _,first,second = (HERE.parent/"clock"/"coefficients.txt").read_text().splitlines()
    for i,(l,h,line) in enumerate([(Q(".58"),clock.CUT,first),(clock.CUT,Q(".585"),second)]):
        diff = clock.corner_rate(core,ar,"R1-b05",i,l,h,line)
        rows[1][i] = (l,h,diff+clock.RATE*h)
    late = min(z-RATE*h for _,h,z in rows[1])
    print("Late surplus x 10^11 floored",late*SCALE//1)
    total = 8*late
    for j in (2,4):
        values = [early(rows,j,Q(k,8)) for k in range(9)]
        average = sum(a+b for a,b in zip(values,values[1:]))/16
        total += average
        print("Early",j,"endpoints x 10^11 floored",[x*SCALE//1 for x in values])
        print("Integral x 10^11 floored",average*SCALE//1)
    assert total > 0
    print("Mean surplus x 10^11 floored",total*SCALE//10)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use python3 -IBS check.py /path/to/certificate.zip")
    archive = Path(sys.argv[1])
    if sha256(archive.read_bytes()).hexdigest() != SHA:
        raise SystemExit("Unexpected upstream archive")
    with TemporaryDirectory() as d, ZipFile(archive) as source:
        source.extractall(d)
        sys.path.insert(0, str(Path(d)/"certificate"))
        import core
        verify(core,Path(d))
