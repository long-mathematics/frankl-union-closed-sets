"""Check local costs and the endpoint arithmetic in triple-support.md."""
from itertools import product

if not __debug__:
    raise RuntimeError("Enable Python assertions")

def cost(j, p, a, sign):
    w = 1 + j + p + a
    score = 3 - j + p - 3*a
    return 7*score + sign*3*w

def check(j, p, a):
    assert p >= j*(j-1)//2
    assert cost(j,p,a,1) >= 2*a
    assert cost(j,p,a,-1) >= -24*a

for j, a in product(range(4), range(2)):
    check(j, j*(j-1)//2, a)
count = 0
for mask in range(128, 256):
    traces = [x for x in range(8) if mask >> x & 1]
    if any((x|y) not in traces for x,y in product(traces, repeat=2)):
        continue
    count += 1
    check(sum(x.bit_count()==1 for x in traces),
          sum(x.bit_count()==2 for x in traces), int(0 in traces))

assert cost(0,0,1,-1) == -6
assert cost(3,3,1,1) == 24
for eta in (1, 2):
    h = 2 + 3*eta
    assert h <= 13*(h-1) - 7 - 12*eta
assert 21*30 + 83 > 26*23
print("Passed",count,"trace families and boundary inequalities")
