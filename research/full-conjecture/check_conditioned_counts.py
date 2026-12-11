"""Replay the conditioned union-count inequalities with exact integer arithmetic."""
from functools import cache
from math import comb


def passes(source_count, image_bound, overlap_sum):
    """Test w log2(w/c) <= 2 H, where H is an integer count."""
    if source_count <= image_bound:
        return True
    if not image_bound:
        return False
    return source_count**source_count <= (image_bound**source_count << (2 * overlap_sum))


def direct_test(rows, n):
    full = (1 << n) - 1
    assert all(a | b in rows for a in rows for b in rows)
    for marked in range(1 << n):
        traces = {a & marked for a in rows}
        for trace in traces:
            source = [a for a in rows if a & marked == trace]
            for anchor in rows:
                joined_trace = trace | (anchor & marked)
                target = [a for a in rows if a & marked == joined_trace and a & anchor == anchor]
                overlap = sum((a & anchor & (full ^ marked)).bit_count() for a in source)
                assert passes(len(source), len(target), overlap)


def level_tests(n, levels, maximum_width):
    @cache
    def count(required, forbidden):
        free = n - required - forbidden
        return sum(comb(free, r - required) for r in levels
                   if 0 <= r - required <= free)

    compare = cache(passes)
    def cases(width):
        for ones in range(width + 1):
            source = count(ones, width - ones)
            if not source:
                continue
            for size in levels:
                lo = max(0, size - (n - width))
                for marked_anchor in range(lo, min(size, width) + 1):
                    for common in range(max(0, marked_anchor + ones - width),
                                        min(marked_anchor, ones) + 1):
                        target = count(size + ones - common,
                                       width - ones - marked_anchor + common)
                        overlap = (size - marked_anchor) * count(ones + 1, width - ones)
                        yield (ones, size, marked_anchor, common, source, target, overlap)

    for width in range(maximum_width + 1):
        checked = 0
        for case in cases(width):
            if not compare(*case[-3:]):
                yield width, case
                break
            checked += 1
        else:
            yield width, checked


def main():
    # Enumerate all subfamilies of the three-cube, including ones without the empty set.
    checked = 0
    for mask in range(1, 1 << 8):
        rows = {s for s in range(8) if mask & (1 << s)}
        if all(a | b in rows for a in rows for b in rows):
            direct_test(rows, 3)
            checked += 1
    print(f"All marked sets, source traces and anchors passed on {checked} union-closed families on three labelled points.")
    n = 18
    levels = (0, 8, 13, 15, 16, 17, 18)
    rows = sum(comb(n, r) for r in levels)
    degree = sum(comb(n - 1, r - 1) for r in levels if r)
    assert (rows, degree) == (53315, 26470)
    assert 2 * degree < rows and 48 * rows < 17 * 2**n
    assert n - 1 in levels and 9 not in levels
    print(f"Rank example: {rows} rows, degree {degree}, ground size {n}.")
    result = list(level_tests(n, levels, 4))
    for width, value in result:
        if width < 4:
            assert isinstance(value, int) and value > 0
            print(f"All {value} symmetry classes passed at width {width}.")
        else:
            assert isinstance(value, tuple)
            print(f"Width 4 failure (ones, anchor size, marked anchor size, common, w, c, overlap): {value}")


if __name__ == "__main__":
    main()
