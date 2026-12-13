"""Independent checks of formulas on rational distributions and discrete families."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product,combinations
from decimal import Decimal as D, localcontext
from functools import lru_cache
from bounds import S,eta,logbot,ex
from triangle import coeff,vs,sqvs
from tangent import bound
from check import rates
rates=[r for r in rates if len(r)==7]

@lru_cache(None)
def ent_atom(x,n):
    a=D(x)/n
    return -a*a.ln() if a else D(0)
def ent(xs):
    return sum(ent_atom(x,sum(xs))for x in xs)
def dot(v,w):return sum(a*b for a,b in zip(v,w))

def triples():
    # Entries are direct counts in mask order 000,001,010,011,100,101,110,111.
    n=100;cnt=0
    order=[0,1,2,4,6,5,3,7]
    phi=(1+D(5).sqrt())/2
    for p in range(37,45):
        for d,e,f in combinations(range(27,36),3):
            for y in range(0,8,2):
                z=[p,d,e,f,y]
                a=[n+dot(vs[0],z)]+[dot(v,z)for v in vs[1:]]
                if min(a)<0:continue
                xs=[a[order.index(j)]for j in range(8)]
                assert sum(xs)==n
                masks=[1,2,4]
                assert all(sum(x for i,x in enumerate(xs)if i&t)==p for t in masks)
                assert [p-sum(x for i,x in enumerate(xs)if i&(7-t)==(7-t))for t in masks]==[d,e,f]
                out=[0]*8
                for i,j in product(range(8),repeat=2):out[i|j]+=xs[i]*xs[j]
                square=[(n+dot(v,z))**2 for v in sqvs]
                assert [dot(v,square)+(n*n if i==7 else 0)for i,v in enumerate(coeff)]==[out[j]for j in order]
                g=ent(out)-phi*(1-D(p)/n)*ent(xs)
                center=[i*(S//n) for i in z]
                for lo,hi,b,c,k,u,v in rates:
                    if not lo<=10*p<=hi: continue
                    P=D(p)/100
                    V=D(hi)*(1000-hi)/10**6
                    B=D(b)/1000
                    C=D(c)/10**5
                    K=D(k)/10**5
                    alpha=B*V/(2*V+C+2*K)
                    price=D(u*(hi-10*p)+v*(10*p-lo))/(hi-lo)/10**8
                    qcost=K*K+sum((D(i)/100)*(D(i)/100-C) for i in [d,e,f])
                    target=g+price-alpha*qcost
                    assert target>=0
                    data=(int((alpha*S).to_integral_value(rounding='ROUND_CEILING')),int(K*S),
                          (v-u)*10**11//(hi-lo),u*10**8,lo*10**13)
                    for rad in (0,S//1000):
                        value=bound([i-rad for i in center],[i+rad for i in center],int(S*C),data)
                        assert D(value)/S<=target+D('1e-45')
                for weights in [(1,2,3),(3,3,1),(1,1,1)]:
                    t=sum(weights)
                    scores=[sum(w for u,w in zip(masks,weights)if i&u)for i in range(8)]
                    W=dot(xs,[s*s for s in scores])
                    et2=2*(weights[1]*weights[2]*d*d+weights[0]*weights[2]*e*e+weights[0]*weights[1]*f*f)
                    assert dot(out,scores)==(2*p*n-p*p)*t
                    assert dot(out,[s*s for s in scores])==p*p*t*t+2*(n-p)*W+et2
                    for c in range(27,31):
                        if min(d,e,f)>c:continue
                        assert 2*et2<=2*c*(p*t*t-W)+t*t*f*(f-c) if f>=c else et2<=c*(p*t*t-W)
                cnt+=1
    print('Rational three-bit laws checked',cnt)

def rows():
    count=0
    for mask in range(1,1<<16,2):
        family=[j for j in range(16) if mask>>j&1]
        if 15 not in family or any(a|b not in family for a,b in combinations(family,2)):continue
        pts=[1,2,4,8]
        cols={i:frozenset(j for j in family if j&i) for i in pts}
        if len(set(cols.values()))!=4 or max(map(len,cols.values()))==len(family)-1:continue
        omissions=[]
        for i in pts:
            x=0
            for j in family:
                if not j&i:x|=j
            omissions.append(x)
        assert len(set(omissions))==4 and all(x in family and x not in [0,15] for x in omissions)
        for i in pts:
            if not any(cols[i]<c for c in cols.values()):
                assert sum(not x&i for x in omissions)==1
        count+=1
    print('Separating four-point examples checked',count)

def rounding():
    for i in range(1,1001):
        x=i*S//1000
        y=D(i)/1000
        assert D(eta(x))<=-y*y.ln()*S<=D(eta(x)+10000)
        for a in (x,i*S):
            assert logbot(a)<=(D(a)/S).ln()*S<=logbot(a)+10000
        for a in (-20*x,5*x):
            l,h=ex(a)
            assert l<=(D(a)/S).exp()*S<=h
    print('Sampled exponential, logarithm and entropy enclosures passed')
with localcontext() as ctx:
    ctx.prec=60
    triples()
    rows()
    rounding()
