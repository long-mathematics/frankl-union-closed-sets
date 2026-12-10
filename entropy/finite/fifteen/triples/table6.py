"""Check Table 6 of arXiv:1903.02317v1, p. 9, as printed. Standard library."""
from itertools import combinations_with_replacement
from verify import key, parse, act, NEG

# Four triples on nine points give nine nonzero incidence columns with 12 ones.
# There are at most three nonsingleton columns, with total excess three.
shared = [x for x in range(1,16) if x.bit_count() >= 2]
types = set()
for count in (1,2,3):
    for selection in combinations_with_replacement(shared, count):
        if sum(x.bit_count()-1 for x in selection)!=3:
            continue
        cols = list(selection)
        for i in range(4):
            cols += [1 << i] * (3-sum((x >> i) & 1 for x in selection))
        assert len(cols)==9
        T = tuple(sum(1 << k for k,x in enumerate(cols) if x >> i & 1)
                  for i in range(4))
        if len(set(T))==4:
            types.add(key(T))
printed = ['123 459 689 789', '129 349 569 789', '128 349 569 789',
           '123 457 689 789', '123 124 356 789', '125 345 689 789',
           '123 468 569 789', '127 348 569 789']
listed = {key(parse(s)) for s in printed}
mapping = [x-1 for x in (7,8,9,5,6,4,3,1,2)]
assert {act(mapping,x) for x in parse(printed[3])} == set(parse(printed[4]))
assert listed <= types and len(listed)==7 and len(types)==8
assert types-listed == {key(parse(NEG['P4'][0]))}
print("PASS 8 types, 7 distinct printed entries, J isomorphic to K, missing P4.")
