"""Extend the finite521 tree over a single size interval. Standard library only."""
import hashlib, json, runpy, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

if not __debug__:
    raise RuntimeError('Enable assertions')
here = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve()
manifest = (root/'SHA256SUMS').read_bytes()
assert hashlib.sha256(manifest).hexdigest() == '7060e88f4064f4fa0033e96c9c4ef239abdea4e2411cf06d1cb33881ebe5204f'
for line in manifest.decode().splitlines():
    digest, name = line.split()
    assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest, name
sys.path[:0] = [str(root), str(here)]
from replay import check, walk, tables
import newscalar, strong

# Allow up to 299 points, retaining the pinned implementation otherwise.
source = (root/'check.py').read_text()
assert source.count('adj+=244*min') == 1
exec(compile(source.replace('adj+=244*min','adj+=284*min'),str(root/'check.py'),'exec'),vars(check))
check.suffix = strong.test
import gramcheck
first_new = len(check.rates)
extra=[[402,403,5940,26300,480,508655,553841,222,229,900],[403,404,5940,26300,480,553841,599027,222,229,900],[404,405,5940,26300,480,599027,644213,222,229,900],[395,396,5410,25800,400,340225,374883,219,224,650]]
check.rates.extend(extra)

def verify(leaf):
    box, node = leaf
    code = check.cell(box, node, [(15,521,549)], meshes=(4000,))
    assert code in (0,1,4,11), (box,code)
    return code

if __name__ == '__main__':
    tree = json.loads((root/'sizes.json').read_text())
    patch = json.loads((here/'patch.json').read_text())
    raw = list(walk([0,500,70,1000,0,500],tree))
    base = [v for v in raw if v is not None]
    assert len(base)==1090 and raw.count(None)==49
    leaves = []
    for j,(box,node) in enumerate(base):
        leaves.extend(walk(box,patch.pop(str(j),node)))
    assert not patch and None not in leaves
    assert check.rates[:164] == tables.a + tables.b + tables.c
    parents = list(range(164))
    for i,row in enumerate(tables.c):
        parents.extend([104+i]*(230-row[8]))
    used = {parents[m-2] for _,(m,vec) in leaves if 2<=m<first_new+2}
    assert used <= set(tables.used())
    print('Comparison parents',len(used),'leaves',len(leaves),flush=True)
    added = sorted({m-2-first_new for _,(m,vec) in leaves if m>=first_new+2})
    newscalar.prove()
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        for row in pool.map(gramcheck.verify,[extra[i] for i in added]):
            print('Gram comparison',*row,flush=True)
        results = Counter(pool.map(verify,leaves))
    print('Passed 521 through 549',sorted(results.items()),flush=True)
    runpy.run_path(str(here/'freefive.py'),run_name='__main__')
