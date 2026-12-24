"""Count labelled four-set pairs directly before grouping for a fixed row."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from labelled import compressed,square,four,fullforms
from collections import Counter,defaultdict
from itertools import combinations
if not __debug__:raise RuntimeError("enable assertions")
def signature(a):return tuple((a&m).bit_count()for m in (7,56,448,32256))
def sort(x):return (*sorted(x[:3]),x[3])
def single(x):return (380,3,*sort(signature(x)))
def ordered(a,b):
    return (382,*sort(tuple(zip(signature(a),signature(b),signature(a&b)))))
def direct(a,b):
    if a==b:return single(a)
    if b.bit_count()==4:return min(ordered(a,b),ordered(b,a))
    if b&32256==0 and all(t in (0,3)for t in signature(b)):return single(a)
    return ordered(a,b)
assert four==[sum(1<<i for i in u)for u in combinations(range(15),4)]
Q=square()
for i,a in enumerate(four):
    for j in range(i+1):
        assert Q[i][j]==Q[j][i]==direct(a,four[j])
print("Checked all ordered pairs of",len(four),"four-sets")
for B in [56+448,7+56+448,1+8+192+1536,8+192+3584,32763]:
    b=signature(B)
    assert b==sort(b)
    groups=defaultdict(list)
    for i,a in enumerate(four):groups[direct(a,B)].append(i)
    G=list(groups.values())
    M=compressed(b)
    assert len(G)+2==len(M)
    for i,g in enumerate(G):
        for j,h in enumerate(G):
            assert Counter(Q[a][c]for a in g for c in h)==M[i][j]
        assert Counter(single(four[a]) for a in g)==M[i][-2]==M[-2][i]
        assert Counter(direct(four[a],B)for a in g)==M[i][-1]==M[-1][i]
    assert M[-2][-2]=={single(0):1}
    assert M[-1][-2]==M[-2][-1]==M[-1][-1]=={single(B):1}
    v=[(11*i%19)-9 for i in range(len(M))]
    out=Counter()
    for i,line in enumerate(M):
        for j,cell in enumerate(line):
            for k,n in cell.items():out[k]-=n*v[i]*v[j]
    assert Counter(next(fullforms([(b,v)])))==out
    print("Direct count matched",b,len(M))
