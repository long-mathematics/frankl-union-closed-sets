"""Check the edge prices on all families on four points, and (3)."""
if not __debug__:
    raise RuntimeError("Enable assertions")


def test(n):
    size = 1 << n
    # Scale by 12, since j < 8 in each term for n=4.
    price = [0]
    for j in range(size//2):
        price.append(price[-1] + 12//(1+j.bit_count()))
    assert price[:6] == [0, 12, 18, 24, 28, 34]
    count = 0
    for mask in range(1 << size):
        rows = {x for x in range(size) if mask >> x & 1}
        cost = [price[sum(x < (x ^ (1 << i)) in rows for x in rows)] for i in range(n)]
        for retained in range(size):
            loss = len(rows)-len({x & retained for x in rows})
            total = sum(cost[i] for i in range(n) if not retained >> i & 1)
            assert total <= 12*loss
            if retained == 0 and mask == (1 << size) - 1:
                assert total == 12*loss
            count += 1
    return count


if __name__ == "__main__":
    print("family and projection pairs", test(4))
    caps = []
    for m in range(591, 600):
        loss = m - 592
        minimum = 3 if m%2 else 4
        more = 0 if loss < minimum else (loss//2 if m%2 else 3*loss//7)
        if m%2 and loss < 8:
            more = min(more, 2)
        if m%2 == 0 and loss < 7:
            more = min(more, 1)
        caps.append(15+more)
    assert caps == [15, 15, 15, 15, 16, 16, 17, 16, 17]
    print("column bounds with empty row and projection minimality", *caps)
