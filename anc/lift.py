"""The four-point witness and polynomial identities."""
from itertools import combinations
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")

def subsets(S):
    return (frozenset(t) for r in range(len(S)+1) for t in combinations(sorted(S),r))

def lift():
    V=set('abcd')
    cube=list(subsets(V))
    G=[x for x in cube if set('abc')<=x or set('abd')<=x]
    assert len(G)==3
    net=[0]*4
    for v,m in zip('abcd',[5,5,2,2]):
        B={x for x in cube if v not in x or any(v in y and y<=x for y in G)}
        assert set(G)<=B and all(x|y in B for x in B for y in B)
        for i,z in enumerate('abcd'):
            net[i]+=m*sum(1 if z in x else -1 for x in B)
    print('Four-point lift',net)
    assert net==[-2]*4

def polynomial(k):
    def q(n):
        a=[Q(0)]*2
        for r in range(2,k+1):
            a.append((comb(n,r-2)-(r==2)-2*a[-1]-a[-2])/2)
        return a[k]
    def L(t): return 2*comb(t,k-3)+comb(t,k-4)
    for n in range(k+1):
        assert q(n+4)-q(n)==L(n)
    for b in range(1,13):
        row=[q(n+b)-q(n) for n in range(k)]
        c=[]
        while row:
            c.append(row[0])
            row=[y-x for x,y in zip(row,row[1:])]
        assert c[-1]==c[-2]==0 and c[k-3]==Q(b,2) and c[k-4]==Q(b*(b-3),4)

if __name__=='__main__':
    lift()
    for k in range(5,10):
        polynomial(k)
        print(k,'difference coefficients checked at steps 1 through 12')
    print('PASS')
