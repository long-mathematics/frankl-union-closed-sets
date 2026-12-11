"""Exact checks for local-lines.md, extending check_five.py."""
from math import comb
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")

# Rank-three core.
pairs = 0
for t in range(3,9):
    assert 3*(t+1)+3 >= comb(t,2)
for t in range(9,15):
    assert 7*(t+1) >= comb(t,2)
    for l in [3,4]:
        for g in range(l+3,30):
            if (2*l-3)*(t+1)+comb(g-l,2) >= comb(t,2):
                break
            pairs += 1
            p = (comb(t,2)+9)//10
            q = max(t, t*g - comb(g-3,2) if l==3 else t*g-comb(g,2))
            if t==9:
                lower = t-2+F(3*q,4)
            else:
                delta = F(10*p+14*q-t,15-t)
                lower = F(4*(t+q),5) + (F(t,5)-2)*delta
            assert lower > comb(g,3), (t,l,g,lower,comb(g,3))
        else:
            raise AssertionError("No threshold reached")
print("Core parameters ruled out:",pairs)


def profiles(b, size, left, lines=()):
    if size == 2:
        yield lines + (2,)*left
        return
    lim = min(left//comb(size,2), b*((b-1)//(size-1))//size)
    for c in range(lim+1):
        J = lines + (size,)*c
        if sum(J) - comb(len(J),2) > b:
            continue
        if len(J)>1 and J[0]+J[1]-1>b:
            continue
        if len(J)>2 and J[0]+J[1]-1==b and J[2]>2:
            continue
        yield from profiles(b,size-1,left-c*comb(size,2),J)


count = 0
for b in range(5,14):
    for J in profiles(b,b-1,comb(b,2)):
        if 4 not in J and 5 not in J:
            continue
        count += 1
        need = F(140*(b-5)*J.count(5),max(6,b-3))+F(60*(b-4)*J.count(4),max(8,b-1))
        supply = sum(comb(j,2)*(b-j-1)+comb(b-j,2) for j in J)
        assert supply>=need, (J,supply,need)
print("Plane profiles checked with longer lines:",count)
