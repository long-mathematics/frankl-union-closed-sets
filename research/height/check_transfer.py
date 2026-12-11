"""Finite arithmetic in seven-lines.md. These tests do not verify the combinatorial proof."""
from fractions import Fraction as F
from math import comb
if not __debug__:
    raise RuntimeError("Assertions required")

for b in range(2,5):
    assert 3*b<=2*(2*b-1)
for v in range(4,7):
    cap=v-3
    full,r=divmod(v,cap)
    assert comb(v,2)-full*comb(cap,2)-comb(r,2)>=3*(v-3)
assert 3*(4+1)-comb(4,2)==9
for t in range(3,9):
    assert 3*(t+1)+3>=comb(t,2)
for t,G in [(9,7),(10,9),(11,10)]:
    for g in range(6,G):
        p=(comb(t,2)+5)//6
        q=(t*g+2)//3
        low=1+F(3*t,4)+g+F(3*q,4)+(F(t,4)-2)*F(8*p+11*q-t,12-t)
        high=sum(comb(g,i) for i in range(4))
        print("Core",t,"exterior",g,"lower",low,"upper",high)
        assert low>high
    assert 3*(t+1)+comb(G-3,2)>=comb(t,2)
    assert 5*(t+1)>comb(t,2)
for l in range(1,4):
    assert 6*(l-1+F(2*l,min(l,3)))>=8*l
assert 20*F(3,8)<8
print("Passed arithmetic in the short-line transfer")
