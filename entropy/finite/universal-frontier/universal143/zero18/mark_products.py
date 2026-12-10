"""Ordered marked-pair union ranks from the first and second moments of marked counts."""

from collections import Counter, defaultdict


def coefficients(n, b, c):
    """Map union size to integer weights on (s_b*s_c, s_b, s_c).

    For an average over star orders the three entries multiply the average product
    and the two average counts. A possible symbolic contribution at an impossible
    union size evaluates to zero on an actual order.
    """
    if not (0 <= b <= n and 0 <= c <= n):
        raise ValueError("Layer sizes must be between zero and the ground size")
    weights = defaultdict(lambda: [0, 0, 0])
    weights[n][0] = 1
    if b == c:
        weights[n][1] -= 1
        weights[b][1] += 1
    if b < n - 1 and c == n - 1:
        nested = n - b - 1
        weights[n][1] -= nested
        weights[n - 1][1] += nested
    if c < n - 1 and b == n - 1:
        nested = n - c - 1
        weights[n][2] -= nested
        weights[n - 1][2] += nested
    return {u: tuple(row) for u, row in sorted(weights.items()) if any(row)}


def layer_histogram(n, b, c, sb, sc, product):
    """Return the union-size histogram given the layer counts and their product moment."""
    return {
        u: p * product + l * sb + r * sc
        for u, (p, l, r) in coefficients(n, b, c).items()
    }


def check_histograms(n, shapes, marked_masks):
    """Compare every layer histogram to independent enumeration of physical ordered pairs."""
    for shape in shapes:
        # Each center supplies one omission, each leaf supplies a coatom.
        sizes = Counter({n: 1})
        for size in shape:
            sizes[n - size] += 1
            sizes[n - 1] += size - 1
        marks = marked_masks(shape)
        physical = Counter(
            (s.bit_count(), t.bit_count(), (s | t).bit_count())
            for s in marks
            for t in marks
        )
        predicted = {}
        for b, sb in sizes.items():
            for c, sc in sizes.items():
                for u, mass in layer_histogram(n, b, c, sb, sc, sb * sc).items():
                    if mass:
                        assert max(b, c) <= u <= min(n, b + c) and mass > 0
                        predicted[b, c, u] = mass
        assert predicted == physical, shape
