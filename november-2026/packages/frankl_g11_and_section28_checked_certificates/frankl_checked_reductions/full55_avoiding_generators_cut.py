"""Every point is avoided by at least eight actual irreducibles in M55."""
from pysat.formula import IDPool
from binary_cardinality import BinaryCardinality

def add_cut(cnf,complement_rows,tags,minimum=8):
    assert len(complement_rows)==len(tags)
    b=BinaryCardinality(IDPool(start_from=cnf.nv+1),cnf)
    start=len(cnf.clauses)
    for v in range(len(complement_rows[0])):
        witnesses=[b.and_or(t,row[v],is_or=False) for t,row in zip(tags,complement_rows)]
        b.add(witnesses,minimum,'atleast')
    return {'minimum_actual_irreducibles_avoiding_each_point':minimum,
            'avoiding_irreducible_cut_clauses':len(cnf.clauses)-start}
