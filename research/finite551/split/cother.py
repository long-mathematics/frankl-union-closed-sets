import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
if not __debug__:raise RuntimeError("enable assertions")
from centered import *
from fractions import Fraction
from itertools import combinations
for lab,(dims,_) in enumerate(models()):
    if lab==3:continue
    masks=[((1<<d)-1)<<sum(dims[:i]) for i,d in enumerate(dims)]
    def key(A):return profile(lab,[(A&m).bit_count() for m in masks])
    F={0}
    for A in [[],[7],[7,56],[7,56,448],[7,25],[7,11]][lab]+[15,5664,21124,30081,20574,4797,22063,16670,19533,6294,15942,25971,24293]:
        F.update([x|A for x in F])
    F.update(32767^(1<<i) for i in range(15))
    den=Counter(key(A)for A in range(32768))
    vals=Counter({(380,lab,*a):Fraction(c,den[a])for a,c in Counter(key(A)for A in F).items()})
    r=Counter(A.bit_count()for A in F)
    for k in (1,2,3):
        total=Counter()
        for j in combinations(range(15),k):
            C=sum(1<<i for i in j)
            c=key(C)
            total[c,0]+=1
            counts=Counter(A.bit_count()for A in F if A&C==C)
            for a in range(3,15):total[c,a]+=comb(15,k)*counts[a]-comb(a,k)*r[a]
        selected=[(N,L[0])for N,M,L in centered(k)[1]if len(L)==1 and next(iter(M[0][0]))[1]==lab]
        for (N,L),c in zip(selected,sorted(c for c,a in total if a==0),strict=True):
            assert N==total[c,0]
            for a,row in enumerate(L,3):
                assert sum(vals[t]*x for t,x in row.items())==total[c,a]
    print("Checked type",lab)
