"""Independent integer certificate for the explicit chain in Section 6."""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("assertions must be enabled")

k = 4096
size = 3**k
# (64 N_i)^3 <= 27^k/4^k and (64 N_j)^3 <= 4^k.
caps = [27**k // 4**k, 4**k]
radii = []
sizes = []
for cap in caps:
    v = 0
    for t in range(k+1):
        w = v + comb(k, t)
        if (64*w)**3 > cap:
            assert (64*v)**3 <= cap
            assert w <= 9*v
            radii.append(t-1)
            sizes.append(v)
            break
        v = w
assert len(radii) == 2 and min(radii) >= 512 and max(radii) < k//2
assert sizes[0]*sizes[1]*k <= size
assert 2**13*9**2 < 2**20 and Q(20,512) < Q(4,100)
# Compare the exact binomial bad tail to the exponential moment bound.
tail = sum(comb(k,b)*2**(k-b) for b in range(k//2,k+1))
assert Q(tail,size) <= Q(8,9)**(k//2)
err = Q(1,k)+Q(8,9)**(k//2)
L = Q(k-1,k)*Q(2,3)
assert L-Q(4,9)-5*err > Q(22,100)
bad = 6*err+1/(4*k*(Q(1,5)-Q(2,3)**6)**2)
assert bad < Q(7,1000) and L-Q(1,5)-bad > Q(22,100)
# Alternate argument just uses the expected number of free positions
# after the first two draws, even if many more draws are made.
assert L-Q(4,9)-2*err > Q(22,100)
print("chain k =", k, "radii =", radii)
print("all projections, infimum over orders < 0.04 (full target, positive residual)")
print("observed i block, every order >= 2, ratio > 0.22 (actual join)")
