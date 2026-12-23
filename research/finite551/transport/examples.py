"""Direct checks on explicit examples, including the recursive deletion counts."""
from collections import Counter,defaultdict
from fractions import Fraction
from math import comb,perm,prod
import sys
from pathlib import Path
if not __debug__:raise RuntimeError("enable assertions")
folder=Path(__file__).resolve().parent
sys.path[:0]=[str(folder),str(folder.parent/"middle"),str(folder.parent/"predecessors")]
from maximum import maximum,volume,models
from layer import layer
from local import local
from test_counts import family
def sample(label):
    D=list(models())[label][0]
    masks=[((1<<d)-1)<<sum(D[:j])for j,d in enumerate(D)]
    def key(s,t=None):
        a=[(s&m).bit_count()for m in masks]
        if t!=None:a=list(zip(a,[(t&m).bit_count()for m in masks]))
        if label<4:a[:-1]=sorted(a[:-1])
        else:a[1:3]=sorted(a[1:3])
        return (380 if t==None else 381,label,*a)
    F=family(label)
    Q=[t if t in F else 0 for t in range(1<<15)]
    for i in range(15):
        for t in range(1<<15):
            if t>>i&1:Q[t]|=Q[t^(1<<i)]
    assert all(u in F for u in Q)
    p=Counter({():1})
    den=Counter(key(t)for t in range(1<<15))
    for k,v in Counter(key(t)for t in F).items():p[k]=Fraction(v,den[k])
    mult=Counter(key(Q[t],t)for t in range(1<<15))
    for k,v in mult.items():
        _,c,*a=k
        t=tuple(y for x,y in a);s=tuple(x for x,y in a)
        def possibilities(x):return Fraction(perm(len(x)),prod(perm(j)for j in Counter(x).values()))
        w=a[:-1]if label<4 else a[1:3]
        p[k]=Fraction(v,volume(D,t)*volume(t,s)*possibilities(w))
    # Transition probability includes the chance of choosing the deleted point.
    def mark(path,freq):
        nxt=defaultdict(Counter)
        for t,v in freq.items():
            for i in range(15):
                if t>>i&1:
                    u=Q[t^(1<<i)]
                    if u:nxt[u.bit_count()][u]+=v/path[-1]
        for a,ft in nxt.items():
            q=path+(a,)
            p[local(q,0,0,0)]=sum(ft.values())
            mark(q,ft)
    mark((15,),{32767:Fraction(1)})
    for name,rows in tests:
        assert all(sum(v*p[k]for k,v in r.items())<=0 for r in rows)
        print('Layer',label,name,'checks',len(rows))

from transport import transport
def test(c):
    root=(1<<15)-1
    pairs=[(1<<(2*i),2<<(2*i))for i in range(c)]
    # Allowed star patterns are 00, 10, 11. Joining monotone patterns
    # cannot decrease the number of roots, leaves or isolated points.
    def present(a):
        if not a:return True
        if any(a&y and not a&x for x,y in pairs):return False
        u=a>>(2*c)
        return u.bit_count()>=(8 if c==3 else 9) if any(a&x for x,y in pairs) else u.bit_count()>=5
    F={a for a in range(1<<15)if present(a)}
    assert len(F)>=301
    assert sum((root^1<<i) in F for i in range(15))==15-c
    for x,y in pairs:
        assert sum(bool(a&x)for a in F)*2<len(F)
        assert sum(not a&x and (a|x)in F for a in F)>=5
    totals=Counter()
    for a in F:
        r=a.bit_count()
        d=sum(not a>>i&1 and (a|1<<i) in F for i in range(15))
        t=sum(a>>i&1 and (a^1<<i) in F for i in range(15))
        for x,y in pairs:
            if not a&x and (a|x) in F:totals[312,r,d,t]+=1
            if a&x and not a&y:totals[315,r,d,t]+=1
            if a&y and (a^y) in F:totals[314,r,d,t]+=1
    P=Counter({():1,(14,):Fraction(15-c,15)})
    for k,w in totals.items():P[k]=Fraction(w,3*comb(15,k[1]))
    checks=list(transport(301))
    assert all(sum(P[k]*w for k,w in z.items())<=0 for z in checks)
    print('Centers',c,'members',len(F),'inequalities',len(checks))
if __name__=='__main__':
    tests=[(gen.__name__,list(gen()))for gen in (maximum,layer)]
    for j in range(6):sample(j)
    for c in (1,2,3):test(c)
