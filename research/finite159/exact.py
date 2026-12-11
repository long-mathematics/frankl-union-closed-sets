"""Check the proposed conic dual using integer squares and entropy tangents."""
from model import *
import gzip
if not __debug__:raise RuntimeError("Keep assertions enabled")
UNIT=10**16
WEIGHT=10**12
DEN=UNIT**2*LOG
def replay(case,data,system=None,verbose=False):
    n,m,T,branch,c,price,cut=case
    L=m-n-2
    if branch=="cap":
        assert 15<=n<=32 and 78<=cut<=90 and 2*cut<m<=195 and 2<=T<=6
    else:
        assert 15<=n<=22 and (m in range(151,160,2) or (n==15 and m in range(161,198,2) and system is not None))
        assert T in (-1,0,1,2,3,4,5,6,8,9) and branch in ('all','cmp','anti','strong','weak')
    assert type(c)==type(price)==type(cut)==int and c>=1 and price>=0 and cut>0
    r,A,groups,lin,rhs=system if system is not None else problem(*case)
    lam,directions,v,ray=data
    assert type(ray)==int and ray in (0,1)
    assert len(lam)==len(r) and len(directions)==n//2+1
    weights=defaultdict(int)
    right=0
    def add(terms,factor):
        for z,w in terms:
            weights[z]+=factor*w
    for ((terms,b),w) in zip(r.values(),lam):
        assert type(w)==int and w>=0
        if w:
            add(terms,w*UNIT*LOG)
            right+=w*UNIT*LOG*b
    for ell,dirs in enumerate(directions):
        B,G=mixed(n,A,ell,r.masks)
        for d in dirs:
            assert len(d)==len(B) and all(type(i)==int for i in d)
        for i,row in enumerate(G):
            for j,terms in enumerate(row):
                add(terms,-LOG*sum(d[i]*d[j] for d in dirs))
    if not ray:
        assert len(v)==len(groups)
        add(lin,DEN//100)
        right+=rhs*(DEN//100)
        for (mass,pop),w in zip(groups,v):
            assert type(w)==int and w>=1
            add(mass,(LOG+logs(w,WEIGHT)[0])*UNIT**2)
            add(pop,-L*w*(DEN//WEIGHT))
    else:
        assert not v
    # Bound aggregate rounding error by the total number of each kind of row.
    limit={'y':L*L,'F':L,'S':n+1,'w':(n+1)*L,'pairs':L,'cube':L,'o':L,'order':1,'occ':m,'fibre':m*5,'seven':L,'extra':L,'env':L*20,'tail':L*L*20}
    least={g:0 for g in limit}
    worst={}
    for z,a in weights.items():
        assert type(a)==int
        if T==0 and z==F(3):continue  # This variable vanishes in the no-triple branch.
        group=('F' if z[0]==z[1]==z[2] else 'y') if type(z[0])==int else z[0]
        if a<least[group]:
            least[group]=a
            worst[group]=z
    margin=sum(limit[g]*v for g,v in least.items())-right
    if verbose:print('rhs',right/DEN,'floor corrections',[(g,worst[g],round(limit[g]*least[g]/DEN,6)) for g in worst])
    return margin
