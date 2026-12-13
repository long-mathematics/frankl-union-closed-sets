"""Check the chords against Decimal values and test the entropy identities."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from edge import chord,HB,SV,S
from decimal import Decimal as D,localcontext
from random import Random
from math import log
from itertools import product
def dec():
    with localcontext()as ctx:
        ctx.prec=60
        def ent(x):return x*x.ln() if x else D(0)
        rng=Random(401)
        pairs=[(S,i*(S//1000))for i in range(1001)]
        pairs.extend((rng.randrange(4*S),rng.randrange(4*S))for i in range(3000))
        for a,b in pairs:
            x,y=D(a)/S,D(b)/S
            f=ent(x+y)-ent(x)-ent(y)
            g=x+y-(x**(D(8)/7)+y**(D(8)/7))**(D(7)/8)
            for fun,value in [(HB,f),(SV,g)]:
                assert D(chord(a,b,fun))/S<=value+D('1e-50')
        print('Decimal endpoint and chord comparisons',2*len(pairs))
def scalar(x):return -x*log(x) if x else 0.
def entropy(v):return sum(map(scalar,v))
def conditional(v):
    return entropy(v)-entropy([v[i]+v[i+1]for i in range(0,len(v),2)])
def identities():
    rng=Random(410)
    phi=(1+5**.5)/2
    count=0
    for n in (4,8,16):
        for _ in range(400):
            w=[rng.randrange(12)for i in range(n)]
            for i in range(0,n,2):
                if rng.randrange(2):w[i+rng.randrange(2)]=0
            if sum(w)==0:w[0]=1
            v=[x/sum(w) for x in w]
            out=[0.]*n
            for i,j in product(range(n),repeat=2):out[i|j]+=v[i]*v[j]
            a=sum(v[::2]);forced=sum(v[i] for i in range(0,n,2)if not v[i+1])
            assert conditional(out)+1e-12>=(phi*a+(2-phi)*forced)*conditional(v)
            price=[rng.random()+.0001 for i in range(n)]
            residual=sum(s-t+(t*log(t/s) if t else 0.)for s,t in zip(price,out))
            right=sum(x+y-(x**(8/7)+y**(8/7))**(7/8) for x,y in zip(price[::2],price[1::2]))
            assert residual+conditional(out)/8+1e-12>=right
            count+=1
    print('Direct union and entropy tests',count)
if __name__=='__main__':
    dec()
    identities()
