"""Check integer link allocations, then replay only the path part of the classification."""
import json
import runpy
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

HERE = Path(__file__).resolve().parent
paper = runpy.run_path(str(HERE.parents[1] / 'triple-systems' / 'anc' / 'verify.py'))
masses = json.loads((HERE / 'masses.json').read_text())


def check(name, text):
    T = paper['parse'](text)
    n = paper['union'](T).bit_length()
    V = range(n)
    rows = masses[name]
    assert len(rows) == len(T)
    a = {}
    for t, row in zip(T, rows):
        assert len(row) == 3 and all(type(x) is int and x >= 0 for x in row)
        for i, x in zip((i for i in V if t >> i & 1), row):
            a[i, t] = x
    w = [sum(a[i, t] for t in T if t >> i & 1) for i in V]
    assert min(w) > 0
    tested = 0
    for i in V:
        link = {t ^ (1 << i): a[i, t] for t in T if t >> i & 1}
        load = [sum(x for p, x in link.items() if p >> j & 1) for j in V]
        assert all(x <= y for x, y in zip(load, w))
        for p, x in link.items():
            j, k = (j for j in V if p >> j & 1)
            assert load[j] + load[k] + x <= w[j] + w[k]
        # Also check the full subset definition directly.
        for S in range(1 << n):
            if S >> i & 1 or any(p != S and p & S == p for p in link):
                continue
            lhs = sum(((1 << (S & p).bit_count()) - 1)*x for p, x in link.items())
            assert lhs <= sum(w[j] for j in V if S >> j & 1)
            tested += 1
    print(name, w, 'allowed subsets', tested)
    return 3*len(T)


assert masses.keys() == paper['POS'].keys()
print('total incidences', sum(check(name, text) for name, text in paper['POS'].items()))
for name, pair in paper['NEG'].items():
    paper['negative'](name, pair)
    T = paper['parse'](pair[0])
    assert 2*len(T) <= paper['union'](T).bit_count()
paper['structure']()
print('PASS')
