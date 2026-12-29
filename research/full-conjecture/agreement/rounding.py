"""Local checks, independent of the existence of any Frankl counterexample."""
from itertools import combinations, product


def require(test):
    if not test:
        raise ValueError("failed local check")


def subsets(rows):
    for size in range(len(rows)+1):
        for c in combinations(rows, size):
            yield set(c)


def sign(rows, x):
    return sum(1 if a & x else -1 for a in rows)


def identity():
    # Odd sizes and arbitrary signs are allowed in the identity.
    families = choices = 0
    for h in subsets(range(2, 16)):  # p is bit 1, no empty or singleton p
        if not h or not all(a | b in h for a, b in combinations(h, 2)):
            continue
        families += 1
        lo = {a for a in h if not a & 1}
        hi = {a-1 for a in h if a & 1}
        e, d = lo & hi, lo ^ hi
        for c in subsets(d):
            choices += 1
            for x in (2, 4, 8):
                pattern = {a for a in d if a & x}
                require(2*sign(e | c, x) == sign(h, x)+len(d)-2*len(pattern ^ c))
    print("Labelled families and selections", families, choices)


pairs = list(combinations(range(4), 2))


def tables():
    # r[i] contains indices at or above i. The value 4 means a paired output.
    for orient in product((-1, 0, 1), repeat=6):
        r = [{i} for i in range(4)]
        for (i, j), direction in zip(pairs, orient):
            if direction == 1:
                r[i].add(j)
            if direction == -1:
                r[j].add(i)
        if any(not r[j] <= r[i] for i in range(4) for j in r[i]):
            continue
        for b in range(3):
            # First b rows are upper-only. Two zero-lifts never give upper-only.
            # A one-lift in either input forces a one-lift in the output.
            options = []
            for i, j in pairs:
                if j in r[i]:
                    options.append([j])
                elif i in r[j]:
                    options.append([i])
                else:
                    options.append([4]+[t for t in r[i] & r[j] if (t < b) == (i < b)])
            for outs in product(*options):
                yield b, r, outs


def orders():
    counts = {}
    total = 0
    for b, r, outs in tables():
        total += 1
        for parity in (0, 1):
            choices = []
            for c in subsets(range(4)):
                if len(c) % 2 != parity:
                    continue
                # For forced closure under unions with E, any upper-only
                # input must have all upper-only successors selected.
                if any((r[i] & set(range(b))) - c for i in c if i < b):
                    continue
                if any(i in c and j in c and t != 4 and t not in c
                       for (i, j), t in zip(pairs, outs)):
                    continue
                choices.append(c)
            # Every forced choice needs a column realizing it, hence monotone
            # and respecting every prescribed union within D.
            if any(any(r[i]-c for i in c) or
                   any(t != 4 and ((t in c) != (i in c or j in c))
                       for (i, j), t in zip(pairs, outs)) for c in choices):
                continue
            require(all(r[i] == {i} for i in range(b, 4)))
            require(all(all(j < b for j in r[i]) for i in range(b)))
            require(len(choices) >= (6 if b == 2 else 8))
            key = b, parity, len(choices)
            counts[key] = counts.get(key, 0)+1
    print("Relaxed tables", total)
    print("Survivors by upper-only count, parity and forced choices", sorted(counts.items()))


identity()
orders()
