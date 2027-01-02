"""Independent grouped-receiver tests. All prices exact. No imported certificates."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter
from math import lcm,comb
if not __debug__:raise RuntimeError("assertions required")

def subsets(s):
    for n in range(len(s)+1):
        yield from map(frozenset,combinations(s,n))
def charge(p,subset):return sum(p[i] for i in subset)
def times(u,P):return tuple(u*a for a in P)
def rate(P):return Q(3*sum(P)-2*(P[2]+P[3]),13)
def replace(P,i,amt):return tuple(x+amt*(i==j) for j,x in enumerate(P))
def rho(P,n=None):
    # Minimize by a take-or-skip recurrence, without ordered prices.
    costs={0:0}
    for a in P:
        costs={j:min(costs.get(j,sum(P)+1),costs.get(j-1,sum(P)+1)+a)
               for j in range(len(costs)+1)}
    return min(Q(x,2**j-1) for j,x in costs.items() if j and (not n or j<=n))

abc,abd=map(frozenset,((0,1,2),(0,1,3)))
V=frozenset(range(4))
X=(300,300,201,201)
O=(Q(21,2),Q(21,2),8,8)
P0=(3,3,2,2)
Ptip=(3,3,Q(7,3),2)
single={(0,):('212','220','300','030'),(2,):('210','210','202','020'),
        (0,1):('111','111','200','020'),(0,2):('454','650','703','080'),
        (2,3):('330','330','402','042'),(0,2,3):None}
sv={x:tuple(sum(map(int,c)) for c in codes) if codes else (9,8,7,7) for x,codes in single.items()}
masks=[x for x in subsets(V) if x and not (abc<=x or abd<=x)]
assert len(masks)==12
def normalize(x):
    pi=[0,1,2,3]
    for i in (0,2):
        if i not in x and i+1 in x:pi[i],pi[i+1]=pi[i+1],pi[i]
    assert {frozenset(pi[i] for i in e) for e in [abc,abd]}=={abc,abd}
    return tuple(sorted(pi[i] for i in x))
assert set(map(normalize,masks))==set(single)

def pooled(links,lists):
    # Generate a domain from its antichain of maximal elements.
    points=set.union(*map(set,links))
    allsets=list(subsets(points))
    valid=[x for x in allsets if not any(e<=x for e in links)]
    table={}
    for p,v,u in lists:
        den=lcm(*(Q(a).denominator for a in (*p,v,u)))*60
        table[p,v,u]=({(R,j):int(den*min(charge(p,R),Q(charge(p,R)+v,j)))
                       for R in allsets for j in range(1,6)},int(den*u))
    cnt=dom=0
    for antichain in subsets(valid):
        if not antichain or any(a<b or b<a for a,b in combinations(antichain,2)):continue
        dom+=1
        D={x for top in antichain for x in subsets(top)}
        # For each x, find minimal increments by checking all proper subsets.
        arrivals={}
        for x in D:
            for inc in subsets(points-set(x)):
                y=x|inc
                if y not in D and all(x|d in D for d in subsets(inc) if d!=inc):
                    arrivals.setdefault(y,{})[x]=inc
        for Z in subsets(D):
            if not Z or any(a|b in D-Z for a,b in combinations(Z,2)):continue
            cnt+=1
            bill=[]
            for src in arrivals.values():
                diffs=[src[x] for x in Z.intersection(src)]
                if diffs:
                    bill.append((frozenset.union(*diffs),len(frozenset.intersection(*diffs))+1))
            for caps,target in table.values():
                assert sum(caps[key] for key in bill)>=len(Z)*target
    print("pooled",len(points),"domains",dom,"nonempty pairs",cnt,"vectors",len(table))
    return dom,cnt
def pool_checks():
    # Also check the internal pools at the actual raised neighbor prices.
    usage={2:set(),3:set()}
    for changed in [None,0,2]:
        p=replace(O,changed,1)
        for i in V-{changed}:
            coords=(1-i,2,3) if i<2 else (0,1)
            u=tuple(p[t] for t in coords)
            usage[len(coords)].add((u,p[i],p[i]-1))
    assert pooled([{0,1}],usage[2])==(4,14)
    assert pooled([{0,1},{0,2}],usage[3])==(10,86)
    prices=[*sv.values(),X,O,Ptip,replace(O,0,1),replace(O,2,1)]
    assert pooled([abc,abd],[(p,rate(p),rate(p)) for p in prices])==(133,30865)

# Check the *grouped* source test directly, including fixed centers. Given
# local S and J, let t be the number of tail differences and l the number
# of tail centers. The budget model for the tail is M*(2**t-1).
# For l=0 the bill is affine in 2**t. For l>=1, (1+|J|+l)/2**l
# is largest at l=1. Check intercept and slope with the actual local prices.
cnt=Counter()
def adaptive(v,s):
    if v in (0,1):
        if 2 in s and 3 in s:code=('801','800')[v]
        elif 2 in s:code=('603','800')[v]
        elif 3 in s:code=('063','080')[v]
        elif s:code=('270','440')[v]
        else:code=('621','440')[v]
    elif v==2:code='700' if 1 in s else '502'
    else:code='070' if 1 in s else '052'
    return tuple(map(int,code))
def grouped(P,v,x,row,M,inc=0):
    edges=(abc,abd,frozenset(x))
    inside=[e-{v} for e in (abc,abd) if v in e]
    def occupied(s):return [l for l in inside if l<=s]
    for q in subsets(V-{v}):
        # Reconstruct each possible source from the receiver. Keep different
        # contributing edges separate even if the differences coincide.
        records=[]
        for source in subsets(q):
            if occupied(source):continue
            a=row if row is not None else adaptive(v,source)
            assert sum(a)+inc==P[v] and min(a)>=0
            for i,(e,m) in enumerate(zip(edges,a)):
                if m:
                    assert v in e
                    if q-source<=e:records.append((q-source,i,m))
        for S in subsets(q):
            if any(S-l for l in occupied(q)):continue
            for J in subsets(S):
                k=1+len(J)
                local=sum(m for d,i,m in records if d and J<=d<=S)
                # No tail difference
                rhs=charge(P,S)+(P[v] if J else 0)
                assert k*local<=rhs
                cnt['local']+=1
                if occupied(q):continue
                per=sum(m for d,i,m in records if i==2 and J<=d<=S)
                # Tail, no tail center. At 2**t=1 checked above.
                assert k*per<=M
                # At least one tail center. 2**t >= 2.
                assert (k+1)*per<=charge(P,S)+P[v]+M
                assert (k+1)*per<=2*M
                cnt['tail']+=2
def one():
    for x,codes in single.items():
        P=sv[x]
        assert rate(P)>1
        h=rate(P);a=[]
        for _ in range(3):
            a+=times(h,O)
            h+=rate(times(h,O))
        assert min(a[8:])>max(a[:8]) and min(a[4:8])>max(a[:4])
        assert h*min(O)>max(a)
        # Check all allowed subconfigurations of the first 12 tail points.
        m=min(Q(charge(a,s),2**len(s)-1) for s in subsets(range(12))
              if s and len(s)<=10-len(x) and not (x==(0,1) and set(range(8))<=s))
        for v in V:
            row=tuple(map(int,codes[v])) if codes else None
            grouped(P,v,x,row,min(8,m))
        print("single",x,"available",m)
def bonus(P,pair):
    M=rho(pair)
    assert M>=2
    for v in (0,1):grouped(P,v,(0,1),(1,1,1),M)
    grouped(P,3,(),(0,2,0),0)
    if P==P0:grouped(P,2,(),(2,0,0),0)
def repeat():
    # All subsets of one group. Strengthen the propagation factor to 2**13.
    h=1;B=[]
    for p in [X,O,O]:
        B.append(times(h,p))
        h+=rate(B[-1])
    assert h==Q(18747760,2197)>8192
    end=B[1]+B[2]
    prices=B[0]+end
    assert rho(end)==Q(573685,2873)>194
    for v in (0,1):grouped(X,v,(0,1),(101,101,97),194,1)
    grouped(X,2,(),(200,0,0),0,1)
    grouped(X,3,(),(0,200,0),0,1)
    assert rho(prices)==Q(974957,76895)>12
    # State transition. Start with coefficient C=12*h_in. After a
    # subset u, residual coefficient C*2^|u| must fit the next group.
    for u in subsets(range(12)):
        assert charge(prices,u)>=12*(2**len(u)-1)
        assert 12*2**len(u)<=12*h
    print('repeated group',h,'rho',rho(prices),'all 4096 transitions')
    return h
def heads():
    # Use an arbitrary labeled mask, normalized by automorphisms.
    margins=[]
    for j,raw in product(range(3),masks):
        x=normalize(raw)
        use_tip=2 in x
        P=P0 if j else Ptip if use_tip else sv[x]
        b=[P];H=[0,rate(P)]
        for i in range(1,5):
            z=replace(O,2 if use_tip else 0,1) if j==i else O
            b.append(times(H[i],z));H.append(H[i]+rate(b[i]))
        if j or use_tip:bonus(P,b[1]+b[2])
        # Test the two overlapping rich tens separately, without
        # assuming that a second edge of size ten is itself actual.
        if j and x==(0,1):
            grouped(b[j],0,x,times(H[j],(4,4,Q(5,2))),rho(b[j+1]+b[j+2]),H[j])
        early=sum(b[j+1:3],())
        m=7 if j==0 and x==(0,1) else len(early)
        budget=2 if not j else 6*H[j]
        # Adversarial early portion and *all* later portions via the
        # transition. The bound at t=0 and its slope suffice.
        for s in subsets(range(len(early))):
            if len(s)>m:continue
            assert charge(early,s)>=budget*(2**len(s)-1)
            assert 12*H[3]>=budget*2**len(s)
            cnt['early']+=1
        margins.append(Q(12*H[3],budget*2**m))
        if j:
            row=(Q(13,2),0,Q(3,2)) if use_tip else (4,4,Q(5,2))
            grouped(b[j],2 if use_tip else 0,x,times(H[j],row),budget,H[j])
        elif use_tip:grouped(P,2,x,(Q(11,6),0,Q(1,2)),budget)
        else:
            for v,code in enumerate(single[x]):grouped(P,v,x,tuple(map(int,code)),budget)
    print("36 labeled starts, least joining ratio",min(margins))
    # Negative controls. The unmodified first vector fails on all eight
    # points, and ordinary groups cannot pay for arbitrary full tails.
    h=rate(P0);plain=()
    for _ in range(3):
        a=times(h,O);plain+=a;h+=rate(a)
    assert sum(plain[:8])==Q(85470,169)<510
    assert h/rate(P0)<4096
    print('negative controls',sum(plain[:8]),'vs 510, growth',h/rate(P0),'vs 4096')
if __name__=='__main__':
    pool_checks();one();repeat();heads()
    print(dict(cnt))
    print("PASS")
