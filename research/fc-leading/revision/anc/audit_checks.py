"""Additional manuscript consistency checks. Run in anc with main.tex in its parent directory."""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as Q
import re,json,hashlib
base=Path(__file__).resolve().parent
data=base/'certificates.json'
if not data.exists(): data=base.parent/'four-sets'/'certificates.json'
assert __debug__
assert hashlib.sha256(data.read_bytes()).hexdigest()=='7f8326227752fd5ec5577786433e5173b8f74383f2f47219736cb4544fdcc0a0'
D=json.loads(data.read_text())
paper=(base.parent/'main.tex').read_text()
table=re.findall(r'(\d+)&([BC])&([0-9,]+)',paper)
assert len(table)==17 and set(int(t[0]) for t in table)==set(range(17))
for i,kind,masks in table:
    t,*a=D[i]
    assert list(map(int,masks.split(',')))==t
    assert (kind=="C")==bool(i=="13" or a[0])
    if kind=="C":
        W=Q(25,4) if i=='13' else Q(sum(a[2]),a[1])
        assert 1<=W<=Q(25,4)
        assert 20>=3*W+1 and 20+1-3*W>=2 and 20-2*W>=2
print('PASS table, certificate digest and suspension constants')
# Independent finite seed.
G=(7,11,15)
rows=[]
for j in range(4):
    B={x for x in range(16) if not x>>j&1 or any(t>>j&1 and x&t==t for t in G)}
    assert all(x|y in B for x in B for y in B.union(G))
    rows.append([sum(2*(x>>i&1)-1 for x in B) for i in range(4)])
assert rows==[[-5,3,1,1],[3,-5,1,1],[2,2,-6,0],[2,2,0,-6]]
assert [sum(w*r[i] for w,r in zip([5,5,2,2],rows)) for i in range(4)]==[-2]*4
print('PASS ordered-block seed')
# Independent small-instance stress test of pooled counting inequalities,
# without requiring simultaneous scarcity, over all union-closed tests on 4 points.
V=15
def count(B,C):
    L=sum(not x&C and x|C not in B for x in B)
    H=sum(x&C==C and x^C not in B for x in B)
    M=len({x|C for x in B}-B)
    return L,H,M
cases=0
for mask in range(1<<16):
    B={x for x in range(16) if mask>>x&1}
    if any(x|y not in B for x,y in combinations(B,2)):continue
    cases+=1
    cnt={c:count(B,c) for c in range(1,16)}
    for c,(l,h,m) in cnt.items():
        assert l<=m
        r=c.bit_count()
        for p in (1,2):
            petals=[z for z in cnt if not z&c and z.bit_count()==p]
            for t in range(1,(4-r)//p+1):
                for P in combinations(petals,t):
                    if any(x&y for x,y in combinations(P,2)):continue
                    e=sum(cnt[c|x][2] for x in P)
                    assert sum(cnt[x][0] for x in P)<=(2**r-1)*h+2**r*e
                    assert t*m<=2**p*(sum(cnt[x][1] for x in P)+e)
                    assert all(cnt[c|x][1]<=h+cnt[x][1] for x in P)
print('PASS exchange and splitting inequalities on',cases,'labelled union-closed tests including the empty family')
