"""Check the entropy price of a quadratic constraint on three distances."""
import json
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

HERE = Path(__file__).resolve().parent
TILT = HERE
sys.path.insert(0, str(TILT))
from bounds import S, step, phi0, up, eta
from triangle import coeff, vs, sqvs, slope

if not __debug__:
    raise RuntimeError("Enable assertions")


# The tangent/chord calculation up to the affine lower bound is from
# finite203/tilt/triangle.py. Here retain the linear terms to charge
# the additional quadratic inequality before bounding the box.
def affine(lo,hi):
    mid=[(a+b)//2 for a,b in zip(lo,hi)]
    radii=[b-a for a,b in zip(mid,hi)]
    p,d,e,f,y=mid;q=S-p
    a=S-d-e-f-y
    xs=[a,e+f-p+y,d+f-p+y,d+e-p+y,p-d-y,p-e-y,p-f-y,y]
    val=0;linear=[0]*5
    for x,v in zip(xs,vs):
        r=sum(abs(j)*h for j,h in zip(v,radii))
        if x+r<0:return None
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
        if top<bot:return None
        u=(eta(top)-eta(bot))*S//(top-bot) if top>bot else 0
        const+=(eta(bot)*S-u*bot)*S*S
        if i==7:const+=u*S**3
        for j in range(5):weights[j]+=u*c[j]
    for t,r,b,v in zip(ys,rr,weights,sqvs):
        const+=(b*t*t+min(0,b)*r*r)*S
        for i in range(5):lin[i]+=2*b*t*v[i]*S

    return mid,radii,const,lin

def bound(lo,hi,C,T):
    res=affine(lo,hi)
    if res is None:return S
    mid,radii,const,lin=res
    p=mid[0]
    alpha,k,gradp,base,low = T
    const-=alpha*S*(k*k+sum(t*(t-C)+r*r for t,r in zip(mid[1:4],radii[1:4])))
    for j in (1,2,3):
        lin[j]-=alpha*S*(2*mid[j]-C)
    const+=base*S**3+gradp*(p-low)*S*S
    lin[0]+=gradp*S*S
    return (const-sum(abs(l)*r for l,r in zip(lin,radii)))//S**3

def verify(item):
    l,h,b,c,k,u,v=item
    assert all(type(x)is int for x in item)
    assert 365<=l<h<=450 and 0<c<l*100 and min(b,k,u,v)>=0 and v>=u
    low=l*step;high=h*step
    B=b*step;C=c*(S//100000);k*=S//100000
    V=high*(S-high)//S
    T=(up(B*V,2*V+C+2*k),k,(v-u)*(S//10**8)*S//(high-low),u*(S//10**8),low)
    from bounds import bonuses
    for j in range(l,h+1):
        upper=T[3]+T[2]*(j*step-low)//S
        for d,g in bonuses(j*step):
            assert (upper+g)*2*S*S>=B*d*(d-C),(j,d,item)
    todo=[([low,C,C,C,0],[high,high,high,high,high-C])]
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
        count += 1
        if bound(lo,hi,C,T) >= 0:
            continue
        widths = [(y-x)*w for x,y,w in zip(lo,hi,(2,2,2,2,3))]
        j = widths.index(max(widths))
        assert widths[j] >= 10**10, (item,lo,hi,count)
        left,right = lo.copy(),hi.copy()
        left[j] = right[j] = (lo[j]+hi[j])//2
        todo.extend([(lo,right),(left,hi)])
    return (*item,count)


def replay(workers=1):
    cases=json.loads((HERE/'rates.json').read_text())
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(verify,cases):print(*result,flush=True)
if __name__=='__main__':replay(6)
