"""Verify both alternatives on all seventeen positive triple systems."""
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / 'triple-systems' / 'anc' / 'certificates'


def orders(n, triples, entries):
    w = [0]*n
    spend = [[0]*n for _ in w]
    for v, i, j, mass in entries:
        assert all(type(x) is int for x in (v, i, j, mass))
        assert mass > 0 and len({v, i, j}) == 3
        assert (1 << v | 1 << i | 1 << j) in triples
        w[v] += mass
        spend[v][i] += mass
        spend[v][j] += 2*mass
    assert sum(w) > 0
    assert all(a <= b for row in spend for a, b in zip(row,w))
    return sum(w)


def prices(n, triples, z):
    # Diagonal entries store intermediate bounds s_v, not pair prices.
    assert len(z) == n and all(len(row) == n for row in z)
    assert all(type(a) is int and a >= 0 for row in z for a in row)
    gap = []
    for v in range(n):
        d = sum(z[u][v] for u in range(n) if u != v)
        gap.append(z[v][v] - d)
        for t in triples:
            if t >> v & 1:
                a, b = sorted(z[v][i] for i in range(n) if i != v and t >> i & 1)
                assert 2*a+b >= z[v][v]
    assert min(gap) > 0
    return min(gap)


if __name__ == '__main__':
    data = json.loads((HERE/'witnesses.json').read_text())
    assert set(data) == {p.stem for p in DATA.glob('*.json')} and len(data) == 17
    failed = []
    for name, witness in data.items():
        instance = json.loads((DATA/(name+'.json')).read_text())
        n, triples = len(instance['weights']), instance['triples']
        assert all(0 < t < 1 << n and t.bit_count() == 3 for t in triples)
        if 'orders' in witness:
            print(name, 'total weight', orders(n, triples, witness['orders']))
        else:
            print(name, 'strict price gap', prices(n, triples, witness['prices']))
            failed.append(name)
    assert failed == ['M3', 'M4']
    print(len(data)-len(failed), 'allocations,', len(failed), 'strict alternatives')
