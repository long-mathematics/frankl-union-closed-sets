"""Diagnostics for the new price, and exact higher moment checks on rational laws."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import envelope,S,terms
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(251)
def simplex(n):
    t=[rng.randrange(1,10) for _ in range(n)]
    return [F(x,sum(t)) for x in t]
def moments():
    cnt=0
    for n in range(2,6):
        rows=range(1<<n)
        for j in range(10):
            w=simplex(n)
            law=simplex(len(rows))
            missed=[sum((v for i,v in enumerate(w) if not A>>i&1),F())for A in rows]
            out=[F() for _ in rows]
            for A,B in product(rows,repeat=2):out[A|B]+=law[A]*law[B]
            mass=[sum(law[A]for A in rows if not A&I)for I in rows]
            # Repeated iid weighted marks yield a distribution on unions of singleton masks.
            r=[F(1)]+[F(0)]*(len(rows)-1)
            for k in range(1,9):
                v=[F() for _ in rows]
                for I in rows:
                    for i,a in enumerate(w):v[I|1<<i]+=a*r[I]
                r=v
                u=sum(x*z**k for x,z in zip(law,missed))
                b=sum(x*z**k for x,z in zip(out,missed))
                assert sum(x*y for x,y in zip(r,mass))==u
                assert sum(x*y*y for x,y in zip(r,mass))==b>=u*u
                cnt+=1
    print('Rational missing-score moment comparisons',cnt)
def visit(t):
    if t=='skip':return
    if len(t)==3:
        yield from visit(t[1])
        yield from visit(t[2])
    else:yield t[1]
def test():
    cnt=planes=0
    with localcontext()as ctx:
        ctx.prec=54
        grid=[D(0),D(1)]+[D(i)/67 for i in range(1,67)]
        F=[(-D('1.45')*x-D('3.50')*x*x).exp() for x in grid]
        E=[[(-b*x).exp() for b,_,c in terms] for x in grid]
        for file in ('tree.json',):
            for vec in visit(json.loads(Path(__file__).with_name(file).read_text())):
                c,A,B,t,z,u,v,r,*beta=[D(i)/10**8 for i in vec]
                cap,marked,tail=[D(i)/S for i in envelope([i*(S//10**8) for i in vec],1000)[:3]]
                el=[]
                for x,f,es in zip(grid,F,E):
                    price=c+A*x-B*x*x+sum(a*b for a,b in zip(beta,es))
                    g=z+u*x+v*x*x+sum(2*a*(-c0*x).exp()*tau/100 for a,(_,tau,c0) in zip(beta,terms))
                    J=price.exp()-t*x-g*f
                    assert J<=cap and J-r*(1-x)<=marked
                    el.append(J)
                    cnt+=1
                assert el[0]+el[1]+r<=tail+D('1e-47')
                planes+=1
    print('Decimal score tests',cnt,'on',planes,'planes')
if __name__=='__main__':
    moments()
    test()
