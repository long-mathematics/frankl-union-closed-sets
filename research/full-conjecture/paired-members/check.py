"""Generate the 3+4 proof input and check the 4+4 construction directly."""
import argparse
from functools import cache
from itertools import combinations
from pathlib import Path


def violation_formula(left_size, right_size):
    left = (1 << left_size) - 1
    top = (1 << (left_size + right_size)) - 1
    right = top ^ left
    # The full grid and the three other whole-block patterns are handled analytically.
    cells = [s for s in range(1, top) if s & left and s & right]
    var = {s: i + 1 for i, s in enumerate(cells)}
    clauses = []
    for s in cells:
        for block in (left, right):
            join = block | s
            if join not in (top, s):
                clauses.append((-var[s], var[join]))
    for s, t in combinations(cells, 2):
        join = s | t
        if join not in (s, t, top):
            clauses.append((-var[s], -var[t], var[join]))

    # Rewrite total imbalance <= -1 as a nonnegative weighted upper bound.
    terms = []
    budget = -1
    for s in cells:
        weight = 2 * s.bit_count() - left_size - right_size
        if weight > 0:
            terms.append((var[s], weight))
        elif weight < 0:
            terms.append((-var[s], -weight))
            budget -= weight
    # A forced node asserts that the remaining budget suffices for all remaining terms.
    suffix = [0] * (len(terms) + 1)
    for i in reversed(range(len(terms))):
        suffix[i] = suffix[i + 1] + terms[i][1]
    variables = len(cells)

    @cache
    def node(i, remaining):
        nonlocal variables
        if remaining < 0:
            return False
        if remaining >= suffix[i]:
            return True
        variables += 1
        parent = variables
        lit, value = terms[i]
        for penalty, condition in ((value, lit), (0, -lit)):
            child = node(i + 1, remaining - penalty)
            if child is True:
                continue
            clause = (-parent, -condition)
            clauses.append(clause if child is False else clause + (child,))
        return parent

    root = node(0, budget)
    assert type(root) is int
    clauses.append((root,))
    return f"p cnf {variables} {len(clauses)}\n" + "".join(
        " ".join(map(str, clause)) + " 0\n" for clause in clauses)


def closure(generators):
    rows = {0}
    for g in generators:
        rows.update({a | g for a in rows})
    return rows


def check_obstruction():
    left, right, top = 15, 240, 255
    base = {0, left, right, top}
    small = closure((left, right, 33, 40, 136, 137, 161))
    assert len(small) == 18 and sum(s.bit_count() for s in small) == 70
    allowed = base | {s for s in range(256) if s & left and s & right}
    rows = set(base)
    all_tags = (1 << 32) - 1
    for copy in range(32):
        shift = copy % 4
        swap = (copy // 4) % 2
        tag = (all_tags ^ (1 << copy)) << 8
        perm = [4 * (v // 4 ^ swap) + (v + shift) % 4 for v in range(8)]
        for s in small:
            rows.add(tag | sum(1 << perm[v] for v in range(8) if s & (1 << v)))
    rows.update((all_tags << 8) | s for s in allowed)
    assert left in rows and right in rows and all((s & top) in allowed for s in rows)
    assert all((s | t) in rows for s in rows for t in rows)
    degrees = [sum(bool(s & (1 << v)) for s in rows) for v in range(40)]
    assert len(rows) == 808 and degrees[:8] == [403] * 8
    print(f"Four plus four: {len(rows)} distinct members; marked degrees {degrees[:8]}; tag degrees {sorted(set(degrees[8:]))}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cnf", type=Path)
    args = parser.parse_args()
    check_obstruction()
    if args.cnf:
        args.cnf.write_text(violation_formula(3, 4))
