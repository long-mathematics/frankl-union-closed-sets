"""Integer replay for the 601-member bound. Run with Python 3.10 or newer."""
import hashlib
import json
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
dest=Path(__file__).resolve().parent
here=dest.parent/'finite551'/'multiple'
pin=(here/'SHA256SUMS').read_bytes()
assert hashlib.sha256(pin).hexdigest()=='81851544aff5a53b62e8e4d421970ad2e5d632617daf445b103e7568e058034c'
for line in pin.decode().splitlines():
    digest,name=line.split()
    assert hashlib.sha256((here/name).read_bytes()).hexdigest()==digest
prev = Path(sys.argv[1]).resolve()
manifest = (prev/'SHA256SUMS').read_bytes()
assert hashlib.sha256(manifest).hexdigest() == '6ed628242b3f2d4817f29b24732e5969fca33eb73f84a84ffafc65781e485383'
for line in manifest.decode().splitlines():
    digest, name = line.split()
    assert hashlib.sha256((prev/name).read_bytes()).hexdigest() == digest
sys.path.insert(0,str(prev))
sys.argv[1] = str(prev.parent)
sys.argv.append('15')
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
dense=here.parent/'dense'
pin=(dense/'SHA256SUMS').read_bytes()
assert hashlib.sha256(pin).hexdigest()=='7a06a41aaba65c889b0ba9cb6cb36110800085dfb0269ced75a8d94cfd2c41d7'
for line in pin.decode().splitlines():
    digest,name=line.split()
    assert hashlib.sha256((dense/name).read_bytes()).hexdigest()==digest
sys.path[:0]=[str(here),str(dense)]
import ordered, ten, witnesses
from bounds import S, step, up, mul, roof, el, eu, phi0

