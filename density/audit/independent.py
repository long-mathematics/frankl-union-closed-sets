"""Independent finite checks for the cube-density proof. Requires Python 3.10+."""

from fractions import Fraction
from random import Random


def walsh_transform(values):
    """Return integer Walsh coefficients, scaled by the number of vertices."""
    coefficients = values.copy()
    step = 1
    while step < len(coefficients):
        for start in range(0, len(coefficients), 2 * step):
            for i in range(start, start + step):
                left, right = coefficients[i], coefficients[i + step]
                coefficients[i] = left + right
                coefficients[i + step] = left - right
        step *= 2
    return coefficients


def check_boolean_inequality():
    total = equalities = 0
    for dimension in range(1, 5):
        size = 1 << dimension
        for mask in range(1 << size):
            # The theorem assumes 0 < |mean| <= 7/24.
            if not 0 < 24 * abs(2 * mask.bit_count() - size) <= 7 * size:
                continue
            values = [1 if (mask >> i) & 1 else -1 for i in range(size)]
            coefficients = walsh_transform(values)
            # Scale both influence and the singleton sum by size squared.
            influence = sum(s.bit_count() * value**2 for s, value in enumerate(coefficients))
            singleton_sum = size * sum(abs(coefficients[1 << i]) for i in range(dimension))
            if influence + singleton_sum <= 2 * size**2:
                if influence != 2 * size**2 or singleton_sum != 0:
                    raise ArithmeticError(f"Boolean inequality failed at {(dimension, mask)}")
                equalities += 1
            total += 1
    print(f"Boolean theorem, n=1..4, signed truth tables in range: {total}. Equality cases: {equalities}.")


def distance_to_grid(value, step):
    return min(value % step, (-value) % step)


def check_quarter_grid():
    rng = Random(1748)
    total = 0
    for dimension in (4, 5, 6):
        size = 1 << dimension
        pairs = [s for s in range(size) if s.bit_count() == 2]
        even_tail = [s for s in range(size) if s.bit_count() >= 4 and s.bit_count() % 2 == 0]
        for trial in range(1200):
            # Reversing every bit sends vertex i to size - 1 - i.
            half = [rng.choice((-1, 0, 1)) for _ in range(size // 2)]
            coefficients = walsh_transform(half + half[::-1])
            squared_errors = sum(distance_to_grid(coefficients[s], size // 4)**2 for s in pairs)
            tail = sum(((s.bit_count() - 2) // 2) * coefficients[s]**2 for s in even_tail)
            tau = distance_to_grid(coefficients[0], size // 4)
            # The manuscript's W + R >= tau(1 - tau), scaled by size squared.
            if squared_errors + tail < tau * (size - tau):
                raise ArithmeticError(f"Rounding inequality failed at {(dimension, trial)}")
            total += 1
    print(f"Quarter-grid rounding: {total:,} deterministic random even integral functions.")


def segment_boundary(dimension, length):
    # Vertex i of an initial binary segment has popcount(i) smaller neighbors.
    internal_edges = sum(i.bit_count() for i in range(length))
    return dimension * length - 2 * internal_edges


def check_sharpness():
    total = 0
    for dimension in range(3, 20, 2):
        size = 1 << dimension
        left = 7 * size // 24
        right = left + size // 8
        # size * g(length/size) = 2 * length + 2 * boundary.
        boundaries = segment_boundary(dimension, left) + segment_boundary(dimension, right)
        if 2 * (left + right + boundaries) != 4 * size - 4:
            raise ArithmeticError(f"Boundary sum failed in dimension {dimension}")
        if Fraction(left + right, 2 * size) != Fraction(17, 48) - Fraction(1, 3 * size):
            raise ArithmeticError(f"Density formula failed in dimension {dimension}")
        total += 1
    print(f"Sharpness: {total} odd truncations through k=19 checked by binary-segment edges.")


if __name__ == "__main__":
    check_boolean_inequality()
    check_quarter_grid()
    check_sharpness()
