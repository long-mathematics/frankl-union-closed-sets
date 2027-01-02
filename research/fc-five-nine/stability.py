"""Supplementary arithmetic checks for the stability proof."""
from fractions import Fraction as Q
from math import comb
from itertools import combinations
def delta(k,n,a):
    v=[Q(0)]*2
    for j in range(k-1):
        v.append((comb(n,j)-comb(n-a,j)-2*v[-1]-v[-2])/2)
    return v[k]
def leading(k,values):
    for i in range(k-4):
        values=[b-a for a,b in zip(values,values[1:])]
    assert min(values)==max(values)
    return values[0]
tests=0
for k in range(5,10):
    for i,bound in [(2,1),(3,2),(4,1)]:
        a=i*2
        for u in range(a,32,2):
            for z in range(min(10,i*(u-a))+1):
                q=i*(u-a)+bound-((z+1)//2)
                diff=[delta(k,n,a)-i*comb(n-u,k-3)-q*comb(n-u,k-4) for n in range(u+10,u+10+k)]
                c=leading(k,diff)
                assert c==Q(a*(a-3),4)-bound+(z+1)//2
                assert c>=1 or (i,z)==(2,0)
                tests+=1
print("Component coefficient checks",tests)
def triples(V,H):return {frozenset(H)|{a} for a in set(V)-set(H)}
fixed=triples(range(4),[0,1])
other=0
for V in combinations(range(8),4):
    for H in combinations(V,2):
        alt=triples(V,H)
        if alt==fixed:continue
        other+=1
        for T in fixed-alt:
            restricted=T if T&set(V) else T|{V[0]}
            assert restricted&set(V) and not any(y<=restricted for y in alt)
print("Distinct alternative blocks on eight points",other)
assert other==419
print("PASS")
