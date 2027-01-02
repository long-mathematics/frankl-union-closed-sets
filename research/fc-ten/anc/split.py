"""Independent local/tail certificate, using integer masses and rational prices."""
from fractions import Fraction as Q
from itertools import product,combinations
if not __debug__: raise RuntimeError("enable assertions")

def subsets(A):
    for r in range(len(A)+1):
        for t in combinations(sorted(A),r):
            yield frozenset(t)

V=frozenset("abcd")
C=[frozenset("abc"),frozenset("abd")]
# Fixed masses in the order a,b,c,d. A code word lists the two core masses
# followed by the exception mass. * refers to the second bonus.
codes={'a':'212 220 300 030','c':'210 210 202 020',
       'ab':'111 111 200 020','ac':'454 650 703 080',
       'cd':'330 330 402 042','*':'551 551 800 080'}
prices={'a':(5,4,3,3),'c':(3,3,4,2),'ab':(3,3,2,2),'ac':(13,11,10,8),
        'cd':(6,6,6,6),'acd':(9,8,7,7),'*':(12,12,9,9)}
M={'a':2,'c':2,'ab':2,'ac':8,'cd':4,'acd':8,'*':2}

def masses(key,v,source):
    if key!='acd':
        word=codes[key].split()['abcd'.index(v)]
    else:
        s=''.join(sorted(source))
        if v=='a':
            word={'':'621','b':'270','c':'603','d':'063','cd':'801'}[s]
        elif v=='b':
            word={'':'440','a':'440','c':'800','d':'080','cd':'800'}[s]
        elif v=='c':word='700' if 'b' in s else '502'
        else:word='070' if 'b' in s else '052'
    return list(map(int,word))

def local(key):
    x=frozenset('ab' if key=='*' else key)
    edges=C+[x]
    p=dict(zip('abcd',prices[key],strict=True))
    n=0
    max_tail=0
    full_tight=0
    for v in sorted(V):
        points=V-{v}
        def free(source):
            return not any(v in e and e<=(source|{v}) for e in C)
        rows={}
        for source in subsets(points):
            if not free(source):continue
            w=masses(key,v,source)
            assert sum(w)==p[v]-(key=='*') and min(w)>=0
            assert all(v in e or not z for e,z in zip(edges,w))
            rows[source]=w
        for q in subsets(points):
            # Group difference union B must lie in every core link at q.
            allowed=q
            for e in C:
                if v in e and e<=q|{v}:allowed=allowed&e
            for B in subsets(allowed):
                for H in subsets(B):
                    base=tail=0
                    for source,row in rows.items():
                        if not q-B<=source<=q-H:continue
                        d=q-source
                        if d:
                            base+=sum(w for e,w in zip(edges,row) if d<=e)
                        if d<=x:tail+=row[2]
                    b=1+len(H)
                    budget=sum(p[u] for u in B)+(p[v] if H else 0)
                    assert b*base<=budget,(key,v,q,B,H)
                    if free(q):
                        assert b*tail<=M[key] and b*tail<=sum(p[u] for u in B)+p[v]
                        max_tail=max(max_tail,b*tail)
                    if B:
                        n+=1
                        full_tight+=b*base==budget
    print(key,'nonempty local tests',n,'tight',full_tight,'tail coefficient',max_tail)
    assert max_tail==M[key]

def g(P):return Q(3*(P[0]+P[1])+P[2]+P[3],13)
def chain(key,start=None):
    blocks=[prices[key]]
    for i in range(1,5):
        h=sum(map(g,blocks))
        P=(12,12,9,9) if i==start else (Q(21,2),Q(21,2),8,8)
        blocks.append(tuple(a*h for a in P))
    final=sum(map(g,blocks))
    return blocks,final

def ratios(L):
    L=sorted(L)
    return [sum(L[:i])/((1<<i)-1) for i in range(1,len(L)+1)]
def single(key):
    B,h=chain(key)
    r=10-len(key)
    cheapest=[None]*r
    ways=0
    # All occupancies in the four later blocks and the outside.
    for nums in product(range(5),repeat=4):
        rem=r-sum(nums)
        if rem<0 or (key=='ab' and nums==(4,4,0,0)):continue
        worst=[a for i,count in enumerate(nums,1) for a in sorted(B[i])[:count]]+[h]*rem
        ways+=1
        for i,z in enumerate(ratios(worst)):
            if cheapest[i] is None or z<cheapest[i]:cheapest[i]=z
    assert min(cheapest)>=M[key]
    print(key,'occupancies',ways,'min prefix ratio',min(cheapest),'at',cheapest.index(min(cheapest))+1)

def overlaps():
    for start in [None,1,2]:
        B,h=chain('ab',start)
        L=B[1]+B[2]
        print('second start',start,'first tail total',sum(L),'minimum ratio',min(ratios(L)))
        if not start:
            assert min(ratios(L))<M['ab']
            continue
        H=sum(map(g,B[:start]))
        assert B[start]==tuple(z*H for z in prices['*'])
        assert min(ratios(L))>=M['ab']
        L2=[a/H for a in B[start+1]+B[start+2]]
        print('normalized second total',sum(L2),'minimum ratio',min(ratios(L2)))
        assert min(ratios(L2))>=M['*']

if __name__=='__main__':
    assert set(prices)-{'*'}=={''.join('ab'[:len(s&set('ab'))]+'cd'[:len(s&set('cd'))])
        for s in subsets(V) if s and not any(c<=s for c in C)}
    for key in prices:
        local(key)
        if key!='*':single(key)
    overlaps()
    print('PASS')
