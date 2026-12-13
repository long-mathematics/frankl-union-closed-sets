"""Separate floating point diagnostic of the entire scalar tree. Not proof arithmetic."""
from math import exp,log,sqrt,inf
from itertools import product
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from regions import regions
from functools import cache
root=Path(__file__).resolve().parent
phi=(1+sqrt(5))/2
rates=json.loads((root/'rates.json').read_text())
rates+=json.loads((root/"lines.json").read_text())
terms=[(b,b,a/100) for b,a in [(20,15),(12,20),(8,30),(6,50),(5,75),(10,12),(15,6),(14,20),(16,16),(18,14),(12,25),(20,10)]]
terms.extend([(14,13,.18),(14,13,.20),(16,14,.15),(14,12,.16),(15,13,.16),(14,12,.17),(16,14,.16)])
N=20000
grid=[(s/N,exp(-1.45*s/N-3.5*(s/N)**2)) for s in range(N+1)]
def H(x):return -x*log(x)
@cache
def pair(p):
    q=1-p
    ret=[(0.,0.),(.23,0.)]
    for j in range(230,481):
        d=j/1000
        x=(q-d)**2
        inp=H(q-d)+2*H(d)+(H(p-d) if p-d>=.02 else H(.02)-(1+log(.02))*(p-d-.02))
        out=H(x)+2*H(q*q-x)+H(1-2*q*q+x)
        ret.append((d,out-phi*q*inp-.00005))
    return ret
def visit(node,box):
    if node=='skip':
        assert box[2][0]>box[0][1] or box[2][1]*1000<box[0][0]**2
        return
    if len(node)==3:
        axis,high,low=node
        a,b=box[axis];mid=(a+b)//2
        for child,seg in [(low,(a,mid)),(high,(mid,b))]:
            part=box.copy();part[axis]=seg
            yield from visit(child,part)
        return
    mode,vec=node
    c,A,B,t,z,u,v,r,*weights=[j/1e8 for j in vec]
    act=[(w,b,d,a) for w,(b,d,a) in zip(weights,terms) if w]
    js=[];emax=0
    for s,f in grid:
        y=exp(c+A*s-B*s*s+sum(w*exp(-b*s) for w,b,_,_ in act))
        j=y-t*s-f*(z+u*s+v*s*s+sum(2*w*a*exp(-d*s)for w,_,d,a in act))
        js.append(j)
        emax=max(emax,y)
    pad=(2*B*emax*exp(B/(4*N*N))+2*abs(v)+18*(abs(u)+2*abs(v))+80*(abs(z)+abs(u)+abs(v))+sum(2*w*a*(80+18*d+d*d)for w,_,d,a in act))/(8*N*N)
    ordinary=max(js)+pad
    marked=max(j-r*(1-i/N) for i,j in enumerate(js))+pad
    best=inf
    for ip,ih,iw in product(*box):
        p,h,W=[x/1000 for x in (ip,ih,iw)]
        q=1-p;lam=phi*q
        if mode==0:cost=B*max(0,(p-W)*box[0][1]/1000)
        elif mode==1:cost=max(B*d*(p-W)-gain for d,gain in pair(p))
        else:
            l,rgt,b,C,_,left,right,*extra=rates[mode-2]
            assert b/1000==B and l<=ip<=rgt
            if extra:assert extra[0]<=box[0][0]-box[2][1]<=box[0][1]-box[2][0]<=extra[1]
            cost=B*C/1e5*(p-W)+(left*(rgt-ip)+right*(ip-l))/(rgt-l)/1e8
        for witnesses,lo,hi in regions:
            budget=js[0]+js[-1]+r+witnesses*marked-(witnesses+2)*ordinary-.5*t
            candidates=[lo,hi]
            if lam>1 and lo<-budget/(lam-1)<hi:candidates.append(-budget/(lam-1))
            for m in candidates:
                lhs=1+lam*(log(m*h)+1.45*p+3.5*W)-log(m)+c+A*(1-q*q)-B*(p*p+2*q*W)-cost
                lhs-=sum(w*(a*h)**2*exp((b-d)**2/b)for w,b,d,a in act)
                rhs=h*(z+u*p+v*W)+((m-1)*t/2+(m-witnesses-2)*ordinary+witnesses*marked+js[0]+js[-1]+r)/m
                best=min(best,lhs-rhs)
    best-=max(0,-A-B-phi*1.45)*((box[0][1]-box[0][0])/2000)**2
    if best<=0:
        assert .37<=box[0][0]/1000 and box[0][1]/1000<=.41
        hmax=box[1][1]/1000
        delta=.381*(.96-box[0][1]/1000)
        coeff=(7*delta-phi*(1-box[0][0]/1000))/8
        assert coeff>0
        def pair_cost(s,t1):
            def entry(x):
                return (exp(c+A*x-B*x*x+sum(w*exp(-b*x) for w,b,_,_ in act)),
                        exp(-1.45*x-3.5*x*x)/hmax)
            a,x=entry(s);b,y=entry(t1)
            return a+b-(a**(8/7)+b**(8/7))**(7/8)+coeff*(H(x)+H(y)-H(x+y))
        def amount(i):
            omega=i/N
            return (marked-js[N-i]+r*omega+pair_cost(1-omega,1.)+
                    4*min(pair_cost((1-omega)*j/100,(1-omega)*j/100+omega) for j in range(101)))
        best+=min(.0044,min(amount(i) for i in range(0,3561,80))/399)
    assert best>0,(best,box)
    yield best
gaps=list(visit(json.loads((root/'tree.json').read_text()),[(0,500),(70,1000),(0,500)]))
print('Separate floating point cross-check',len(gaps),'planes, positive sampled margins')
