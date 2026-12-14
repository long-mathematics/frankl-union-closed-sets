"""Separate Decimal diagnostics for the weighted comparison. No interval logic."""
from decimal import Decimal as D, localcontext
from functools import lru_cache
from itertools import product
from pathlib import Path
from random import Random
import json

@lru_cache(None)
def eta(x):
    return -x*x.ln() if x else D(0)

def sample(row, rng):
    l,h,b,c,t,u,v,r0,r1,eps=row
    n=10000
    for k in range(300):
        p=rng.randint(l*10,h*10)
        # Near equilateral, asymmetric, repeated, near repeated, or general.
        d=rng.randint(2500,3300)
        shapes=[(d,d,d),(d,2630,2320),(d,d,0),(d,d,rng.randint(1,80)),
                (d,rng.randint(1000,d),rng.randint(0,d))]
        d,e,f=shapes[k%len(shapes)]
        lo=max(0,p-min(d+e,e+f,d+f))
        hi=min(n-d-e-f,p-max(d,e,f))
        if hi<lo:continue
        y=rng.randint(lo,hi)
        law=[n-d-e-f-y,e+f-p+y,d+f-p+y,p-f-y,d+e-p+y,p-e-y,p-d-y,y]
        assert min(law)>=0 and sum(law)==n
        for bit in (1,2,4):assert sum(x for i,x in enumerate(law) if i&bit)==p
        dist=[]
        for i,j in ((2,4),(1,4),(1,2)):
            dist.append(sum(x for k,x in enumerate(law) if k&i and not k&j))
        assert dist==[d,e,f]
        out=[0]*8
        for i,j in product(range(8),repeat=2):out[i|j]+=law[i]*law[j]
        yield [D(x)/n for x in law],[D(x)/(n*n) for x in out],D(p)/n,[D(x)/n for x in dist]

def audit():
    rng=Random(351)
    count=repeat=0
    phi=(1+D(5).sqrt())/2
    original=json.loads(Path(__file__).with_name('lines.json').read_text())
    gram=json.loads(Path(__file__).with_name('gram.json').read_text())
    for row in original+gram:
        l,h,b,c,t,u,v,r0,r1,eps=row
        l,h,B,r0,r1=[D(a)/1000 for a in (l,h,b,r0,r1)]
        C=D(c)/100000
        t=D(t)/100
        eps=D(eps)/1000000
        V=h*(1-h)
        for law,out,p,ds in sample(row,rng):
            G=sum(map(eta,out))-phi*(1-p)*sum(map(eta,law))
            a=((p-l)*v+(h-p)*u)/(h-l)/10**8
            T=(G+a)/B
            assert T>0
            gs=[max(0,x*(x-C)) for x in ds]
            result=0
            for d,g in zip(ds,gs):
                L=2*V-((4*V-2*d)*(V-r0)).sqrt()
                payment=(2-t*r1)*T*g+t*d*T*T
                w=max(0,g*(g+eps)-payment)/(L-d)
                result+=g*(sum(gs)-g)+w*(sum(ds)-d-L)-payment
            if row in gram:
                def gap(d):
                    g=max(0,d*(d-C))
                    return max(D(0), (2-t*r1)*T*g+t*d*T*T-g*(g+eps))
                d,e,f=sorted(ds,reverse=True)
                if f<=V:
                    result+=D('.98')*(1-f/V)*(gap(d)+gap(e))
                else:
                    for i,j,k in ((d,e,f),(f,d,e),(e,f,d)):
                        result-=D('1.96')*(gap(i)*gap(j)).sqrt()*(V*(k-V)+(i-V)*(j-V))/(V*V)
            assert result<=(2+t*r1)*T*sum(max(0,d*(C-d)) for d in ds),(row,law,result)
            count+=1
            repeat+=int(min(ds)==0)
    print('Weighted comparisons by direct convolution',count,'including repeated columns',repeat)
if __name__=='__main__':
    with localcontext() as ctx:
        ctx.prec=50
        audit()
