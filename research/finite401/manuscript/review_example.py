"""Reproduce Section 8's example and check the chord correction on a real interval."""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from collections import Counter
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import parallel
import check
import edge

def chord_check():
    # An interval reached in the first row of lines.json.
    S = 10**16
    left, right, C = 2946796875000000, 2976562500000000, 2470000000000000
    mid = (left + right) // 2
    def g(x):
        return x * max(0, x-C)
    high = -(-g(right)//S)
    def margins(value):
        slope = (high-value)*S//(right-left)
        y = high-slope*(right-mid)//S
        return tuple(y*S + slope*(x-mid) - g(x) for x in (left,right))
    before = margins(g(left)//S)
    after = margins(-(-g(left)//S))
    assert before[0] == -610468750000000 and min(after) >= 0
    print("Chord endpoint margins in units of 10^-32")
    print("Archived",before)
    print("Corrected",after)

def inspect(item):
    box, node = item
    corrections = []
    original = edge.cover
    def record(*args):
        result = original(*args)
        if result:
            corrections.append((args[3],args[-1]))
        return result
    edge.cover = record
    try:
        result = check.cell(box, node, [(15,361,399)])
    finally:
        edge.cover = original
    assert result >= 0 and len(corrections) == int(result == 2)
    if corrections:
        mesh, units = corrections[0]
        return units, box, node[0], mesh

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    chord_check()
    tree = parallel.json.loads((parallel.HERE / "tree.json").read_text())
    leaves = [leaf for leaf in parallel.walk([0,500,70,1000,0,500],tree) if leaf]
    with ProcessPoolExecutor(6) as pool:
        rows = [r for r in pool.map(inspect,leaves) if r]
    assert len(rows)==271 and all(mode>=2 for _,_,mode,_ in rows)
    by_table = Counter("projected" if row[2]<17 else "weighted" for row in rows)
    assert by_table == dict(projected=63, weighted=208)
    assert max(rows) == (34812229619567,[389,390,244,245,171,179],24,20000)
    assert check.rates[24-2] == [389,391,4450,24900,435,953210,1017523,201,227,380]
    print("Last-coordinate leaves by table", dict(by_table))
    print("Largest accepted correction in units of 10^-16, box, mode, mesh",max(rows))
