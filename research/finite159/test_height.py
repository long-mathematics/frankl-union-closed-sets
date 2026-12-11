"""Compare the row test to literal closure calculations on small examples."""
from height_filter import obstruction, literal
from random import Random


def normalize(rows):
    masks = list(rows)
    columns = {sum(1 << j for j,r in enumerate(masks) if (r >> i) & 1)
               for i in range(max(masks).bit_length())}
    columns.discard(0)
    return {sum(1 << i for i,c in enumerate(columns) if (c >> j) & 1)
            for j in range(len(masks))}


def check():
    example = {256} | {256+x for x in range(256) if x & 28 and (not x&32 or x&64)}
    print('Constructed example',obstruction(example),literal(example))
    assert obstruction(example) and literal(example)
    rng = Random(159)
    counts = [0,0]
    for j in range(240):
        n = rng.randrange(6,10)
        rows = {0}
        if j%2:
            for i in range(n):
                rows.add((1 << (i+1))-1)
        for _ in range(rng.randrange(5,15)):
            y = rng.randrange(1,1<<n)
            rows |= {x|y for x in rows}
        rows = normalize(rows)
        a = obstruction(rows)
        b = literal(rows)
        assert bool(a) == bool(b), (rows,a,b)
        counts[int(a is not None)] += 1
    print('Matched 240 families. Without and with witnesses',*counts)


if __name__ == '__main__':
    check()
