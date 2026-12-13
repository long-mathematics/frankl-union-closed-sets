"""Check the entropy price of a quadratic constraint on three distances."""
import json
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

HERE = Path(__file__).resolve().parent
TILT = HERE.parent / 'finite203' / 'tilt'
sys.path.insert(0, str(TILT))
from bounds import S, step, phi0, up, eta
from triangle import coeff, vs, sqvs, slope

if not __debug__:
    raise RuntimeError("Enable assertions")


def tables():
    return json.loads((HERE / 'thresholds.json').read_text())


def prices(high, c, a, g):
    """C,A in thousandths, g in ten-thousandths. Q in units S squared."""
    assert all(type(v) is int for v in (high,c,a,g))
    assert 0 < c < a <= 350 and 0 < g < 10000
    C, A = c*step, a*step
    R, rem = divmod((A-C)*high*(1000-high), 10**6)
    assert rem == 0
    return C, R, g*(step//10), A*(A-C)+2*R*S


# The tangent/chord calculation up to the affine lower bound is from
# finite203/tilt/triangle.py. Here retain the linear terms to charge
# the additional quadratic inequality before bounding the box.
def bound(lo,hi,C,T):
    mid=[(a+b)//2 for a,b in zip(lo,hi)]
    radii=[b-a for a,b in zip(mid,hi)]
    p,d,e,f,y=mid;q=S-p
    a=S-d-e-f-y
    xs=[a,e+f-p+y,d+f-p+y,d+e-p+y,p-d-y,p-e-y,p-f-y,y]
    val=0;linear=[0]*5
    for x,v in zip(xs,vs):
        r=sum(abs(j)*h for j,h in zip(v,radii))
        if x+r<0:return S
        t=max(x,(x+r)//4,1)
        u=slope(t)
        val+=t*S+u*x
        for i in range(5):linear[i]+=u*v[i]
    # val + linear*delta is an upper bound in units S^2.
    # multiply by (phi0+1)(q-delta[0]) and negate, use units S^4
    scale=phi0+1
    const=-scale*(q*val+radii[0]*sum(abs(l)*r for l,r in zip(linear,radii)))
    lin=[-scale*q*l for l in linear];lin[0]+=scale*val
    ys=[a,q-d,q-e,q-f,q]
    rr=[sum(abs(j)*r for j,r in zip(v,radii))for v in sqvs]
    weights=[0]*5
    for i,c in enumerate(coeff):
        z=(S*S if i==7 else 0)+sum(v*t*t for v,t in zip(c,ys))
        rad=sum(abs(v)*(2*abs(t)+r)*r for v,t,r in zip(c,ys,rr))
        bot=max(0,(z-rad)//S);top=min(S,up(z+rad,S))
        if top<bot:return S
        u=(eta(top)-eta(bot))*S//(top-bot) if top>bot else 0
        const+=(eta(bot)*S-u*bot)*S*S
        if i==7:const+=u*S**3
        for j in range(5):weights[j]+=u*c[j]
    for t,r,b,v in zip(ys,rr,weights,sqvs):
        const+=(b*t*t+min(0,b)*r*r)*S
        for i in range(5):lin[i]+=2*b*t*v[i]*S

    # On a qualifying box the affine upper bound on sum f - T is
    # nonnegative at every feasible point. Subtract a nonnegative
    # multiple of it from the affine entropy lower bound.
    best = const - sum(abs(l)*r for l,r in zip(lin,radii))
    grad = [2*t-C for t in mid[1:4]]
    budget = sum(t*(t-C)+r*r for t,r in zip(mid[1:4],radii[1:4]))-T
    for j in (1,2,3):
        k = lin[j]//grad[j-1]
        if k <= 0:
            continue
        val = const-k*budget-abs(lin[0])*radii[0]-abs(lin[4])*radii[4]
        val -= sum(abs(lin[i+1]-k*g)*radii[i+1] for i,g in enumerate(grad))
        best = max(best,val)
    return best//S**3


def verify(item):
    low, high, c, a, g = item
    C, R, G, T = prices(high,c,a,g)
    todo = [([low*step,C,C,C,0], [high*step]+[350*step]*3+[high*step-C])]
    count = 0
    while todo:
        lo,hi = todo.pop()
        lo[2] = max(lo[1],lo[2])
        lo[3] = max(lo[2],lo[3])
        hi[2] = min(hi[2],hi[3])
        hi[1] = min(hi[1],hi[2])
        hi[4] = min(hi[4],hi[0]-lo[3],S-sum(lo[1:4]))
        if any(x>y for x,y in zip(lo,hi)):
            continue
        if sum(x*(x-C) for x in hi[1:4]) < T:
            continue
        count += 1
        if bound(lo,hi,C,T) >= G:
            continue
        widths = [(y-x)*w for x,y,w in zip(lo,hi,(2,2,2,2,3))]
        j = widths.index(max(widths))
        assert widths[j] >= 10**10, (item,lo,hi)
        left,right = lo.copy(),hi.copy()
        left[j] = right[j] = (lo[j]+hi[j])//2
        todo.extend([(lo,right),(left,hi)])
    return (*item,count)


def replay(workers=1):
    cases = []
    for low,high,rows in tables():
        assert type(low) is type(high) is int and 375 <= low < high <= 415
        cases.extend((low,high,*row) for row in rows)
    count = 0
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(verify,cases):
            count += result[-1]
            print('triangle', *result, flush=True)
    print('New thresholds',len(cases),'boxes',count)


if __name__ == '__main__':
    replay(int(sys.argv[1]) if len(sys.argv)>1 else 1)
