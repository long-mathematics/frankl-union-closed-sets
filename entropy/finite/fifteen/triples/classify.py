"""Classify a nonempty JSON array of distinct triples of integers.
Pass a file name or pipe the JSON to stdin. Only the standard library is used.
"""
from collections import defaultdict, deque
from itertools import combinations, permutations
import json
from pathlib import Path
import sys
from verify import HERE, POS, NEG, parse, key, patterns

POS_KEYS = {key(parse(text)): name for name,text in POS.items()}
NEG_KEYS = {key(parse(text)): name for name,(text,_) in NEG.items()}


def local_masks(rows):
    support = sorted(set().union(*rows))
    labels = {x:1 << i for i,x in enumerate(support)}
    return tuple(sum(labels[x] for x in r) for r in rows)


def match(template, rows):
    """Return the original point labels in the order used by the certificate."""
    T = parse(template)
    base = defaultdict(list)
    for i in range(max(T).bit_length()):
        base[tuple(j for j,a in enumerate(T) if a >> i & 1)].append(i)
    points = sorted(set().union(*rows))
    for order in permutations(rows):
        other = defaultdict(list)
        for p in points:
            other[tuple(j for j,a in enumerate(order) if p in a)].append(p)
        if {k:len(v) for k,v in base.items()} == {k:len(v) for k,v in other.items()}:
            result = [None]*len(points)
            for signature,indices in base.items():
                for i,x in zip(indices,other[signature]):
                    result[i] = x
            return result
    raise ValueError("Isomorphism check failed")


def classify(data):
    if not isinstance(data,list) or not data:
        raise ValueError("Expected a nonempty list of triples")
    triples = []
    through = defaultdict(list)
    for i,r in enumerate(data):
        if (not isinstance(r,list) or len(r)!=3 or not all(type(x) is int for x in r)
                or len(set(r))!=3):
            raise ValueError("Each triple must have three distinct integer labels")
        triples.append(frozenset(r))
        for x in r:
            through[x].append(i)
    if len(set(triples))!=len(triples):
        raise ValueError("Duplicate triples")
    seen,expanded,parts = set(),set(),[]
    for i in range(len(triples)):
        if i in seen:
            continue
        seen.add(i)
        queue = deque([i])
        block = []
        while queue and len(block)<5:
            v = queue.popleft()
            block.append(v)
            for x in sorted(triples[v]):
                if x in expanded:
                    continue
                expanded.add(x)
                for j in through[x]:
                    if j not in seen:
                        seen.add(j)
                        queue.append(j)
        for k in range(3,len(block)+1):
            for sub in combinations(block,k):
                rows = [triples[j] for j in sub]
                code = POS_KEYS.get(key(local_masks(rows)))
                if code:
                    labels = match(POS[code],rows)
                    proof = json.loads((HERE/'certificates'/(code+'.json')).read_text())
                    return {"FC":True,"pattern":code,"triples":[data[j] for j in sub],
                            "point_order":labels,"weights":proof["weights"],
                            "certificate":"certificates/"+code+".json"}
        rows = [triples[j] for j in block]
        name = NEG_KEYS[key(local_masks(rows))]
        parts.append({"type":name, "point_order":match(NEG[name][0],rows),
                      "coatom_multiplicities":NEG[name][1]})
    return {"FC":False, "components":parts}


def test():
    for name,t in POS.items():
        p = [[31-2*int(j,16) for j in x] for x in t.split()[::-1]]
        out = classify(p)
        assert out["FC"] and out["pattern"]==name
        for bits in parse(t):
            assert set(out["point_order"][i] for i in range(len(out["point_order"]))
                       if bits>>i&1) in [set(row) for row in p]
    for n,r,parts in patterns(15):
        if r == 0:
            continue
        p = []
        for i,name in enumerate(parts):
            p.extend([[int(j,16)+20*i for j in x] for x in NEG[name][0].split()])
        out = classify(p[::-1])
        assert not out["FC"] and sorted(t['type'] for t in out['components'])==sorted(parts)
    assert classify([[2*i,2*i+1,2*i+2] for i in range(100)])['FC']
    print("PASS classifier examples")


if __name__=="__main__":
    if len(sys.argv)==2 and sys.argv[1]=='--test':
        test()
    else:
        data = json.loads(Path(sys.argv[1]).read_text()) if len(sys.argv)>1 else json.load(sys.stdin)
        print(json.dumps(classify(data),indent=2))
