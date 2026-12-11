"""Replay the extension with Python integers and three finite C++ enumerations."""
import gzip
import json
import subprocess
import sys
import tempfile
from collections import Counter
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from exact import DEN, replay
from base import hull
from more import BALANCED

LAST = 157

def local_checks(build):
    trace = build('trace_profiles')
    for a, expected in enumerate((12, 71, 681, 11981), 3):
        data = subprocess.check_output([trace, str(a)], text=True)
        profiles = {tuple(map(int, line.split())) for line in data.splitlines()}
        assert len(profiles) == expected
        for v in hull(a):
            assert len(v) == a
            for p in profiles:
                assert len(p) == a and sum(x*y for x, y in zip(p, v)) <= 0
    print("Trace inequalities checked", flush=True)
    data = subprocess.check_output([build('quad_profiles')], text=True)
    facets = json.loads((HERE / 'facets.json').read_text())
    assert set(facets) == {'5', '6', '7'} and len(data.splitlines()) == 885
    for line in data.splitlines():
        u, k, pairs, fives, sixes = map(int, line.split())
        bounds = {5: [], 6: [(fives, 6)], 7: [(fives, 13), (sixes, 7)]}[u]
        assert all(lo <= hi for lo, hi in bounds)
        for tail in product(*bounds):
            p = (k, 2*pairs, *tail)
            for row in facets[str(u)]:
                assert len(row) == len(p)+1 and all(type(x) is int for x in row)
                assert sum(x*y for x, y in zip(p, row)) <= row[-1]
    print("Four-set inequalities checked on 885 profiles", flush=True)
    # Use the member missing the last bit to name each unordered split.
    sides = [x for x in range(128) if x.bit_count() == 4]
    assert len(BALANCED) == 6 and BALANCED[0] == [(0, 0, 0)]
    for p in range(1, 6):
        observed = set()
        for rest in combinations(sides[1:], p-1):
            rows = {0}
            for a in (sides[0], *rest):
                rows |= {x | b for x in rows for b in (a, 255 ^ a, 255)}
            counts = Counter(x.bit_count() for x in rows)
            observed.add((counts[5], counts[6], counts[7]))
        minima = sorted(x for x in observed if not any(
            x != y and all(a >= b for a, b in zip(x, y)) for y in observed))
        assert minima == BALANCED[p]
    print("Balanced partitions checked for 0 through 5 splits", flush=True)
    pure, impure = [], []
    for mask in range(128, 256):
        rows = {i for i in range(8) if mask >> i & 1}
        if all((a | b) in rows for a in rows for b in rows):
            score = 8*(0 in rows) + sum(6*x.bit_count()-10 for x in rows)
            (pure if 0 in rows else impure).append(score)
    assert (len(pure), min(pure), len(impure), min(impure)) == (45, 0, 45, 2)
    print("Triple trace scores checked", flush=True)


