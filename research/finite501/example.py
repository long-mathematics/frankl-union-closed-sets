"""One law separating the two sufficient conditions, using rational enclosures."""
from fractions import Fraction as Q
from pathlib import Path
import json
if not __debug__:raise RuntimeError('enable assertions')
def logarithm(z):
    assert 1<=z<=2
    t=(z-1)/(z+1)
    n=24
    partial=sum(2*t**k/k for k in range(1,2*n,2))
    return partial,partial+2*t**(2*n+1)/((2*n+1)*(1-t*t))
def entropy(A):
    low=high=Q(0)
    assert sum(A)==1 and min(A)>0
    for z in A:
        x=1/z
        while x>2:
            low+=z*logarithm(Q(2))[0]
            high+=z*logarithm(Q(2))[1]
            x/=2
        a,b=logarithm(x)
        low+=z*a
        high+=z*b
    return low,high
def run():
    row=[388,389,4682,25565,315,69930,100261,214,220,475]
    assert row in json.loads(Path(__file__).with_name('gram.json').read_text())
    p=Q('.3885')
    d=Q('.274')
    y=Q('.022')
    a=[1-3*d-y]+[2*d-p+y if i.bit_count()==1 else p-d-y for i in range(1,7)]+[y]
    assert all(sum(w for j,w in enumerate(a) if i&j)==p for i in [1,2,4])
    assert all(sum(w for j,w in enumerate(a) if i&j==i)==p-d for i in [3,5,6])
    out=[Q(0)]*8
    for i,x in enumerate(a):
        for j,z in enumerate(a):
            out[i|j]+=x*z
    L,H=entropy(a)
    l,h=entropy(out)
    phi=Q('1.618033988749894848')
    upper=phi+Q(1,10**18)
    assert phi**2<phi+1 and upper**2>upper+1
    gain=(l-upper*(1-p)*H,h-phi*(1-p)*L)
    g=d*(d-Q('.25565'))
    V=Q('.389')*Q('.611')
    assert d>V
    def at(G):
        x=(G+Q(row[5]+row[6],2*10**8))/Q('4.682')
        R=(2-Q('3.15')*Q('.220'))*x*g+Q('3.15')*x*x*d
        assert x>0 and R>g*(g+Q('.000475'))
        T=6*g*g-3*R
        J=-Q('1.96')*3*(R-g*(g+Q('.000475')))*d*(d-V)/(V*V)
        return T,T+J
    lo,hi=map(at,gain)
    assert hi[0]>0>lo[1]
    for label,left,right in [('gain',*gain),('signed',hi[0],lo[0]),('Gram',hi[1],lo[1])]:
        print(label,'in units of 1e-12',left*10**12//1,-((-right)*10**12//1))
if __name__=='__main__':run()
