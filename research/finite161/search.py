"""Optional numerical discovery. Work on a copy to preserve the supplied duals."""
from verify import cases, build, path, frontier, replay
from discover import solve
import gzip
import json
import tempfile
from pathlib import Path

def run(job):
    case,kind=job
    system=build(case,kind)
    output=path(case,kind)
    if case[:4]!=(18,159,0,'cmp'):
        return solve(case,system,output)
    # Fusion was sensitive to row order in this case. Move the new
    # inequalities ahead of the fixed triple count, then undo the permutation.
    r=system[0]
    keys=list(r)
    for key in keys[keys.index(('tri',)):]:
        if key[0]!='p7':
            r[key]=r.pop(key)
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'temp.gz'
        if not solve(case,system,f):
            return False
        with gzip.open(f,'rt') as src:
            _,data=json.load(src)
        lam=dict(zip(r,data[0]))
    data[0]=[lam[key] for key in keys]
    assert replay(case,data,build(case,kind))>0
    with gzip.GzipFile(output,'wb',mtime=0) as z:
        z.write(json.dumps([case,data],separators=(',',':')).encode())
    return True

if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    import eight
    from bundle import SHAPES,envelope
    frontier()
    eight.vectors()
    for shape in SHAPES:
        envelope(*shape)
    with ProcessPoolExecutor(8,mp_context=mp.get_context('fork')) as pool:
        results=list(pool.map(run,cases()))
    assert all(results)
