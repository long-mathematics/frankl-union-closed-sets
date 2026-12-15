"""Verify the omission-witness tests on all odd sizes from 501 to 599."""
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from pathlib import Path
import json
from itertools import product
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check

# Exact copies from research/finite501 at 9e1a276.
PINS = {
    'bounds.py':'0962fcf5081ed4b1f5b18ebc63fce8d69f67f786aae1067f79b8419408e97c23',
    'rates.json':'9c4a971b3a5821cee498407941b97bac637ab7c0c1a5374c884a792c0921d9f6',
    'lines.json':'99d9310a29081b5d54d0c730f8dea5635a306b19fca4d3bd6742ad8a04a7ed0d',
    'gram.json':'c0ace3eb576fd797f87575a7c1a9bba5a780c6ab337848f204b9226132df1e1f',
}

def walk(box, node, scale=1):
    if node == 'skip':
        assert scale == 1
        p, q, h, k, w, y = box
        assert w > q or y*1000 < p*p
        yield None
    elif node[0] == 'fine':
        assert scale == 1 and len(node) == 9
        for bits, child in zip(product(range(2),repeat=3),node[1:],strict=True):
            sub = [v for (x,y),bit in zip(zip(box[::2],box[1::2]),bits)
                   for v in ((x+y,2*y) if bit else (2*x,x+y))]
            yield from walk(sub,child,2)
    elif len(node) == 3:
        assert scale == 1
        i, high, low = node
        assert type(i) is int and 0 <= i <= 2
        a, b = box.copy(), box.copy()
        a[2*i+1] = b[2*i] = (box[2*i]+box[2*i+1])//2
        assert a != box and b != box
        yield from walk(a, low)
        yield from walk(b, high)
    else:
        yield box, node, scale

def test(job):
    box, node, scale, marks = job
    check.upper_n = 30 if marks == 30 else 33
    if marks == 34:
        assert len(node[1]) in (20,27)  # No dimension hypothesis in the first tree.
    kind = check.cell(box, node, [(marks,501,599)], scale=scale)
    assert kind in (0,1,2), (box, marks)
    return kind

def run(filename, marks, workers):
    tree = json.loads((HERE/filename).read_text())
    leaves = list(walk([0,500,70,1000,0,500],tree))
    jobs = [(*x,marks) for x in leaves if x]
    with ProcessPoolExecutor(workers) as pool:
        kinds = list(pool.map(test,jobs,chunksize=1))
    print('Marks', marks, 'tested', len(jobs), 'direct/pair', kinds.count(0),
          'triangle', kinds.count(1), 'empty-output credit', kinds.count(2),
          'empty boxes', leaves.count(None), 'using powers', sum(any(node[1][27:]) for _,node,_,_ in jobs),
          "half-grid", sum(scale == 2 for _,_,scale,_ in jobs),
          flush=True)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for name, digest in PINS.items():
        assert sha256((HERE/name).read_bytes()).hexdigest() == digest
    print('Matched all four inherited inputs. Odd sizes 501 to 599.')
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    run('result34.json', 34, workers)
    run('p31.json', 31, workers)
    run('half30.json', 30, workers)
