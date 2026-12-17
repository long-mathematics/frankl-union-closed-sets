"""Check the continuous comparisons used by the parameter tree."""
from pathlib import Path
import sys,json
from concurrent.futures import ProcessPoolExecutor
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import tangent,weighted,gramcheck
def modes(t):
    if t=='skip':return
    if len(t)==3:
        yield from modes(t[1])
        yield from modes(t[2])
    else: yield t[0]
def verify(i):
    if i<15:return tangent.verify(a[i])
    if i<104:return weighted.verify(b[i-15])
    return gramcheck.verify(c[i-104])
a,b,c=(json.loads((here/(f+'.json')).read_text()) for f in ['rates','lines','gram'])
assert (len(a),len(b),len(c))==(15,89,60)
def used():
    indices=set(m-2 for m in modes(json.loads((here/'sizes.json').read_text())) if m>=2)
    parents=list(range(164))
    for i,row in enumerate(c):
        parents.extend([i+104]*(230-row[8]))
    return sorted({parents[j] for j in indices})
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ids=used()
    print('Comparisons',len(ids),flush=True)
    with ProcessPoolExecutor(int(sys.argv[1])) as pool:
        for i,r in zip(ids,pool.map(verify,ids),strict=True):print(i,*r,flush=True)
