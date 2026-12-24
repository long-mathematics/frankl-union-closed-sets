"""Integer replay for 16 or more columns. Run with Python 3.10 or newer."""
import hashlib
import json
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
prev = Path(sys.argv[1]).resolve()
manifest = (prev/'SHA256SUMS').read_bytes()
assert hashlib.sha256(manifest).hexdigest() == '6ed628242b3f2d4817f29b24732e5969fca33eb73f84a84ffafc65781e485383'
for line in manifest.decode().splitlines():
    digest, name = line.split()
    assert hashlib.sha256((prev/name).read_bytes()).hexdigest() == digest
sys.path.insert(0,str(prev))
sys.argv[1] = str(prev.parent)
sys.argv.append('16')
from frontier import gramcheck, check, walk, refine, root, tables, first_new, strong, charge
sys.argv[1] = str(prev)
sys.argv.pop()
import edge
from functools import lru_cache
six = prev.parent/'six'
pinned=(six/'SHA256SUMS').read_bytes()
assert hashlib.sha256(pinned).hexdigest()=='fe1555d06f5a263c8a057568f37836dbbc5044018efe6c3f2470547061034112'
for line in pinned.decode().splitlines():
    digest,name=line.split()
    assert hashlib.sha256((six/name).read_bytes()).hexdigest()==digest
sys.path.insert(0,str(six))
import edges, quadratic
sys.path.insert(0,str(here))
import ordered, witnesses
from bounds import S, step, up, mul, roof, el, eu, phi0

M = 599
assert eu(693*step)<2*S and 2*693*722>10**6
assert 6*200>=1000 and 7*858>=6000 and 3*667>=2000
assert 350*(38190*20*10-1074**2) > 113*20*10**6
assert 3819*quadratic.S<10000*(2*quadratic.S-quadratic.phi)

