from exp import *
from collections import Counter
@cache
def parts(u,v=1):
    if not u:return ((),)
    return tuple((a,)+q for a in range(v,u+1) for q in parts(u-a,a))
@cache
def patterns(u):
    pats=[]
    for pp in parts(u):
        counts=[1]+[0]*u
        for b in pp:
            for a in reversed(range(b,u+1)):counts[a]+=counts[a-b]
        pats.append((pp,counts))
    return pats
def atomcuts(n,m,r,A,anti,extra=0):
    for u in range(8,n-2-extra if not anti else n-1):
        # all complementary pairs with both sides at least 4
        # atoms of the common refinement. u itself may be a mark,
        # but every proper subset of it is ordinary.
        for a in range(4,u//2+1):
            b=u-a; f=1+int(a==b)
            # For one type only, sum costs of at least one row per atom and partition.
            for h in (1,2,3):
                # total atoms up to h. Max number of such pairs with few small atoms
                opt={}
                for pp,counts in patterns(u):
                    p=min(counts[a]//f, (11//2 if u==8 else m))
                    if not p:continue
                    M=sum(i<=h for i in pp)
                    if h>=a:continue
                    opt[M]=max(opt.get(M,0),p)
                for t in range(1,min(10,u)+1):
                    # t*p - p*M <= max(t-M)*p
                    c=max([0]+[(t-M)*z for M,z in opt.items()])
                    if c>=t*20: continue
                    terms=[(k(a,b,u),t),(F(u),-f*c),(S(u),-f*c)]
                    for i in range(1,h+1):
                        terms.extend([(k(a,u-i,u),-f)]+([(k(b,u-i,u),-f)] if a!=b else []))
                    if u<n-4:terms=[(v,w) for v,w in terms if v!=S(u)]
                    r.add(terms,'atoms',u,a,h,t)

@cache
def side_bounds(a,b,h):
    # For each partition of a+b, count choices of a side of size a
    # by the number of small parts on that side.
    by_partition=defaultdict(Counter)
    for left in parts(a):
        x=Counter(left)
        small=sum(i<=h for i in left)
        for right in parts(b):
            whole=tuple(sorted(left+right))
            if small>=a:continue
            ways=math.prod(comb(whole.count(i),count) for i,count in x.items())
            by_partition[whole][small]+=ways
    return tuple(max([0]+[sum((t-z)*w for z,w in c.items() if z<t) for c in by_partition.values()]) for t in range(1,a+1))

def sidecuts(n,r,A,extra=0):
    for u in range(7,min(n,15)+1):
        pop=[(F(u),1)] if u in A else []
        if u>=n-3-extra:pop.append((S(u),1))
        for a in range(3,u-2):
            b=u-a
            for h in range(1,min(3,a-1)+1):
                partners=[]
                for i in range(1,h+1):
                    if u-i in A:partners.append((k(a,u-i,u),-1))
                    if u-i>=n-3-extra:partners.append((W(a,u-i,u),-1))
                last=-1
                for t,c in enumerate(side_bounds(a,b,h),1):
                    if c>20*t:continue
                    if t<a and side_bounds(a,b,h)[t]-c==c-last and last>=0:
                        last=c
                        continue
                    last=c
                    r.add([(k(a,b,u),t)]+partners+[(v,-c) for v,w in pop],'side',u,a,h,t)
