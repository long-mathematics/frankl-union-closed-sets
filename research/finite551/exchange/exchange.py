"""Integer extension of the frontier check. Run with Python 3.10 or newer."""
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
sys.argv.append('15')
from frontier import check, walk, refine, root, tables, first_new, strong, charge
sys.argv[1] = str(prev)
sys.argv.pop()
import edge
from bounds import S, step, up, mul, roof, el, eu, phi0, tilted

# Universal checks for the branch where each bit is low given all the others.
assert edge.f(200*step) >= S//2 and edge.f(334*step) >= 3*S//10
target = S//400
for y in (18,120):
    assert 381*y*(5700-up(100*y,3))*step//10**7 >= target
assert 559*233*7<10**6
for i in range(120,400):
    gap = max(0,106*583-100*(i+1))
    assert 381*7*i*step//10**6+i*gap**2*step//(20*583*10**7) >= target
assert 2500*1000 < 17*381*400
assert 1000**1000 * S**1000 < 114**114 * 886**886 * el(400*step)**1000
assert eu(-700*step)<=S//2 and 257<2**9

# Alternative end of the middle range, retaining the inherited rounding.
from functools import lru_cache
@lru_cache(None)
def extended(q,k,end,th):
    Q=(1000-q)*step
    d=1000*S//(end*k)
    best=strong.mid(q,k,end,th)
    for i in range(350,400):
        x,y=i*step,(i+1)*step
        g=max(0,106*(Q-d)//100-y)
        best=min(best,381*d*x//(1000*S)+x*g*g//(20*S*(Q-d)))
    return best

def witness(box,arr,terms,mixed):
    p,q,h,k,w,y=box
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(a,b) for a,(b,_,_) in zip(beta,terms) if a]
    assert B>=0 and all(a>=0 for a in beta)
    values=[100*S,100*S]
    for i in range(0,1000,5):
        a=i*step
        b=a+5*step
        if mixed:
            upper=C+max(roof(A,b),roof(A,a))-mul(B,mul(a,a))
            upper+=sum(roof(w,eu(-j*a) if j>0 else up((S-a)**(-j),S**(-j-1))) for w,j in active)
            assert eu(upper)<=16*S
        def poly(x):
            return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1)) for w,j in active)
        y0=el(P)
        fl,fu=tilted(b)[0],tilted(a)[1]
        for j in (1,2):
            cap=up((2*j*fu+roof(fu,fu))*S*S,551*(h*step)**2)
            if mixed:
                pay=max(0,y0//4-up(7*cap,10)) if y0>=S//8 else 0
                pay+=113*fl//k
            else:
                pay=max(mul(S-eu(-l*100*step),y0)-roof(l*100*step,cap) for l in range(51))
                pay+=129*fl//k
            values[j-1]=min(values[j-1],pay)
    return sum(values)//559

def small(q,th,x):
    F=edge.binary(edge.ratio(334*step)//2)
    def slope(j):
        return 381*((1000-q)*step-up(j*step*S,F))//S
    for j in range(1,th):
        if min(slope(j)*j,slope(th)*th)*step//1000>=x:
            return slope(j)
    return slope(th)

def suffix(start,box,arr,terms,N,f,pad,c2,need,end,marks):
    p,q,h,k,w,y=box
    assert (start,end,marks)==(551,559,15) and q<=500 and k*end>=2000
    z=up(S**3,start*(h*step)**2)
    A=el(arr[0]+sum(arr[8:]))
    credit=max(mul(S-eu(-j*100*step),A)-roof(j*100*step,z) for j in range(31))
    need-=credit//end
    if need<=0:
        return 4
    H=strong.high(q,k,end,40)
    th=next(a for a in range(15,41) if strong.high(q,k,end,a)>=H and
            (5*H>=need or 4*H+strong.mid(q,k,end,a)>=need))
    code=11
    if H*5<need:
        bonus=sum(strong.last(box,arr,start,end,terms,j) for j in (1,2))
        if 5*H+bonus//end<need:
            assert 4*H+extended(q,k,end,th)>=need,box
            assert 5*H+witness(box,arr,terms,False)>=need,box
            code=14
        else:
            code=12
    tests=[]
    for r in range(1,6):
        x=need-(5-r)*H
        if x>0:
            D=strong.low(q,556,th,x,r)
            assert 9*D*step>roof(phi0+1,(1000-p)*step)
            tests.append((D,200,r))
    for mesh in (10,5,2):
        result=charge.table(box,arr,terms,N,f,pad,c2,tests,mesh)
        fails=[r for v,(_,_,r) in zip(result,tests,strict=True) if r*v[0]<(need-(5-r)*H)*end]
        if not fails:
            return code
    assert fails==[1],(box,fails)
    assert 380<=p<q<=410 and 210<=h<k<=233 and 18<=th<=20
    bonus=min(target-H,strong.mid(q,k,end,th)-H,witness(box,arr,terms,True))
    assert bonus>0
    x=need-4*H-bonus
    D=small(q,th,x)
    assert 9*D*step>roof(phi0+1,(1000-p)*step)
    assert charge.table(box,arr,terms,N,f,pad,c2,[(D,200,1)],2)[0][0]>=x*end,box
    return code+10

check.suffix=suffix
def verify(leaf):
    box,node=leaf
    result=check.cell(box,node,[(15,551,559)],meshes=(4000,))
    assert result in (0,1,4,11,12,14,21,22,24)
    return result

if __name__=='__main__':
    raw=list(walk([0,500,70,1000,0,500],json.loads((root/'sizes.json').read_text())))
    assert len(raw)==1139 and raw.count(None)==49
    base=refine([l for l in raw if l],prev.parent/'patch.json')
    assert len(base)==1153
    leaves=refine(base,here/'patch.json')
    parents=list(range(164))
    for i,row in enumerate(tables.c):
        parents.extend([104+i]*(230-row[8]))
    assert len(parents)==first_new
    used={parents[m-2] for _,(m,vec) in leaves if 2<=m<first_new+2}
    assert used<=set(tables.used())
    print('Leaves',len(leaves),'old parents',len(used),flush=True)
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        counts=Counter(pool.map(verify,leaves))
    print('Passed 551 through 559',sorted(counts.items()))
