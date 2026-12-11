"""Exact arithmetic checks used in five-lines.md. Run with Python 3.10+."""
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError('Assertions required')


# Loads of individual line lifts using the largest rate at the destination.
for b in range(2,6):
    assert F(3*b,2*(2*b-1)) <= 1
    for price,r in [(2,9), (F(25,12),14)]:
        assert price * (F(b-1,2*b-1) + F(1,2*r+1)) <= 1
print("Line lift rates checked")


# A class of size i has 0..i active labels.
def demand(r):
    return F(7*r,2) if r<=8 else 3*r if r<=13 else F(35*r,12)


def partitions(total, cap):
    if not total:
        yield ()
    for i in range(min(total,cap),0,-1):
        for p in partitions(total-i,i):
            yield (i,) + p


num = 0
d = [max(demand(r) for r in range(i+1)) for i in range(33)]
for v in range(4,33):
    for part in partitions(v,v-3):
        num += 1
        residual = sum(d[i]+comb(i,2) for i in part) - comb(v,2) - 8
        assert residual <= min(12,F(90,v+1))
print("Exterior classes:",num,"partitions")
# For v>=33 the following inequality suffices without any extra amount.
assert F(33-3,12) >= F(5,2)
assert 4*(31-4)+8 >= F(7*31,2)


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
            q = max((t*g+3)//4, t*g - comb(g-3,2) if l==3 else t*g-comb(g,2))
            if t==9:
                lower = t-2+F(3*q,4)
            else:
                delta = F(10*p+14*q-t,15-t)
                lower = F(4*(t+q),5) + (F(t,5)-2)*delta
            assert lower > comb(g,3), (t,l,g,lower,comb(g,3))
        else:
            raise AssertionError("No threshold reached")
print("Core parameters ruled out:",pairs)


# Plane supply, allowing lengths four and five together.
profiles = 0
for b in range(6,14):
    for c5 in range(1, b*((b-1)//4)//5+1):
        for c4 in range((comb(b,2)-10*c5)//6+1):
            for c3 in range((comb(b,2)-10*c5-6*c4)//3+1):
                if any(sum(v) - comb(len(v),2)>b for v in
                       ([5]*c5,[5]*c5+[4]*c4,[5]*c5+[4]*c4+[3]*c3)):
                    continue
                if b==9 and c5==2 and c4+c3:
                    continue
                profiles += 1
                c2 = comb(b,2)-10*c5-6*c4-3*c3
                lines = {2:c2,3:c3,4:c4,5:c5}
                supply = sum(c*(comb(j,2)*(b-j-1)+comb(b-j,2))
                             for j,c in lines.items())
                need = F(140*(b-5)*c5,max(6,b-3))+F(60*(b-4)*c4,max(8,b-1))
                assert supply>=need, (b,lines,supply,need)
print("Small planes:",profiles,"profiles")
for b in range(14,17):
    assert 10*(b-6)+comb(b-5,2)>=F(140*(b-5),b-3)
    assert 6*(b-5)+comb(b-4,2)>=60
assert 10*(16-6)+comb(16-5,2)>=140
print("Arithmetic passed")
