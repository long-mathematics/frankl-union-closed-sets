"""Cross-check the strongest balanced split table and exercise a rejection."""
from pathlib import Path
import sys
import gzip
import json
from itertools import combinations

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import eight
from exact import replay


def check_eight():
    # Each nonempty generated proper row is supported by the selected sides
    # it contains. The union of all such sides must give the row itself.
    # This test does not incrementally form union closures.
    sides = [x for x in range(128) if x.bit_count()==4]
    eligible = [x for x in range(1,256) if x.bit_count()>=4]
    all_sides = sides+[255^x for x in sides]
    cover = {x: [sum(1 << j for j,a in enumerate(all_sides)
                    if a & x == a and a >> i & 1)
                 for i in range(8) if x >> i & 1] for x in eligible}
    size = {a:sum(1 << x for x in eligible if x.bit_count()==a) for a in range(4,9)}
    neighbors = {a:sum(1 << b for b in eligible if a | b == 255) for a in eligible}
    exact = set(eight.vectors())
    for p in range(1,6):
        verified = set()
        reference = {r[1:] for r in exact if r[0]==p}
        for more in combinations(range(1,35),p-1):
            h = 1+sum(1 << j for j in more)
            h |= h << 35
            rows = [x for x in eligible if all(h & c for c in cover[x])]
            present = sum(1 << x for x in rows)
            y = {i:[] for i in range(4,9)}
            for x in rows:
                y[x.bit_count()].append(neighbors[x] & present)
            v = tuple(sum((m & size[b]).bit_count() for m in y[a]) for a,b in eight.bins())
            assert any(all(i<=j for i,j in zip(w,v)) for w in reference), (p,v)
            if v in reference:
                verified.add(v)
        assert verified == reference
        print("Balanced splits",p,"minimal vectors reproduced",len(verified),flush=True)
    assert [r for r in exact if r[0]==0] == [(0,)*(1+len(eight.bins()))]


def rejection():
    path = ROOT/'certs'/'18-157-2-cmp-3-32-410.gz'
    with gzip.open(path,'rt') as f:
        case, data = json.load(f)
    assert replay(case,data)>0
    data[0] = [0]*len(data[0])
    assert replay(case,data)<=0
    print("Tightest universal certificate passed. Clearing its row weights failed as expected.")


if __name__ == '__main__':
    check_eight()
    rejection()
