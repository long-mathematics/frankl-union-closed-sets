"""Local sign tests and finite replacement inside the five-point base."""
from itertools import product


def require(test):
    if not test:
        raise ValueError("partner check failed")


counts = [0, 0]
for signs in product((-1, 1), repeat=9):
    a, s, c = (sum(signs[i:i+3]) for i in (0, 3, 6))
    # Larger f fails the original sign bound, smaller f cannot win.
    for f in range(-4, 5):
        old = 8*f + a + s + 4*c
        if old > -2:
            continue
        for j in range(4):  # By symmetry use the first j outputs.
            g = f + sum(signs[6:6+j])
            if (j+f) % 2 == 0 and g > 0:
                require(old == -2 and g == 2 and f == 2-j)
                require(signs == (-1,)*6 + (1,)*j + (-1,)*(3-j))
                counts[0] += 1
        if 4*f + a + signs[3] + 2*c > 0:
            require(old == -2 and signs[:6] == (1, 1, 1, 1, -1, -1))
            counts[1] += 1
require(min(counts) > 0)
print("Positive sign cases for X and Y", counts)


def rows(m):
    return [t for t in range(8) if m >> t & 1]


# y_1,y_2,y_3,z,w have weights 1,2,4,8,16 in each base.
before = {7: 1, 15: 1, 23: 1, 25: 2, 26: 4, 28: 16,
          27: 255, 29: 255, 30: 255, 31: 255}
after = {7: 3, 15: 3, 23: 3, 25: 80, 26: 130, 28: 68,
         27: 243, 29: 85, 30: 207, 31: 255}
pairs = 0
for a, b in product(after, repeat=2):
    for i, j in product(rows(after[a]), rows(after[b])):
        require(i | j in rows(after[a | b]))
        pairs += 1
outputs = [240, 170, 204]
for base, output in zip((25, 26, 28), outputs):
    for t in rows(after[base]) + rows(output):
        for u in range(8):
            require(t | u in rows(output))
masks = list(after.values()) + outputs
require(sum(m.bit_count() for m in list(before.values())+[170, 204, 240]) == 50)
require(sum(m.bit_count() for m in masks) == 48)
fresh = [sum(1 if t & bit else -1 for m in masks for t in rows(m))
         for bit in (1, 2, 4)]
require(fresh == [-2, 0, 0])
change = {a: after[a].bit_count()-before[a].bit_count() for a in before}
delta = [sum(v if a & bit else -v for a, v in change.items())
         for bit in (0, 1, 2, 4, 8, 16)]
require(delta == [2, -2, 2, -2, -6, -6])
print("Ordered row pairs inside U", pairs)
print("Fresh signs", fresh, "exterior changes", delta)
