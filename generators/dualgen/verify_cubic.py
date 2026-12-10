#!/usr/bin/env python3
"""Exact seven-leaf proof for the local trace inequality in cubic.md."""
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

TRIPLES = [64 | (3 << (2*i)) for i in range(3)]
ADDITIONS = {0}
for triple in TRIPLES:
    ADDITIONS |= {x | triple for x in ADDITIONS}
ADDITIONS.remove(0)

def score(m):
    c = m >> 6
    pairs = [(m >> (2*i)) & 3 for i in range(3)]
    i = pairs.count(1) + pairs.count(2)
    j = pairs.count(3)
    return 4364*c - 2222 + 621*(i+2*j-6*c) + 13*(2*j*(1-c)-c*i)

allowed = [m for m in range(128)
           if m < 64 or any(m & t == t for t in TRIPLES)]

# A row (P,N,b) represents sum_{P} f - sum_{N} f <= b.
rows = []
for x in allowed:
    for y in allowed:
        if x < y and (x | y) not in (x,y):
            rows.append(([x,y],[x|y],1))
    for t in TRIPLES:
        rows.append(([x],[x|t],0))
for y in allowed:
    if y >= 64:
        predecessors = [x for x in range(64) if any((x|t)==y for t in ADDITIONS)]
        rows.append(([y],predecessors,0))
for a,b in ((1,2),(4,8),(16,32),(1,4),(4,16)):
    rows.append(([b],[a],0))

def verify(node, fixed):
    assert isinstance(node,list)
    if len(node)==3:
        i,left,right = node
        assert type(i) is int and i in allowed and i not in fixed
        return verify(left, {**fixed,i:0}) + verify(right, {**fixed,i:1})
    scale, multipliers = node
    assert type(scale) is int and scale>0
    costs = [scale*score(m) for m in range(128)]
    constant = 0
    for key, weight in multipliers.items():
        assert 0<=int(key)<len(rows) and type(weight) is int and weight>=0
        pos,neg,b = rows[int(key)]
        for m in pos:
            costs[m] += weight
        for m in neg:
            costs[m] -= weight
        constant -= b*weight
    lower = constant + sum(costs[m]*fixed[m] if m in fixed else min(0,costs[m])
                           for m in allowed)
    assert lower >= 0
    return 1

if __name__ == '__main__':
    tree = json.loads(Path(__file__).with_name("cubic.json").read_text())
    n = verify(tree,{127:1})
    assert n == 7
    print("Verified",n,"leaves and the mean-frequency bound 1111/2182 for k=3.")
