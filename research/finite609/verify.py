"""Exact extension of the pinned 601-set calculation to odd sizes 601--607."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

if len(sys.argv) != 3:
    raise SystemExit("Usage: python3 -IB verify.py ../finite601 WORKERS")
source_dir = Path(sys.argv[1]).resolve()
workers = int(sys.argv[2])
if workers < 1:
    raise SystemExit("WORKERS must be positive")
manifest = (source_dir / 'SHA256SUMS').read_bytes()
assert sha256(manifest).hexdigest() == '95f18da67619c354bfb2e9062334c94c7d9c607314ef02f38193c365b8de51c2'
for record in manifest.decode().splitlines():
    digest, filename = record.split()
    assert sha256((source_dir / filename).read_bytes()).hexdigest() == digest, filename

# Reuse only the pinned definitions, never the old size test or its driver.
def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

old_file = source_dir / 'run.py'
body, separator, _ = old_file.read_text().partition('def verify(leaf):')
assert separator
body = replace_once(body, 'dest=Path(__file__).resolve().parent', 'dest=source_dir')
body = replace_once(body, "sys.argv.append('15')", "sys.argv.append('16')")
body = replace_once(body, 'M=599', 'M=607')
body = replace_once(body, '(591,M,15)', '(601,M,16)')
# Inherited lower bounds using 591 or 587 in union mass denominators remain valid.
# If no free seven exists the count on thirteen points pays the whole reserve.
before, delimiter, after = body.partition('    goal=up(800*step,M)')
assert delimiter and after.count('    m=panel[tuple(box)]') == 1
body = before + after[after.index('    m=panel[tuple(box)]'):]
body = replace_once(body, '188*min(1000', '246*min(1000')
body = replace_once(body, 'pay+6*goal*M>=need*M', 'pay>=need*M')
assert 'reduce=True' not in body
sys.argv[1] = str(source_dir.parent / 'finite551' / 'frontier')
exec(compile(body, str(old_file), 'exec'), globals())
sys.argv[1] = str(source_dir)

from frontier import load_pinned, n as minimum_columns
from bounds import eta, ln2

# The frontier imported the comparison tables and verified all input hashes.
# Restore those tables after reloading the pinned size and dimension formulas.
saved_rates = list(check.rates)
assert (minimum_columns, M) == (16, 607)
assert (first_new, len(saved_rates)) == (527, 552)
assert saved_rates[:164] == tables.a + tables.b + tables.c
assert prev.parent == source_dir.parent / 'finite551'
load_pinned(check, [
    ('hi<=599', 'hi<=607'),
    ('regions[0][0]==15', 'regions[0][0]==16'),
    ('adj+=244*min', 'adj-=roof(unit_cost,roof(k*unit,k*unit))\n            adj+=287*min'),
])
assert check.rates == saved_rates[:len(check.rates)]
check.rates = saved_rates
assert check.upper_n == 15  # Keep the inherited power-test denominator 14.
load_pinned(witnesses, [('range(587,600,2)', 'range(601,608,2)')])
witnesses.END = M
assert M//2 == 16+287
assert 2784+3*(M-300) > 6*M and 2784+9*120 > 6*M
assert 49322 > 11*7*M and M-1 < 36*17
assert 13*189 > 245*10

# The pair estimate in the note applies only to this mode-zero box.
pair_box = [480,482,189,193,226,234]
def pair_gain():
    assert (phi0+1)*530 < 858*S
    assert ln2+100+eta(60*step)+eta(940*step)+20000 < 922*step
    # The four output probabilities are at most .0036, .2809, .2809, .5036.
    assert 530**2 == 280900 and 60**2 == 3600
    assert 1000000 - 2*500**2 + 60**2 == 503600
    collision = 36**2 + 2*2809**2 + 5036**2
    assert collision * eu(880*step) < 10**8*S
    assert 880*1000 - 858*922 > 80*1000

def checked_suffix(start, box, arr, terms, N, f, pad, c2, need, end, marks):
    assert (start,end,marks) == (601,607,16)
    if box != pair_box:
        return suffix(start, box, arr, terms, N, f, pad, c2, need, end, marks)
    p,q,h,k,w,y = box
    assert arr[2] >= 9*S and (q-470)*9*(p-y) >= 20*1000
    assert 0 < need <= 20*step
    return 50

check.suffix = checked_suffix

def verify(leaf):
    box, node = leaf
    if tuple(box) in panel:
        assert node[0] == panel[tuple(box)]
    if box == pair_box:
        assert node[0] == 0
    result = check.cell(box,node,[(16,601,607)],meshes=(4000,))
    assert result in (0,1,4,11,16,17,26,27,48,49,50), (box,result)
    return result

def partition():
    tree = json.loads((root/'sizes.json').read_text())
    raw = list(walk([0,500,70,1000,0,500],tree))
    assert len(raw) == 1139 and raw.count(None) == 49
    leaves = [leaf for leaf in raw if leaf]
    for path, size in [(prev.parent/'patch.json',1153), (prev/'patch18.json',1302),
                       (dense/'patch.json',1795)]:
        leaves = refine(leaves,path)
        assert len(leaves) == size
    patch = {tuple(b):node for b,node in json.loads((dest/'patch.json').read_text())}
    assert len(patch) == 11
    leaves = [leaf for b,node in leaves for leaf in walk(b,patch.pop(tuple(b),node))]
    assert not patch and None not in leaves and len(leaves) == 1797
    # Split one mode-one leaf at h = .222. Keep the original lower half.
    target = [382,390,215,229,187,218]
    pos, = [i for i,(b,_) in enumerate(leaves) if b == target]
    b, old = leaves[pos]
    assert old[0] == 1
    high = [1, [-492018939,1252235663,606740674,0,-694909186,2130062178,
                -11408438700,23095362,0,0,0,0,0,0,0,0,0,0,395052824,0]]
    halves = list(walk(b,[1,high,old]))
    assert halves == [([382,390,215,222,187,218],old),
                      ([382,390,222,229,187,218],high)]
    leaves[pos:pos+1] = halves
    assert len(leaves) == 1798 and None not in leaves
    assert sum(b == pair_box for b,_ in leaves) == 1
    parents = list(range(164))
    for i,row in enumerate(tables.c):
        parents.extend([104+i]*(230-row[8]))
    assert len(parents) == first_new
    used = {parents[m-2] for _,(m,vec) in leaves if 2<=m<first_new+2}
    assert used <= set(tables.used())
    assert all(0 <= m < len(check.rates)+2 for _,(m,_) in leaves)
    return leaves

if __name__ == '__main__':
    pair_gain()
    witnesses.boundary()
    quadratic.scalar()
    leaves = partition()
    print('Leaves',len(leaves),'including one split in h',flush=True)
    with ProcessPoolExecutor(workers) as pool:
        # Replay every Gram comparison added since the 521-set calculation.
        for result in pool.map(gramcheck.verify, check.rates[first_new:]):
            print('Gram', *result, flush=True)
        results = Counter(pool.map(verify,leaves))
    assert sum(results.values()) == 1798 and results[50] == 1
    assert results[49] == 141 and results[48] == 76
    print('Odd sizes 601 through 607, 16 to 303 columns', sorted(results.items()))
    print('At least 609 members')
