#!/usr/bin/env python3
"""Exact interval exclusions for the quadratic tilt, pair and triangle tests.
Run under Python 3.10+ without -O. No nonstandard packages are needed.
"""
import math
from functools import lru_cache
if not __debug__: raise RuntimeError("Assertions are required")
S=10**16
def up(a,b):
    assert b>0
    return -((-a)//b)
def mul(x,y):return x*y//S
def roof(x,y):return up(x*y,S)
def sq(x):return roof(x,x)
def div(x,y):return up(S*x,y)
def root(x):return math.isqrt(S*x)+1
@lru_cache(200000)
def ex(x):
    """Return lower and upper fixed-point bounds on exp(x/S)."""
    if x<0:
        a,b=ex(-x)
        return S*S//b,up(S*S,a)
    assert x<=1024*S
    a=b=S
    for i in range(18,0,-1):
        a=S+a*x//(1024*S*i)
        b=S+up(b*x,1024*S*i)
    b+=1   # 3/19! < 1/S
    for _ in range(10):
        a=mul(a,a)
        b=roof(b,b)
    return a,b
def el(x):return 0 if x< -1024*S else ex(x)[0]
def eu(x):return ex(x)[1]
def logpart(a,b):
    # 1 <= a/b <= 2. Use 2*atanh((a-b)/(a+b)).
    assert b<=a<=2*b
    t=(a-b)*S//(a+b)
    r=mul(t,t)
    v=0
    for i in range(35,0,-2):
        v=2*S//i+mul(v,r)
    return mul(v,t)
ln2=logpart(2,1)
@lru_cache(400000)
def eta(x):
    assert 0<=x<=S
    if not x:return 0
    y=x;j=0
    while 2*y<=S:y*=2;j+=1
    return mul(x,j*ln2+logpart(S,y))
from pathlib import Path
import json
phi0=16180339887498948
assert phi0*phi0-phi0*S-S*S<0<(phi0+1)**2-(phi0+1)*S-S*S
L=165*S//100;K=5*S//2
assert el(-L//2-K//2)>S//8
step=S//1000

@lru_cache(None)
def logbot(x):
    assert 0<x<=1000*S
    a=x;j=0
    while a<S:a*=2;j-=1
    while a>=2*S:a//=2;j+=1
    return logpart(a,S)+j*(ln2 if j>=0 else ln2+100)
def upper_eta(x):
    if x>=20*step:return eta(x)+10000
    return 20*step-x-mul(x,logbot(20*step)+(10000 if x<0 else 0))
@lru_cache(None)
def bonuses(p):
    q=S-p
    vals=[(0,0),(230*step,0)]
    for d in range(230*step,480*step+1,step):
        a=mul(q-d,q-d);b=mul(q,q)-a;c=S-a-2*b
        inp=upper_eta(q-d)+2*upper_eta(d)+upper_eta(p-d)
        g=eta(a)+2*eta(b)+eta(c)-roof(roof(phi0+1,q),inp)-S//20000
        assert inp>0
        vals.append((d,g))
    return vals
@lru_cache(None)
def tilted(x):
    return ex(-mul(L,x)-mul(K,mul(x,x)))
def caps(arr,N):
    C,A,B,t,z,u,v,r=arr
    assert B>=0 and t>=0 and r>=0 and N in (1000,2000,4000,10000,20000)
    f=[];emax=0
    for x in range(0,S+1,S//N):
        xx=mul(x,x)
        y=eu(C+roof(A,x)-mul(B,xx))
        emax=max(y,emax)
        H=z+mul(u,x)+mul(v,xx)
        f.append(y-mul(t,x)-mul(H,tilted(x)[H<0]))
    # f'' >= -D. The concave quadratic exponent exceeds the mesh maximum by <= B/(4 N^2).
    D=2*roof(B,roof(emax,eu(up(B,4*N*N))))+2*abs(v)+14*(abs(u)+2*abs(v))+54*(abs(z)+abs(u)+abs(v))
    pad=up(D,8*N*N)
    def cap(a):return max(y-(N-i)*a//N for i,y in enumerate(f))+pad
    return max(f)+pad,cap(r),f[0]+f[-1]+r


def thresholds(q):
    if q<=390:vals=[13,19,26,34,45,57,72]
    elif q<=400:vals=[11,16,22,30,39,50,63]
    else:vals=[9,14,19,26,34,43,54]
    return [(c*step,g*step)for c,g in zip(range(270,301,5),vals)]
def prove(corners,G):
    # choose one convex combination of the two bonus lower bounds for the cell
    lo,hi=0,S
    for b,g in corners:
        if b+g>0 and b+G>0:continue
        if b+g<=0 and b+G<=0:return False
        if g>G:lo=max(lo,(-b-G)*S//(g-G)+1)
        else:hi=min(hi,up((b+G)*S,G-g)-1)
    return lo<=hi
def triangles(data,B,q,w,y):
    ts=thresholds(q)
    for W in (w*step,y*step):
        rows=[]
        for i in sorted(data):
            P=i*step;z=data[i][W]
            rows.append([(d,z-roof(B,mul(d,P-W)),g,z,P) for d,g in bonuses(P)])
        for left,right in zip(rows,rows[1:]):
            for j in range(len(left)-1):
                vs=[left[j],left[j+1],right[j],right[j+1]]
                if all(b+g>0 for d,b,g,z,P in vs):continue
                if vs[0][0]>=350*step or vs[1][0]<=270*step:return ('far',vs)
                G=0
                for C,Y in ts:
                    if vs[0][0]<C:break
                    tmp=[(z-roof(B,mul(C,P-W)+mul(d,d-C)//2),g) for d,b,g,z,P in vs]
                    if not prove(tmp,G):return ('middle',C,G,W,vs)
                    G=Y
                if not prove([(b,g)for d,b,g,z,P in vs],G):return ('end',G,W,vs)
    return None
def check(filename,sizes):
    total=skip=paired=0;tri=0
    def visit(box,node):
        nonlocal total,skip,paired,tri
        p,q,h,k,w,y=box
        if node=='skip':
            assert w>q or 1000*y<p*p
            skip+=1;return
        if len(node)==3:
            i,hi,lo=node
            assert i in (0,1,2)
            j=2*i
            a,b=box.copy(),box.copy()
            a[j+1]=b[j]=(box[j]+box[j+1])//2
            visit(a,lo);visit(b,hi);return
        mode,vec=node
        assert mode in (0,1) and len(vec)==8 and all(type(v)==int for v in vec)
        if mode:assert p>=330 and q<=480
        arr=[v*(S//10**8)for v in vec]
        C,A,B,t,z,u,v,r=arr
        total+=1;paired+=mode
        cost=up(max(0,-A-B-mul(phi0,L))*(q-p)**2,4*1000**2)

        pgrid=range(p,q+1) if mode else (p,q)
        # P is the tilted point frequency. W is the raw second moment.
        # h,k bound the tilt normalizer. Each tested size is an integer.
        for N in (1000,2000,4000,10000):
            c0,c2,tail=caps(arr,N)
            adjusted={}
            for i in pgrid:
                P=i*step;lam=mul(phi0,S-P)
                adjusted[i]={}
                for W in (w*step,y*step):
                    val=1000*S
                    for m in sizes:
                        H=logbot(m*S)
                        for a in (h*step,k*step):
                            b=H+logbot(a)+mul(L,P)+mul(K,W)
                            assert b>=0
                            score=mul(lam,b)-H-10000-10**8
                            score+=S+C+mul(A,2*P-mul(P,P))-roof(B,mul(P,P)+2*mul(S-P,W))
                            score-=roof(a,z+mul(u,P)+mul(v,W))
                            val=min(val,score-cost-up(((m-1)//2)*t+(m-18)*c0+16*c2+tail,m))
                    adjusted[i][W]=val
            gap=min(adjusted[i][W]+(min(g-roof(B,mul(d,i*step-W))for d,g in bonuses(i*step)) if mode else -max(0,roof(B,mul(q*step,i*step-W)))) for i in pgrid for W in adjusted[i])
            if gap>0:break
            fail=True
            if mode and p>=365 and q<=415:
                fail=triangles(adjusted,B,q,w,y)
                if not fail:tri+=1;break
        else:raise ArithmeticError((box,gap,fail))
    tree=json.loads(Path(filename).read_text())
    visit([0,500,125,1000,0,500],tree)
    print(filename, 'odd sizes', min(sizes), 'through',max(sizes),'planes',total,
          'pair mode',paired,'required triangles',tri,'empty cells',skip,flush=True)
