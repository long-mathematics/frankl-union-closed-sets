import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bounds import S,step,phi0,up,eta,logbot,thresholds,lru_cache
# linear forms for empty, singleton i, doubleton missing i, full
# variables p,d1,d2,d3,y
v0=(0,-1,-1,-1,-1)
v1=[(-1,)+tuple(int(j!=i)for j in range(3))+(1,)for i in range(3)]
v2=[(1,)+tuple(-int(j==i)for j in range(3))+(-1,)for i in range(3)]
v3=(0,0,0,0,1)
vs=[v0,*v1,*v2,v3]
# Output represented via squared exclusion probabilities
# a=empty, b_i=q-D_i, q=1-p
coeff=[[1,0,0,0,0]]
for i in range(3):coeff.append([-1]+[int(i==j)for j in range(3)]+[0])
for i in range(3):coeff.append([1]+[-int(i!=j)for j in range(3)]+[1])
coeff.append([-1,1,1,1,-3])
sqvs=[v0]+[(-1,)+tuple(-int(i==j)for j in range(3))+(0,)for i in range(3)]+[(-1,0,0,0,0)]
@lru_cache(100000)
def slope(x):return -S-logbot(x)
def bound(lo,hi):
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
    return (const-sum(abs(l)*r for l,r in zip(lin,radii)))//S**3

def verify(low,high,C,G):
    ymin=0;ymax=high*step-C
    todo=[([low*step,C,C,C,ymin],[high*step,350*step,350*step,350*step,ymax])]
    count=0
    while todo:
        lo,hi=todo.pop()
        lo[2]=max(lo[1],lo[2]);lo[3]=max(lo[2],lo[3])
        hi[2]=min(hi[2],hi[3]);hi[1]=min(hi[1],hi[2])
        hi[4]=min(hi[4],hi[0]-lo[3],S-sum(lo[1:4]))
        if any(x>y for x,y in zip(lo,hi)):continue
        count+=1
        if bound(lo,hi)>=G:continue
        widths=[(b-a)*u for a,b,u in zip(lo,hi,(2,2,2,2,3))]
        j=widths.index(max(widths))
        if widths[j]<10**10:raise ArithmeticError((lo,hi,G))
        a=lo.copy();b=hi.copy();a[j]=b[j]=(lo[j]+hi[j])//2
        todo.extend([(lo,b),(a,hi)])
    print('triple',low,high,C//step,G//step,count,flush=True)
def check_all():
    previous=None
    for low,high in [(365,390),(390,400),(400,415)]:
        current=thresholds(high)
        if previous:
            assert len(previous)==len(current)
            assert all(a==c and b>=d for (a,b),(c,d) in zip(previous,current))
        for C,G in current:verify(low,high,C,G)
        previous=current
