"""Integer weight certificates for a pair of isolated triples and four masks."""
from itertools import combinations, permutations


def joins(generators):
    result = {0}
    for generator in generators:
        result |= {row | generator for row in result}
    return result


def masks_except(slot):
    labels = iter((1,2,4))
    return tuple(0 if j == slot else next(labels) for j in range(4))


def canonical(row):
    def relabel(mask, perm):
        return sum(1 << perm[i] for i in range(3) if mask & (1 << i))
    return min(tuple(relabel(mask,perm) for mask in row)
               for perm in permutations(range(3)))


def closed_selections():
    return [p for p in range(1, 1 << 16)
            if all(p & (1 << (i|j)) for i,j in
                   combinations((i for i in range(16) if p & (1 << i)),2))]


def local_fibres(base, generators, closed):
    # Each bit of p names a subcollection of the four exceptional generators.
    translates = [0]*16
    traces = [0]*16
    for k in range(16):
        bit = k & -k
        if bit:
            traces[k] = traces[k^bit] | generators[bit.bit_length()-1]
        translates[k] = sum(1 << x for x in {y | traces[k] for y in base})
    images = {0:0}
    def image(p):
        if p not in images:
            bit = p & -p
            images[p] = translates[bit.bit_length()-1] | image(p^bit)
        return images[p]
    return {image(p) for p in closed}


def main():
    first = masks_except(0)
    second = masks_except(1)
    templates = [second, tuple(x or 7 for x in second)]
    active = {canonical(tuple(x or t for x in masks_except(i)))
              for i in range(4) for t in range(1,7)}
    templates.extend(sorted(active))
    assert len(active) == 18
    weights = [
        (2,1,1,0,0,0), (1,1,0,1,0,1), (1,1,0,1,0,1), (0,1,1,1,1,0),
        (1,1,0,1,0,1), (1,1,0,1,0,1), (0,1,1,1,1,0), (1,0,1,1,0,1),
        (1,0,1,1,0,1), (0,1,1,1,1,0), (0,1,1,1,1,0), (1,0,1,1,0,1),
        (0,1,1,1,1,0), (0,0,1,2,1,0), (1,1,0,1,0,1), (1,0,1,1,0,1),
        (2,1,1,0,0,0), (3,0,5,0,4,0), (0,5,3,4,0,0), (5,3,0,0,4,0)]
    assert len(weights) == len(templates)
    closed = closed_selections()
    base = joins((7,56))
    points = [sum(1 << x for x in range(64) if x & (1 << i)) for i in range(6)]
    checked = 0
    for other,weight in zip(templates,weights):
        masks = [a | (b << 3) for a,b in zip(first,other)]
        for h in local_fibres(base,masks,closed):
            checked += 1
            assert sum(weight)>0 and min(weight)>=0
            assert sum(w*(2*(h&m).bit_count()-h.bit_count()) for w,m in zip(weight,points)) >= 0
    print("Two-isolated-triple templates:", len(templates))
    print("Nonempty union-closed subfamilies on the four slots:",len(closed))
    print("Distinct occupied fibres, summed across templates:",checked)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    main()
