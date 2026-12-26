"""Verify the sharp frequency theorem with integer polynomial identities."""
import json
from fractions import Fraction
from itertools import combinations
from collections import Counter
from verify import HERE, NEG, closure, parse, act
import sharp_upper

def prove(name):
    data = json.loads((HERE/'sharp'/(name+'.json')).read_text())
    T = parse(NEG[name][0])
    assert data['triples']==list(T)
    w,t,D,perms,rows = (data[k] for k in
        ('weights','threshold','denominator','permutations','rows'))
    n = len(w)
    N = 1<<n
    assert all(type(v)==int and v>0 for v in w+[t,D])
    assert perms and max(closure(T))==N-1
    text,p,q,_ = sharp_upper.UPPER[name]
    assert parse(text)==T and t*q==sum(w)*p
    G = closure(T)
    forced = [{a|g for g in G} for a in range(N)]
    coeff = Counter()
    def product(a,b):
        if b in forced[a]:
            return (a,)
        if a in forced[b]:
            return (b,)
        return tuple(sorted([a,b]))
    for perm in perms:
        assert sorted(perm)==list(range(n))
        f = [act(perm,a) for a in range(N)]
        assert {f[a] for a in T}==set(T)
        for m,x,k,P,Q in rows:
            assert type(m)==int and m>0
            assert k in (0,1,2) and len(P)==max(1,len(Q))
            assert all(type(a)==int and 0<=a<N for a in [x]+P+Q)
            x = f[x]
            P,Q = [f[a] for a in P],[f[a] for a in Q]
            if Q:
                assert len(set(Q))==len(Q)
                assert all(P[0] in forced[a] or (k==0 and P[0] in forced[a|x]) for a in Q)
                if len(Q)>1:
                    assert len(set(P[1:]))==1
                    assert all(a|b==P[1] for a,b in combinations(Q,2))
            for sign,terms in ((1,P),(-1,Q)):
                for a in terms:
                    if k==2:
                        coeff[(a,)] += sign*m
                        coeff[product(x,a)] -= sign*m
                    else:
                        coeff[product(x,a)] += sign*m
    assert all(len(mono)==1 or val==0 for mono,val in coeff.items())
    for a in range(N):
        cost = sum(v for i,v in enumerate(w) if a>>i&1) - t
        assert coeff[a,]==cost*D*len(perms), (name,a,coeff[a,],cost)
    print('lower',name,Fraction(t,sum(w)),'rows',len(rows),'expanded',len(rows)*len(perms),
          'denominator',D,'monomials checked',len(coeff))
    return len(rows),len(rows)*len(perms)

if __name__=='__main__':
    assert set(NEG)==set(sharp_upper.UPPER)
    checks = [prove(name) for name in NEG]
    print('total rows and expanded rows',tuple(map(sum,zip(*checks))))
    for name in NEG:
        sharp_upper.check(name)
    print("PASS")
