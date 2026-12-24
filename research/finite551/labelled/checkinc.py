"""Compare all three blocks of the incidence matrix against direct counts."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from check_pair import F,p,order,single,sig,val,four,den,V
from collections import Counter
from fractions import Fraction
from math import comb
from limits import var
from itertools import combinations
from incidence import pieces,column,cell,incforms
if not __debug__:raise RuntimeError("enable assertions")
rows=sorted(F-{V})
weights=Counter()
for A in rows:
    a=A.bit_count()
    for B in rows:
        b=B.bit_count()
        weights[a,b,(A&B).bit_count()]+=1
for (a,b,h),z in weights.items():
    p[var(a,b,h,15)]=Fraction(z,comb(15,a)*comb(a,h)*comb(15-a,b-h))
AA=[A for A in rows if A.bit_count()==4]
for k in [1,2,3]:
    G,blocks=pieces(k)
    r=[15]+list(range(3,15))
    classes={}
    direct=Counter()
    targets=Counter()
    for u in combinations(range(15),k):
        C=sum(1<<i for i in u)
        c=order(sig(C))
        classes.setdefault(c,[]).append(C)
        rank=Counter(B.bit_count()for B in F if B&C==C)
        features=Counter(cell(sig(A),sig(C),sig(A&C)) for A in AA)
        features[()]=1
        for a,x in rank.items():
            for b,y in rank.items():direct[a,b]+=x*y
        for a,x in features.items():
            for b,y in rank.items():targets[c,a,b]+=x*y
            for b,y in features.items():targets[c,a,b]+=x*y
    for i,a in enumerate(r):
        for j,b in enumerate(r):assert val(G[i][j])==direct[a,b]
    for c,(N,M,L) in zip(sorted(classes),blocks,strict=True):
        assert N==len(classes[c])
        K=column(c)[0]+[()]
        for i,a in enumerate(K):
            for j,b in enumerate(K):assert N*val(M[i][j])==targets[c,a,b],(c,a,b)
            for j,b in enumerate(r):assert val(L[i][j])==targets[c,a,b],(c,a,b,val(L[i][j]),targets[c,a,b])
    print("All entries matched for k =",k)
import json
from triangles import tri_rows
directions=json.loads(Path(__file__).with_name('inc17.json').read_text())
tags=json.loads(Path(__file__).with_name('tri17.json').read_text())
assert all(val(row)<=0 for row in tri_rows(tags))
assert all(val(row)<=0 for row in incforms(directions))
print("Checked",len(tags),"triangles and",len(directions),"incidence directions")
