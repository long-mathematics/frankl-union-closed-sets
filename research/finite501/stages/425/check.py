"""Integer replay of quadratic tilt with additional exponential score prices."""
import sys, json
from functools import lru_cache
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from bounds import S,step,L,K,phi0,ex,eu,tilted,up,mul,roof,logbot,bonuses

if not __debug__: raise RuntimeError('enable assertions')
# slope b and 100 times the tangent parameter a
terms=[(20,15),(12,20),(8,30),(6,50),(5,75),(10,12),(15,6),(14,20),(16,16),(18,14),(12,25),(20,10)]

terms=[(b,a,b)for b,a in terms]+[(14,18,13),(14,20,13),(16,15,14),(14,16,12),(15,16,13),(14,17,12),(16,16,14)]
slopes=sorted({j for b,a,c in terms for j in (b,c)})
@lru_cache(None)
def data(N):
    return [(x,mul(x,x),*tilted(x),{b:ex(-b*x) for b in slopes})
            for x in range(0,S+1,S//N)]

def envelope(arr,N):
    C,A,B,t,z,u,v,r,*beta=arr
    assert min(B,t,r,*beta)>=0
    add=[(j,weight,weight*2*a//100) for j,(weight,(_,a,_)) in enumerate(zip(beta,terms)) if weight]
    f=[];emax=0
    for x,xx,fl,fu,vals in data(N):
        price=C+roof(A,x)-mul(B,xx)
        H=z+mul(u,x)+mul(v,xx)
        for j,w,g in add:
            b,_,c=terms[j]
            lo,hi=vals[c][0],vals[b][1]
            price+=roof(w,hi)
            H+=mul(g,lo)
        y=eu(price)
        emax=max(y,emax)
        f.append(y-mul(t,x)-mul(H,fu if H<0 else fl))
    D=2*roof(B,roof(emax,eu(up(B,4*N*N))))+2*abs(v)+18*(abs(u)+2*abs(v))+80*(abs(z)+abs(u)+abs(v))
    for j,w,g in add:
        b=terms[j][2]
        D+=g*(80+18*b+b*b)
    pad=up(D,8*N*N)
    return max(f)+pad,max(y-(N-i)*r//N for i,y in enumerate(f))+pad,f[0]+f[-1]+r,f,pad

rates=json.loads((HERE/'rates.json').read_text())
rates+=json.loads((HERE/'lines.json').read_text())

def size_minimum(lam,t,c0,c2,tail,marks,lo,hi):
    # Exact minimization of the size term up to directed rounding.
    # 2D = 2[(marks*(c2-c0)+tail-2*c0)-t/2].
    assert 31<=lo<=hi<=499 and 15<=marks<=30
    D2=2*(marks*(c2-c0)+tail-2*c0)-t
    A=lam-S
    def at(x):
        assert lo*S<=x<=hi*S
        return mul(A,logbot(x)+(10000 if A<0 else 0))-up(D2*S,2*x)
    result=min(at(lo*S),at(hi*S))
    if A>0 and 2*A*lo < -D2 < 2*A*hi:
        x=(-D2*S)//(2*A)
        result=min(result,mul(A,logbot(x))-up(D2*S,2*(x+1)))
    return result-c0-up(t,2)

import edge
def cell(box,node,regions,meshes=(1000,4000,10000,20000)):
    p,q,h,k,w,y=box
    mode,vec=node
    assert type(mode)is int and 0<=mode<=1+len(rates) and len(vec) in (20,8+len(terms)) and all(type(v)==int for v in vec)
    if mode:assert p>=330 and q<=480
    arr=[v*(S//10**8) for v in vec]
    C,A,B,t,z,u,v,r,*beta=arr
    a2=sum(roof(w*a*a//10000,eu(up((b-c)**2*S,b))) if b!=c else w*a*a//10000 for w,(b,a,c) in zip(beta,terms) if w)
    cost=up(max(0,-A-B-mul(phi0,L))*(q-p)**2,4*1000**2)
    pgrid=range(p,q+1) if mode else (p,q)
    for N in meshes:
        c0,c2,tail,grid,pad=envelope(arr,N)

        adjusted={}
        for i in pgrid:
            P=i*step;lam=mul(phi0,S-P)
            adj=min(size_minimum(lam,t,c0,c2,tail,marks,lo,hi) for marks,lo,hi in regions)
            adjusted[i]={}
            for W in (w*step,y*step):
                val=1000*S
                for a in (h*step,k*step):
                    rest=logbot(a)+mul(L,P)+mul(K,W)
                    assert logbot(31*S)+rest>=0
                    score=mul(lam,rest)+adj-10000-10**8
                    score+=S+C+mul(A,2*P-mul(P,P))-roof(B,mul(P,P)+2*mul(S-P,W))
                    score-=roof(a,z+mul(u,P)+mul(v,W))+roof(a2,roof(a,a))
                    val=min(val,score-cost)
                adjusted[i][W]=val
        if mode>=2:
            l,hi,b,c,offset,left,right,*extra=rates[mode-2]
            assert l<=p<q<=hi and B==b*step
            if extra:assert extra[0]<=p-y<=q-w<=extra[1]
            gap=min(adjusted[i][W]-roof(B,mul(c*(S//100000),i*step-W))-up(((i-l)*right+(hi-i)*left)*(S//10**8),hi-l) for i in pgrid for W in adjusted[i])
        else:
            gap=min(adjusted[i][W]+(min(g-roof(B,mul(d,i*step-W))for d,g in bonuses(i*step)) if mode else -max(0,roof(B,mul(q*step,i*step-W)))) for i in pgrid for W in adjusted[i])
        if gap>0:return int(mode>=2)
        if regions[0][0] in (15,16) and (N==meshes[-1] or (N==4000 and gap>-29*S//10000)):
            certificate=edge.cover(box,arr,terms,N,grid,pad,c2,1-gap,max(u0 for m,l,u0 in regions),regions[0][0])
            if certificate:return certificate
    return -1

def check(filename,regions,diagnostic=False):
    counts=[0]*4; skip=used=0
    bad=[]
    def visit(box,node):
        nonlocal skip,used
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
        result=cell(box,node,regions) if node!='fail' else -1
        if result<0:
            if not diagnostic:raise ArithmeticError(box)
            bad.append(box);print('bad',box,flush=True)
        else:
            counts[result]+=1
            used+=int(any(node[1][8:]))
    visit([0,500,70,1000,0,500],json.loads((HERE/filename).read_text()))
    print(filename,'continuous regions (marks,lo,hi)',regions,'planes',sum(counts),'with exponentials',used,'direct or pair / continuous / with last coordinate',*counts,'empty cells',skip,'failures',len(bad),flush=True)
    return bad

if __name__=='__main__':
    from regions import regions
    edge.test()
    check('sizes.json',regions)
