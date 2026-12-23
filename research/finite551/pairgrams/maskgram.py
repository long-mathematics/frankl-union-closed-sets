"""Evaluate every matrix on a labelled union-closed test family."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from check_pair import F,p,order,single,sig,val,four,den,V
from fourgram import matrices,gram
from eventgram import event
from collections import Counter
from fractions import Fraction
from math import comb
from limits import var
positions=sorted(set(single(A)[2:]for A in four))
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
for l,(U,M) in enumerate(matrices()):
    n=len(U)
    sets=[[B for B in rows if B.bit_count()==r] for r in U]+[[A for A in AA if single(A)[2:]==o]for o in positions]
    if l==0:sets.append([0])
    for i,S in enumerate(sets):
        for j,T in enumerate(sets):
            want=sum(gram(a,b,a+b-h,l)*z for (a,b,h),z in weights.items() if a==U[i]and b==U[j])if max(i,j)<n else sum(gram(A.bit_count(),B.bit_count(),(A|B).bit_count(),l)for A in S for B in T)
            assert val(M[i][j])==want,(l,i,j,want,val(M[i][j]))
    print('Order',l,'dimension',len(M))
for key,div in den.items():
    b=key[2:]
    if not 5<=sum(b)<=14:continue
    M=event(b)
    x=[sum(single(A)[2:]==a for A in AA) for a in positions]+[1]
    prob=p[key]
    for i,z in enumerate(x):
        for j,w in enumerate(x):
            assert val(M[i][j])==z*w
        assert val(M[i][-1])==val(M[-1][i])==z*prob
    assert val(M[-1][-1])==prob
print('All event matrices matched')
