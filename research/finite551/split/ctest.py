import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
if not __debug__:raise RuntimeError("enable assertions")
from checkinc import *
from centered import centered,centerforms,models,profile
for k in [1,2,3]:
    G,blocks=centered(k)
    r=list(range(3,15))
    classes={}
    direct=Counter()
    targets=Counter()
    S=Counter(B.bit_count()for B in F)
    for u in combinations(range(15),k):
        C=sum(1<<i for i in u)
        c=order(sig(C))
        classes.setdefault(c,[]).append(C)
        rank=Counter(B.bit_count()for B in F if B&C==C)
        rank={i:rank[i]*comb(15,k)-S[i]*comb(i,k)for i in r}
        features=Counter(cell(sig(A),sig(C),sig(A&C)) for A in AA)
        features[()]=1
        for a,x in rank.items():
            for b,y in rank.items():direct[a,b]+=x*y
        for a,x in features.items():
            for b,y in rank.items():targets[c,a,b]+=x*y
    for i,a in enumerate(r):
        for j,b in enumerate(r):assert val(G[i][j])==direct[a,b],(i,j,val(G[i][j]),direct[a,b])
    for c,(N,M,L) in zip(sorted(classes),blocks):
        assert N==len(classes[c])
        K=column(c)[0]+[()]
        for i,a in enumerate(K):
            for j,b in enumerate(r):assert val(L[i][j])==targets[c,a,b],(c,a,b,val(L[i][j]),targets[c,a,b])
    print('Centered',k)
