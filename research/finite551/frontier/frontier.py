"""Integer replay against the 551 and 521 drafts. Python 3.10+, no solver."""
import hashlib
import json
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")
here = Path(__file__).resolve().parent
parent = Path(sys.argv[1]).resolve()
manifest = (parent/'SHA256SUMS').read_bytes()
assert hashlib.sha256(manifest).hexdigest() == '9f4048d421f437295fe63ebaa674cd2de12096b47ed2aeb657d3b2b551296978'
for line in manifest.decode().splitlines():
    digest,name = line.split()
    assert hashlib.sha256((parent/name).read_bytes()).hexdigest()==digest

# verify.py checks its own prerequisite manifest on import.
sys.path.insert(0,str(parent))
sys.argv[1] = str(parent.parent/'finite521')
from verify import root, check, walk, tables, gramcheck, strong, first_new, extra
sys.argv[1]=str(parent)
from bounds import S, step, up, mul, roof, el, eu, phi0, tilted
import charge

def replace_once(source, old, new):
    assert source.count(old)==1, old
    return source.replace(old,new)

def load_pinned(module, edits):
    source = Path(module.__file__).read_text()
    for old,new in edits:
        source = replace_once(source,old,new)
    exec(compile(source,module.__file__,'exec'),vars(module))

# Pay the extra dimension cost for the first n-15 additional marks
# explicitly, then take the worse endpoint on the remaining interval.
n = int(sys.argv[3])
end_size = {15:555,16:569,17:583,18:599}[n]
load_pinned(check, [
    ('regions[0][0]==15',f'regions[0][0]=={n}'),
    ('adj+=244*min',f'adj-={n-15}*roof(unit_cost,roof(k*unit,k*unit))\n            adj+={299-n}*min'),
])
load_pinned(gramcheck,[('l<h<=449','l<h<=452')])
load_pinned(strong,[
    ('j*1000,j+4',f'j*1000,j+{n-11}'),
    ('max sum b_j H_j/F_j','max modified loss'),
    ('loss=sum(up(z*sum(b[:j+1]),F[j]) for j,z in enumerate(b))',
     'loss=sum(up(z*z,F[j])+roof(z,sum(b[:j])) for j,z in enumerate(b))'),
    ('def last(box,arr,start,end,terms):','def last(box,arr,start,end,terms,index):'),
    ('2*fu+roof(fu,fu)','2*index*fu+roof(fu,fu)'),
])

def suffix(start,box,arr,terms,N,f,pad,c2,need,end,marks):
    p,q,h,k,w,y=box
    assert (start,end,marks)==(551,end_size,n) and q<=500 and k*end>=2000
    z=up(S**3,start*(h*step)**2)
    A=el(arr[0]+sum(arr[8:]))
    credit=max(mul(S-eu(-j*100*step),A)-roof(j*100*step,z) for j in range(31))
    need-=credit//end
    if need<=0:
        return 4
    H=strong.high(q,k,end,40)
    th=next(a for a in range(15,41) if strong.high(q,k,end,a)>=H and
            (5*H>=need or 4*H+strong.mid(q,k,end,a)>=need))
    if H*5<need:
        bonus=sum(strong.last(box,arr,start,end,terms,index) for index in (1,2))
        assert 5*H+bonus//end>=need,box
    tests=[]
    for r in range(1,6):
        x=need-(5-r)*H
        if x>0:
            D=strong.low(q,up(5000,n-6),th,x,r)
            assert 9*D*step>roof(phi0+1,(1000-p)*step)
            tests.append((D,up(1000,n-10),r))
    for mesh in (10,5,2):
        result=charge.table(box,arr,terms,N,f,pad,c2,tests,mesh)
        if all(r*v[0]>=(need-(5-r)*H)*end for v,(_,_,r) in zip(result,tests,strict=True)):
            return 12 if 5*H<need else 11
    raise AssertionError(box)

check.suffix=suffix
check.rates.extend(extra)
first = len(check.rates)
new = json.loads((here/'extra.json').read_text())
check.rates.extend(new)

def verify_leaf(leaf):
    box,node=leaf
    code=check.cell(box,node,[(n,551,end_size)],meshes=(4000,))
    assert code in (0,1,4,11,12), (box,code)
    return code

def refine(leaves, path):
    data=json.loads(path.read_text())
    result=[]
    for j,(box,node) in enumerate(leaves):
        result.extend(walk(box,data.pop(str(j),node)))
    assert not data and None not in result
    return result

if __name__=='__main__':
    tree=json.loads((root/'sizes.json').read_text())
    raw=list(walk([0,500,70,1000,0,500],tree))
    assert len(raw)==1139 and raw.count(None)==49
    base=refine([l for l in raw if l],parent/'patch.json')
    assert len(base)==1153
    leaves=refine(base,here/f'patch{n}.json')
    modes={m-2 for _,(m,vec) in leaves if m>=2}
    parents=list(range(164))
    for i,row in enumerate(tables.c):
        parents.extend([104+i]*(230-row[8]))
    assert len(parents)==first_new
    used={parents[i] for i in modes if i<first_new}
    assert used<=set(tables.used())
    print('Minimum columns',n,'leaves',len(leaves),'old parents',len(used),flush=True)
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        for result in pool.map(gramcheck.verify,new if n==18 else []):
            print('New Gram',*result,flush=True)
        counts=Counter(pool.map(verify_leaf,leaves))
    print('Passed 551 to',end_size,'with',n,'through 299 columns', sorted(counts.items()))
