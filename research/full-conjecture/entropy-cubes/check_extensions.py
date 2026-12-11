"""Compare the generator and trace definitions at every row through four points."""
from itertools import combinations

if not __debug__:
    raise RuntimeError("Enable assertions")

families = starts = projections = 0
for n in range(1, 5):
    top = (1 << n) - 1
    for mask in range(1 << top):
        F = {top} | {x for x in range(top) if mask >> x & 1}
        if any(x | y not in F for x, y in combinations(F, 2)):
            continue
        families += 1
        generators = F - {0} - {x | y for x, y in combinations(F, 2)
                                if x | y not in (x, y)}
        for A in F:
            starts += 1
            upper = {B for B in F if A & B == A}
            independent = set()
            for I in range(top + 1):
                if I & A:
                    continue
                private = all(any(G & I == bit for G in generators)
                              for bit in [1 << j for j in range(n)] if bit & I)
                full = len({B & I for B in upper}) == 1 << I.bit_count()
                assert private == full
                if private:
                    independent.add(I)
            for V in range(top + 1):
                projections += 1
                seen = {B & V for B in F}
                additions = sum(1 << i for i in range(n)
                                if (V & ~A) >> i & 1 and ((A & V) | (1 << i)) in seen)
                assert additions in independent

print("Closed families with full union", families)
print("Starting rows", starts)
print("Projections at starting rows", projections)