M=599
witnesses.END=M
sys.path.insert(0,str(dest))
import seven
from bounds import tilted
assert 100*el(-S//4)>77*S and 1000*eu(-S//4)<779*S

assert eu(693*step)<2*S and 2*693*722>10**6
assert 6*200>=1000 and 7*858>=6000 and 3*667>=2000
assert 320*(38190*20*10-1074**2) > 103*20*10**6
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
        bonus=sum(strong.last(box,arr,591,M,terms,i) for i in (1,2))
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
    assert (start,end,marks)==(591,M,15) and q<=500 and k*M>=2000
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
    assert 4*arr[3]>=9*S
    if tuple(box) in panel:
        return last_seven(box,arr,terms,N,f,pad,c2,need)

    H=improved(q,k,18)
    gaps=[(5*H+witnesses.middle(q,k,False)-need)*M]
    bonus=sum(witnesses.witness(box,arr,terms,i) for i in range(1,7))
    gaps.append((6*H-need)*M+bonus)
    def mark(w):
        return c2-pad-max(f[j]-arr[7]*(N-j)//N for j in range((1000-w)*N//1000+1))
    gaps.append((6*H-need)*M+mark(400))
    first=max(H,need-5*H)
    duo=max(H,up(need-4*H,2))
    trio=max(H,up(need-3*H,3))
    four=max(H,up(need-2*H,4))
    shift=up(40*step,M)
    big=up(75*step,M)
    one=witnesses.projected(box,arr,terms,1)
    mid=(witnesses.middle(q,k,True)-H)*M
    project=min(mid,one+witnesses.projected(box,arr,terms,2))
    single=min(mid,one)
    both=min(single,mark(167))
    assert min(project,single,both)>=0
    limits=[0,60,70,80,90,100,110,120,130,140,150,160,170,180,190,200,210,220,230,240,280,330,400,500,600,800,1000]
    def test(groups,F,den):
        tests=[];offsets=[]
        for n,j,cap,lo,hi,target,index,bonus in groups:
            u=len(tests)
            tests.extend((slope(q,18,min((j+1)*t,cap),j,target),(b,t),n)
                         for b,t in zip(limits,limits[1:]) if lo<=b<hi)
            offsets.append((u,len(tests),index,target,bonus))
        assert min(d for d,_,_ in tests)*(den-1)*step>roof(phi0+1,(1000-p)*step),box
        a=F(box,arr,terms,N,f,pad,c2,tests,2)
        for i,(u,v,index,target,bonus) in enumerate(offsets):
            gap=min(e[index]for e in a[u:v])+bonus-target*M
            gaps.append(gap)
    test([(1,0,330,0,330,first,0,project),(1,0,330,0,330,first,3,single),(1,0,500,0,500,first,2,0),
          (1,0,500,330,500,first,0,both),
          (2,0,500,0,500,duo+shift,0,0),(2,1,667,0,500,duo-shift,0,0),
          (3,0,500,0,500,trio+shift,0,0),(3,1,667,0,500,trio,0,0),
          (3,2,750,0,500,trio-shift,0,0)],ordered.table,8)
    test([(1,0,1000,500,1000,first,0,0),
          (2,0,1000,0,1000,duo-big,0,0),(2,1,1000,0,500,duo+big,2,0),
          (6,0,500,0,500,four+shift+up(8*step,M),0,0),(6,1,667,0,500,four+big//3+up(4*step,M),0,0),
          (6,2,750,0,500,four,0,0),(6,3,800,0,500,four-shift-big//3-up(8*step,M)-up(4*step,M),0,0),
          (6,5,858,0,500,H,0,0),
          (6,0,1000,0,1000,trio-shift,0,0),(6,2,1000,0,500,trio+shift//2+1,2,0),
          (6,5,1000,0,500,H,2,0)],ten.table,10)
    assert min(gaps)>=0,(box,gaps)
    return 48

def last_seven(box,arr,terms,N,f,pad,c2,need):
    p,q,h,k,w,y=box
    H=improved(q,k,18)
    # At most seven ordered charges can each spend 3/8 of the degree deficit.
    assert 8*arr[3]>=21*S
    # No free seven. Charge the output event before reducing the edge references.
    goal=up(800*step,M)
    d=slope(q,18,1000,5,goal)
    assert H>=goal
    value=seven.table(box,arr,terms,N,f,pad,c2,[(d,(0,1000),6)],2,reduce=True)[0][0]
    assert value>=goal*M
    m=panel[tuple(box)]
    assert m>=2 and len(check.rates[m-2])==10
    # The signed test only needs lists containing a pair at distance above C.
    x=(1000-p)*step-check.rates[m-2][3]*(S//100000)
    assert 0<x<S
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    def price(i):
        a=i*step//2;b=a+step//2
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        return el(P),tilted(b)[0]*1000//k
    # The half-thousandth grid is exact in the polynomial defining the tilt.
    assert S%10**10==0
    rows=[price(i)for i in range(2000)]
    z0=max((188*min(1000*a+e*b for a,b in rows)-e*(M*x-1000*S//k))//1000 for e in range(440,901,20))
    pay=(221*z0)//1000-roof(x,x)*M//4-1
    assert pay>=0 and z0>=0
    assert pay+6*goal*M>=need*M,(box,pay,need*M)
    # Free seven. Test every possible length of the low suffix.
    g=(need-7*H)*M
    no=min((witnesses.middle(q,k,False)-H)*M,sum(witnesses.witness(box,arr,terms,i)for i in range(1,7)))
    limits=[0,60,80,90,100,110,120,130,140,150,160,170,180,190,200,210,220,230,240,280,330,400,500,600,800,1000]
    bins=list(zip(limits,limits[1:]))
    tests=[];groups=[]
    def cost(n,j):
        shifts={5:[35,30,30,25,-120],6:[60,60,50,40,20,-230],7:[100,90,80,60,20,-40,-310]}
        adj=shifts.get(n,[0]*n)[j]
        return max(H,up(need-(7-n)*H,n))+up(adj*step,M)
    for n in range(1,8):
        a0=len(tests)
        for j in range(n):
            target=cost(n,j)
            tests.extend((slope(q,18,min((j+1)*t,up((j+1)*1000,n)),j,target),(b,t),n) for b,t in bins)
        groups.append((a0,len(tests),target))
    assert min(s[0] for s in tests)*9*step>roof(phi0+1,(1000-p)*step)
    values=seven.table(box,arr,terms,N,f,pad,c2,tests,2)
    large=c2-pad-max(f[j]-arr[7]*(N-j)//N for j in range(600*N//1000+1))
    ans=[no-g,large-g]
    for n,(a0,stop,target)in enumerate(groups,1):
        if n==1:
            mid=(witnesses.middle(q,k,True)-H)*M
            one=witnesses.projected(box,arr,terms,1)
            mark=c2-pad-max(f[j]-arr[7]*(N-j)//N for j in range(833*N//1000+1))
            # For 5..10 edges use one projected witness when the combined
            # weight is at most .667, and the other mark otherwise. The
            # alternative a[2] handles 11 or more edges without either.
            both=min(mid,one,mark)
            ans.extend([min(min(a[0]+both,a[2])for a,(l,t) in zip(values,bins)if l<500)-target*M,
                        min(a[0]for a,(l,t) in zip(values,bins)if l>=500)-target*M])
            continue
        gaps=[min(values[i:i+len(bins)])[0]-cost(n,j)*M for j,i in enumerate(range(a0,stop,len(bins)))]
        ans.append(min(gaps))
    assert min(ans)>=0,(box,ans)
    return 49

def attempt(box,arr,terms,N,f,pad,c2,need,high):
    p,q,h,k,w,y=box
    H=high(40)
    th=next((a for a in range(15,41) if high(a)>=H and
            (6*H>=need or 5*H+strong.mid(q,k,M,a)>=need)),40)
    if 6*H<need:
        if 5*H+strong.mid(q,k,M,th)<need:
            return None
        bonus=sum(strong.last(box,arr,591,M,terms,i) for i in (1,2))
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
new=json.loads((dense/'extra.json').read_text())
assert len(check.rates)==541 and len(new)==9
check.rates.extend(new)
additional=json.loads((dest/'extra.json').read_text())
assert len(additional)==2
check.rates.extend(additional)
panel={tuple(b):m for b,m in json.loads((dest/'panel.json').read_text())}
assert len(panel)==143
def verify(leaf):
    box,node=leaf
    if tuple(box) in panel:assert node[0]==panel[tuple(box)]
    result=check.cell(box,node,[(15,591,M)],meshes=(4000,))
    assert result in (0,1,4,11,16,17,26,27,48,49), (box,result)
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
    leaves=refine(leaves,dense/'patch.json')
    assert len(leaves)==1795
    patch={tuple(b):node for b,node in json.loads((dest/'patch.json').read_text())}
    assert len(patch)==11
    leaves=[l for b,node in leaves for l in walk(b,patch.pop(tuple(b),node))]
    assert not patch and None not in leaves and len(leaves)==1797
    parents=list(range(164))
    for i,row in enumerate(tables.c):
        parents.extend([104+i]*(230-row[8]))
    assert len(parents)==first_new
    used={parents[m-2] for _,(m,vec) in leaves if 2<=m<first_new+2}
    assert used<=set(tables.used())
    print('Leaves',len(leaves),'old parents',len(used),flush=True)
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        for result in pool.map(gramcheck.verify,additional):
            print("New Gram",*result,flush=True)
        counts=Counter(pool.map(verify,leaves))
    assert counts[49]==143 and sum(counts.values())==1797
    print('Passed 591 through',M,'on fifteen columns',sorted(counts.items()))