@lru_cache(None)
def improved(q,k,th):
    Q=(1000-q)*step
    d=1000*S//(M*k)
    best=quadratic.gain((1000-q)*quadratic.S//1000,1000*quadratic.S//(M*k),
                        120*quadratic.S//1000)*S//quadratic.S
    for i in range(th,120):
        x,y=i*step,(i+1)*step
        v=max(min(z*(381*d+c*(Q-d)-l*z)//(1000*S) for z in (x,y))
              for c,l in strong.lines)
        best=min(best,v)
    return best

@lru_cache(None)
def slope(q,th,t,count,goal):
    """Either meet the individual goal or retain this slope in thousandths."""
    Q=(1000-q)*step
    F=edge.f(t*step)
    assert F>0 and goal>0
    for i in range(th*10,0,-1):
        x=i*step//10
        loss=up(722*th*count*step,1000)+up(x*S,F)
        value=max((381*Q-(381-c)*loss-k*x)//1000
                  for c,k in [(0,0)]+strong.lines)
        if value*((i-1)*step//10)//S<goal:
            return value//step
    raise AssertionError("positive goal at zero")

def baseline(box,arr,terms,N,f,pad,c2,need,H):
    """First try the inherited five-coordinate estimate."""
    p,q,h,k,w,y=box
    th=next((a for a in range(15,41) if strong.high(q,k,M,a)>=H and
            (5*H>=need or 4*H+strong.mid(q,k,M,a)>=need)),40)
    if 5*H<need:
        if 4*H+strong.mid(q,k,M,th)<need:
            return False
        bonus=sum(strong.last(box,arr,597,M,terms,i) for i in (1,2))
        if 5*H+bonus//M<need:
            return False
    tests=[]
    for r in range(1,6):
        x=need-(5-r)*H
        if x>0:
            D=strong.low(q,556,th,x,r)
            if 9*D*step<=roof(phi0+1,(1000-p)*step):
                return False
            tests.append((D,200,r))
    for mesh in (10,5,2):
        result=charge.table(box,arr,terms,N,f,pad,c2,tests,mesh)
        if all(r*v[0]>=(need-(5-r)*H)*M for v,(_,_,r) in zip(result,tests,strict=True)):
            return True
    return False

def suffix(start,box,arr,terms,N,f,pad,c2,need,end,marks):
    p,q,h,k,w,y=box
    assert (start,end,marks)==(597,M,16) and q<=500 and k*M>=2000
    z=up(S**3,start*(h*step)**2)
    A=el(arr[0]+sum(arr[8:]))
    credit=max(mul(S-eu(-j*100*step),A)-roof(j*100*step,z) for j in range(31))
    need-=credit//M
    if need<=0:
        return 4
    H=strong.high(q,k,M,40)
    if baseline(box,arr,terms,N,f,pad,c2,need,H):
        return 11
    for high,offset in ((lambda th: strong.high(q,k,M,th),0),
                        (lambda th: improved(q,k,th),1)):
        result=attempt(box,arr,terms,N,f,pad,c2,need,high)
        if result:
            return result+offset
    # Thirteen points are available. Leave out the heaviest one.
    assert 2*500>=1000 and 7*858>=6000
    for th in (18,20):
        H=improved(q,k,th)
        if 6*H<need:
            if 5*H+strong.mid(q,k,M,th)<need:
                continue
            bonus=sum(strong.last(box,arr,start,M,terms,i) for i in (1,2))
            if 6*H+bonus//M<need:
                continue
        B=min(H,up(need,6))
        first=max(need-5*B,B)
        tests=[(slope(q,th,t,j,target),bounds,6) for t,j,target,bounds in
               [(200,0,first,(0,200)),(500,0,first,(200,500)),(858,5,B,(0,500))]]
        if 9*min(x[0]for x in tests)*step<=roof(phi0+1,(1000-p)*step):
            continue
        a,b,c=edges.table(box,arr,terms,N,f,pad,c2,tests,10)
        if min(a[0],b[0])>=first*M and c[0]>=B*M:
            return 37
    assert 4*arr[3]>=9*S  # Degree slack for up to six charged directions.
    H=improved(q,k,18)
    assert 5*H+witnesses.middle(q,k,False)>=need, box
    bonus=sum(witnesses.witness(box,arr,terms,i) for i in (1,2,3,4))
    assert 6*H+bonus//M>=need, box
    first=max(H,need-5*H)
    duo=max(H,up(need-4*H,2))
    trio=max(H,up(need-3*H,3))
    shift=up(50*step,M)
    limits=[0,80,100,120,140,160,180,200,240,280,330,400,500]
    groups=[(1,0,first),(2,0,duo),(2,1,duo),
            (6,0,trio+shift),(6,1,trio),(6,2,trio-shift),(6,5,H)]
    tests=[(slope(q,18,min((j+1)*t,858),j,target),(b,t),n)
           for n,j,target in groups for b,t in zip(limits,limits[1:])]
    assert min(d for d,_,_ in tests)*7*step>roof(phi0+1,(1000-p)*step)
    Y=ordered.table(box,arr,terms,N,f,pad,c2,tests,2)
    count=len(limits)-1
    assert min(e[2] for e in Y[:count])>=first*M, box
    project=min((witnesses.middle(q,k,True)-H)*M,witnesses.witness(box,arr,terms,0))
    assert project>=0 and min(e[0] for e in Y[:count])+project>=first*M, box
    for i,(_,_,target) in enumerate(groups[1:],1):
        assert min(e[0] for e in Y[i*count:(i+1)*count])>=target*M, (box,i)
    return 46

def attempt(box,arr,terms,N,f,pad,c2,need,high):
    p,q,h,k,w,y=box
    H=high(40)
    th=next((a for a in range(15,41) if high(a)>=H and
            (6*H>=need or 5*H+strong.mid(q,k,M,a)>=need)),40)
    if 6*H<need:
        if 5*H+strong.mid(q,k,M,th)<need:
            return None
        bonus=sum(strong.last(box,arr,597,M,terms,i) for i in (1,2))
        if 6*H+bonus//M<need:
            return None
    H=min(H,up(need,6))
    first_goal=max(H,need-5*H)
    cases=[(200,0,first_goal),(500,0,first_goal),(1000,0,first_goal),(858,5,H),(1000,5,H),(667,1,H)]
    D=[slope(q,th,*case) for case in cases]
    if 9*min(D)*step<=roof(phi0+1,(1000-p)*step):
        return None
    limits=[(0,200),(200,500),(500,1000),(0,500),(0,500),(0,500)]
    sizes=[6] if 6*H>=need else list(range(1,7))
    tests=[(d,lim,r) for r in sizes for d,lim in zip(D,limits,strict=True)]
    for mesh in (10,5,2):
        result=edges.table(box,arr,terms,N,f,pad,c2,tests,mesh)
        def covered(j,r):
            a0,a,b,c,d,e=result[6*j:6*j+6]
            first=min(a0[0],a[0],b[0])
            rest=min(c[0],d[2])
            if 6*H>=need:
                return min(first,rest)>=H*M
            if r==6:
                return first+4*rest+min(e[0],d[2])>=need*M
            return (first+(r-1)*rest >= (need-(6-r)*H)*M and
                    rest>=H*M)
        if all(covered(j,r) for j,r in enumerate(sizes)):
            return 16 if 6*H>=need else 26
    return None

check.suffix=suffix
new=json.loads((here/'extra.json').read_text())
assert len(check.rates)==541 and len(new)==6
check.rates.extend(new)
def verify(leaf):
    box,node=leaf
    result=check.cell(box,node,[(16,597,M)],meshes=(4000,))
    assert result in (0,1,4,11,16,17,26,27,37,46), (box,result)
    return result

if __name__=='__main__':
    witnesses.boundary()
    quadratic.scalar()
    raw=list(walk([0,500,70,1000,0,500],json.loads((root/'sizes.json').read_text())))
    assert len(raw)==1139 and raw.count(None)==49
    base=refine([l for l in raw if l],prev.parent/'patch.json')
    assert len(base)==1153
    leaves=refine(base,prev/'patch18.json')
    assert len(leaves)==1302
    leaves=refine(leaves,here/'patch.json')
    assert len(leaves)==1421
    parents=list(range(164))
    for i,row in enumerate(tables.c):
        parents.extend([104+i]*(230-row[8]))
    assert len(parents)==first_new
    used={parents[m-2] for _,(m,vec) in leaves if 2<=m<first_new+2}
    assert used<=set(tables.used())
    print('Leaves',len(leaves),'old parents',len(used),flush=True)
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        for result in pool.map(gramcheck.verify,new):
            print("New Gram",*result,flush=True)
        counts=Counter(pool.map(verify,leaves))
    print('Passed 597 through',M,'with at least 16 columns',sorted(counts.items()))