def verify_certificates(small=False):
    records = {}
    weakest = {}
    folder = HERE / ('frontier' if small else 'certs')
    for path in sorted(folder.glob('*.gz')):
        with gzip.open(path, 'rt') as stream:
            case, data = json.load(stream)
        n, m, T, branch, c, price, cut = case
        assert all(type(x) is int for x in (n, m, T, c, price, cut))
        assert branch != "cap" and (m == 159 if small else m <= LAST) and path.name == '-'.join(map(str, case))+'.gz'
        gap = replay(case, data)
        assert type(gap) is int and gap > 0, (path, gap)
        records[tuple(case)] = gap
        weakest[m] = min(weakest.get(m, (gap, path.name)), (gap, path.name))
        print("PASS", path.name, gap, flush=True)
    used = set()
    for m in ([159] if small else range(151, LAST+1, 2)):
        for n in range(15,23):
            start = {18:3, 19:3, 20:2}.get(n, 0) if small else 0
            for j in range(start, n//3+1):
                candidates = [case for case in records if case[:2] == (n, m)
                              and (case[2] == -1 or case[2] == j or
                                   case[2] == 9 and j >= 2 or case[2] == 8 and j >= 3)]
                def pick(b):
                    return next((z for z in candidates if z[3] == b), None)
                if pick('all'):
                    used.add(pick('all'))
                    continue
                # A comparable pair requires at least two nonisolated points.
                if n-3*j >= 2 and not (small and n == 18 and j == 3):
                    assert pick('cmp'), (n, m, j, 'cmp')
                    used.add(pick('cmp'))
                if pick('anti'):
                    used.add(pick('anti'))
                    continue
                match = next(((a,b) for a in candidates for b in candidates
                              if a[3] == 'strong' and b[3] == 'weak'
                              and (a[4], a[6]) == (b[4], b[6])), None)
                assert match, (n, m, j, 'pair threshold')
                used.update(match)
        gap, name = weakest[m]
        print("Covered", m, "on 15-17 and 21-22 points plus the specified subcases on 18-20." if small else "on 15-22 points.",
              "Certificates", sum(z[1] == m for z in records),
              "least numerator", gap, name, flush=True)
    assert set(records) == used, ("redundant", set(records)-used)
    print(len(used), "certificates passed. Common denominator", DEN, flush=True)


def verify_induction():
    from scalar import scalar
    totals = Counter()
    excess = {D: 0 for D in range(1,(LAST+1)//2)}
    assert max(excess) == 78
    used = set()
    for D, new in enumerate((2, 2, 3, 3, 4, 4, 4), 79):
        assert set(excess) == set(range(1,D))
        assert all(excess[i] <= excess[i+1] for i in range(1,D-1))
        s = new+1
        assert s > max(excess.values())
        m = 2*D+s
        e = min(2 if D == 82 else 4, s-excess[D-2]+1)
        gaps = []
        for n in range(15, D-e+1):
            case = [n,m,e,'cap',1,28,D]
            path = HERE / 'caps' / ('-'.join(map(str,case))+'.gz')
            if path.exists():
                with gzip.open(path, 'rt') as stream:
                    claimed, data = json.load(stream)
                assert claimed == case
                gap = replay(case, data)
                assert type(gap) is int and gap > 0, (case,gap)
                gaps.append(gap)
                used.add(path)
            else:
                assert scalar(n,m,D,e), ("uncovered",case)
                totals['scalar'] += 1
        excess[D] = new
        print("D",D,"maximum",m-1,"e",e,"certificates",len(gaps),
              "least numerator",min(gaps),flush=True)
    assert used == set((HERE/'caps').glob('*.gz'))
    print("Induction passed with",len(used),"certificates and",totals['scalar'],
          "scalar cases.",flush=True)
    # Exact implications for the minimum and relative frequency.
    from fractions import Fraction
    def guaranteed(size):
        return next((D for D in excess if 2*D+excess[D]>=size),86)
    for num, den in [(49,100),(48,100)]:
        m = next(z for z in range(1,200) if guaranteed(z)*den<=z*num)
        print("Strictly above",Fraction(num,den),"through",m-1,"members.",flush=True)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        def build(name):
            exe = Path(tmp) / name
            flags = ['-fsanitize=undefined', '-fno-sanitize-recover=undefined'] if name == 'prefix' else []
            subprocess.run(['g++', '-O3', '-std=c++17', *flags, HERE/(name+'.cpp'),
                            '-o', exe], check=True)
            return exe
        local_checks(build)
        subprocess.run([sys.executable, '-IB', HERE / 'star_test.py',
                        *map(str, range(151, 160, 2))], check=True)
        subprocess.run([build('prefix'), '23', "79", "151", "159", '5'], check=True)
        verify_certificates()
        verify_certificates(small=True)
        verify_induction()
    print("PASS. Extension through", LAST+1, "members under the stated mathematical inputs.")

if __name__ == '__main__':
    main()
