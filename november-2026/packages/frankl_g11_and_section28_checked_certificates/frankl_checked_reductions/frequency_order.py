"""Canonical ascending original frequencies, compatible with natural poset labels."""
from pysat.formula import IDPool
from binary_cardinality import BinaryCardinality,neg

def count_bits(helper,lits,width):
    fixed=sum(v is True for v in lits);variables=[v for v in lits if not isinstance(v,bool)]
    base=helper.sum_bits(variables);out=[];carry=False
    for j in range(width):
        s,carry=helper.full_adder([base[j] if j<len(base) else False,bool(fixed&(1<<j)),carry]);out.append(s)
    helper.clause(neg(carry))
    return out

def greater_equal(helper,left,right):
    # The final carry in A + (2^w-1-B) + 1 is true exactly when A>=B.
    carry=True
    for a,b in zip(left,right):_,carry=helper.full_adder([a,neg(b),carry])
    helper.clause(carry)

def extend(cnf,p,names):
    pool=IDPool(start_from=cnf.nv+1);helper=BinaryCardinality(pool,cnf);start=len(cnf.clauses)
    rows=[row for block in ['L','R','S','T'] for row in names['rows'][block]]
    width=len(rows).bit_length();counts=[count_bits(helper,[row[i] for row in rows],width) for i in range(p['ordinary_coordinates'])]
    for a,b in zip(counts,counts[1:]):greater_equal(helper,a,b)
    p.update(ordinary_frequency_order='nondecreasing original frequencies',frequency_order_cut_clauses=len(cnf.clauses)-start,variables=cnf.nv,clauses=len(cnf.clauses))
    return cnf,p,names
