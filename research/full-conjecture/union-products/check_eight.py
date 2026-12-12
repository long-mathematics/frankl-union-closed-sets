"""Integer checks for eight-blocks.md. No solver or external libraries."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run with assertions")


def graphs(n):
    # Bit s records the set with mask s. Process every labelled graph.
    # At a node H holds all unions of the edges chosen so far plus the top.
    top = (1 << n) - 1
    bits = [1 << i for i in range(n)]
    edges = [i + j for i, j in combinations(bits, 2)]
    clear = {i: sum(1 << s for s in range(top+1) if not s & i)
             for i in bits}
    layers = [sum(1 << s for s in range(top+1) if s.bit_count() == k)
              for k in range(n+1)]
    negatives = 0
    count = 0

    def add(H, edge):
        # Form {s | edge : s in H}, by moving one bit at a time.
        image = H
        for i in (edge & -edge, edge & (edge-1)):
            image = ((image & clear[i]) << i) | (image & ~clear[i])
        return H | image

    def visit(H, start, q, vertices):
        nonlocal negatives, count
        count += 1
        # Score times two, for b=n+1 and one partial block.
        total = -(n-5)*q
        for k in range(3, n+1):
            total += (2*k+1-n)*(H & layers[k]).bit_count()
        if total < 0:
            negatives += 1
            assert n == 7 and q == 6 and vertices.bit_count() == 4
            assert total == -2
            chosen = [a for a in edges if a & vertices == a]
            assert all((H >> a) & 1 for a in chosen)
            for R in range(1, top+1):
                if R.bit_count() < 3:
                    continue
                forced = {R | a for a in chosen}
                if any(x.bit_count() >= 4 and not (H >> x) & 1 for x in forced):
                    continue  # A new large set pays for the remaining unit.
                assert all(a & R for a in chosen)
        for j in range(start, len(edges)):
            visit(add(H, edges[j]), j+1, q+1, vertices | edges[j])

    visit(1 | (1 << top), 0, 0, 0)
    assert count == 1 << comb(n, 2)
    assert negatives == (35 if n == 7 else 0)
    print("one partial block, b", n+1, "graphs", count, "negative", negatives)


def other_classes():
    five = list(combinations(range(5), 3))
    missing = 0
    for t in range(1 << len(five)):
        present = [set(x) for j, x in enumerate(five) if t >> j & 1]
        if all(len(x | y) < 5 for x, y in combinations(present, 2)):
            assert len(present) <= 4
            missing += 1
    for q in range(57):
        for u in range(57):
            if 10*q <= 224 + 6*u:
                assert 28-q+u > 0
    assert 7 + 7*5 > comb(7, 3)
    print("no partial block, triple systems allowing absent five-set", missing)

    for b in (7, 8):
        count = neg = 0
        for union in range(1 << (b-2)):
            for singles in range(1 << (b-2)):
                if singles & ~union or not union:
                    continue
                # Minimum closure given all singleton traces and the union.
                forced = {union} | {s for s in range(1, singles+1)
                                    if s & singles == s}
                if {s for s in forced if s.bit_count() == 1 and not s & singles}:
                    continue
                count += 1
                if sum(2*(s.bit_count()+2)-b for s in forced) < 0:
                    assert union.bit_count() <= 3
                    if union.bit_count() == 3:
                        assert all(s & union for s in forced)
                    neg += 1
        print("two partial blocks, b", b, "patterns", count, "negative", neg)


def partitions(mask):
    if not mask:
        yield ()
        return
    bit = mask & -mask
    for p in partitions(mask ^ bit):
        yield p + (bit,)
        for j, block in enumerate(p):
            yield p[:j] + (block | bit,) + p[j+1:]


def closed(F):
    return all(x | y in F for x in F for y in F)


def compressions():
    # Blocks are point masks. Each also has an implicit marker.
    cases = changes = 0
    for n in range(1, 5):
        top = (1 << n)-1
        for code in range(1 << (top-1)):
            F = {0, top} | {x for x in range(1, top) if code >> (x-1) & 1}
            if not closed(F):
                continue
            for blocks in partitions(top):
                cases += 1

                def support(X):
                    return sum(1 << j for j, B in enumerate(blocks) if X & B)

                initial = Counter(map(support, F))
                H = F
                while True:
                    old = H
                    for i in range(n):
                        bit = 1 << i
                        B = next(B for B in blocks if B & bit)
                        K = {x | bit if x & B and x | bit not in H else x
                             for x in H}
                        if H != K:
                            changes += 1
                            assert closed(K) and Counter(map(support, K)) == initial
                        H = K
                    if H == old:
                        break
                classes = defaultdict(set)
                for x in H:
                    P = tuple(x & B if x & B != B else 0 for B in blocks)
                    T = sum(1 << j for j, B in enumerate(blocks) if x & B == B)
                    classes[P].add(T)
                    for B in blocks:
                        assert not x & B or x | B in H
                G = classes[(0,)*len(blocks)]
                assert G == set(initial)
                for P, A in classes.items():
                    mask = sum(1 << j for j, v in enumerate(P) if v)
                    assert closed(A)
                    assert all(t | r in A for t in A for r in G if not r & mask)
    print("compression cases", cases, "changing steps", changes)



def join(x, y):
    # 0 empty, 1 full, v>=2 missing just the point with label v.
    return tuple(a if b == 0 or a == b else b if a == 0 else 1
                 for a, b in zip(x, y))


def examples(b, n, h, copies):
    # The distinguished support is the first three blocks. The three
    # columns there are deficient. Other columns may be abundant.
    F = {(0,)*b}
    S = {x + (0,)*(b-3) for x in product(*([1, 2] if i < h else [1]
                                            for i in range(3)))}
    groups = [S]
    for i in range(3):
        groups.append({tuple(a if k == i else 0 for k in range(3))
                       + (v, 1) + (0,)*(b-5)
                       for a in [1]+list(range(3, n+3)) for v in [1, 2+i]})
    for i in range(b):
        groups.append({(1,)*i+(0,)+(1,)*(b-1-i)})
    for G in groups:
        assert all(join(x, y) in G for x in G for y in G)
        F.update({join(x, y) for x in F for y in G})
    # Duplicate each partial label in block 3. Distinct copies unite to
    # full, already available by filling. All other unions lift directly.
    assert all(x[:i]+(1,)+x[i+1:] in F for x in F
               for i in range(b) if x[i] > 1)

    def expand(x):
        if x[3] < 2:
            return (x[3],)
        start = 2 + (x[3]-2)*copies
        return range(start, start+copies)

    F = {x[:3]+(v,)+x[4:] for x in F for v in expand(x)}
    assert all(any(x[:3]) and sum(a > 0 for a in x) >= 3
               for x in F if any(x))
    assert S == {x for x in F if all(x[:3]) and not any(x[3:])}
    Z = sum(all(x[:3]) for x in F)
    choices = []
    pair_counts = []
    for i in range(3):
        assert 2*sum(x[i] != 0 for x in F) < len(F)
        j, k = sorted({0, 1, 2} - {i})
        A = [x for x in F if x[i] and not (x[j] or x[k])]
        e = len({x[3:] for x in A})
        pairs = {(x[j], x[k]) for x in S}
        reps = {x[i]: x[:3]+tuple(int(a > 0) for a in x[3:])
                for x in A if x[i] > 1}
        assert (1+len(reps))*e >= len(A) > Z >= len(pairs)*e
        assert len(reps) >= len(pairs) and set(reps.values()) <= F
        choices.append(reps.values())
        pair_counts.append(len(pairs))
    outputs = {join(join(x, y), z) for x, y, z in product(*choices)}
    assert outputs <= F and all(min(x[:3]) > 1 and max(x[3:]) == 1
                                and sum(x[3:]) >= 2 for x in outputs)
    assert len(outputs) == prod(map(len, choices))
    assert len(outputs) >= prod(pair_counts) >= len(S)**2
    print("transversal test, b", b, "rows", len(F), "on triple", len(S),
          "distinct outputs", len(outputs))


if __name__ == "__main__":
    graphs(6)
    graphs(7)
    other_classes()
    compressions()
    for parameters in [(7, 7, 0, 360), (8, 7, 0, 360), (8, 9, 1, 600),
                       (8, 14, 2, 1200)]:
        examples(*parameters)
