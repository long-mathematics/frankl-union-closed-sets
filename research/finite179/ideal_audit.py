"""Check integer envelopes and reconstruct the principal ideal inequalities."""
from collections import Counter
from pathlib import Path
from math import comb
import sys,json
assert __debug__
root=Path('179/research/crossed')
sys.path.insert(0,str(root.resolve()))
from ideals import augment
from base import Rows
from exp import spec

def vec(terms):
    c=Counter()
    for x,w in terms:c[x]+=w
    return c

def audit(n,c,H,cut,K,usegap):
    m=177
    L=m-n-2
    t=88-n
    Q=L-t
    r,A,g,_,_=spec(n,m,88,2,c=c)
    g=[p for j,p in enumerate(g,3) if j not in (4,5,6)]
    r=Rows()
    out=augment((n,m,-1,'all',c,35,1000),(r,A,g,[],0),cut,H,K,usegap)[2]
    def check(key,v):
        row,b=r[key]
        assert b==0 and vec(row)==v,(key,vec(row)-v,v-vec(row))
    # Collapse residual groups. Each remaining group should sum to its
    # original rank population and union mass.
    for ix in range(2):
        v=Counter()
        for ma in out:
            for z,w in ma[ix]:
                if z[0] in ('um','up') and len(z)==3:
                    eq=vec(r[('emptypo' if ix else 'emptyma',z[1])][0])
                    assert eq.pop(z)==-1
                    v.update(eq)
                else:v[z]+=w
        assert v==vec(pair for ma in g for pair in ma[ix])
    total=Counter()
    for a in range(7,n-1):
        h=min(H,t+a-1,sum(comb(n-a,j) for j in range(max(cut-a,0),n-1-a)))
        total['um',a]+=h
        links=Counter({('up',a):h})
        for u in range(max(a,cut),n-1):links[a,u,u]-=1
        check(('upop',a),links)
    for u in range(cut,n-1):
        s=n-u
        moments=[Counter() for _ in range(s+1)]
        for a in A:
            for intersect in range(max(0,a-s),min(a,u)+1):
                j=a-intersect
                moments[j][min(a,u),max(a,u),u+j]+=1
        T=moments[0]
        delta=Counter({(u,u,u):s*t})
        for j,gap in enumerate(moments):
            for z,w in gap.items():delta[z]-=j*w
        for z,w in T.items():
            total[z]+=w*((1+2*c if z[0]<7 else 0)-2*c)
        if usegap:
            total['tsq',u]-=1
            for d in range(max(1,s-3),s+1):
                q=d*L-s*t
                v=Counter({('tsq',u):d,(u,u,u):q*K})
                for z,w in T.items():v[z]-=w*(q+d*K)
                for z,w in delta.items():v[z]-=w*(L-K)
                for j,bins in enumerate(moments):
                    for z,w in bins.items():v[z]-=max(0,j-d)*w*(Q-K)
                for i in range(2):v['rem',u,2,i]-=max(0,q-d)
                check(('gap',u,d),v)
        else:
            for z,w in T.items():total[z]-=w*(Q+K)
            total[u,u,u]+=Q*K
            for z,w in delta.items():total[z]-=w*((L+s-1)//s)
            for i in range(2):total['rem',u,2,i]-=Q-1
    check(('utot',),total)
    return len(out)
ranges=json.loads((root/'ranges.json').read_text())
gapfiles=set(json.loads((root/'gap.json').read_text()))
settings=set()
for label,(cut,ends,K) in ranges.items():
    n=int(label.split('@')[1].split('-')[0])
    c=int(label.split('-')[-3])
    assert cut==n-6 and K==15
    for H in ends:
        settings.add((n,c,max(1,H),cut,K,False))
        if any(f.startswith(label) for f in gapfiles):settings.add((n,c,max(1,H),cut,K,True))
for args in sorted(settings):audit(*args)
print(len(settings),'aggregate coefficient and entropy regrouping tests passed')
tested=0
for n in range(16,26):
    L=175-n
    t=88-n
    Q=L-t
    K=15
    for T in range(1,L+1):
        for s in range(2,7):
            # J=sum j g_j <= min(st,s(L-T)). E >= max(0,J-d(L-T)).
            # The resulting lower estimate of the RHS is decreasing in J,
            # as L-K >= Q-K, so use its maximum feasible value.
            J=min(s*t,s*(L-T))
            slack=s*t-J
            for d in range(1,s+1):
                q=d*L-s*t
                E=max(0,J-d*(L-T))
                assert d*T*T<=(q+d*K)*T-q*K+(L-K)*slack+(Q-K)*E+max(0,q-d)*max(0,K-T)
                tested+=1
            assert T*T<=(Q+K)*T-Q*K+((L+s-1)//s)*slack+(Q-1)*max(0,K-T)
            tested+=1
            if T<K:
                for c in (1,3):
                    assert T*T+2*c*T<=K*(K+2*c)-(K+1+2*c)*(K-T)
                    assert T*T-T+1+2*c<=K*(K-1)+1+2*c-K*(K-T)
print(tested,'quadratic bounds passed at worst admissible moment')
