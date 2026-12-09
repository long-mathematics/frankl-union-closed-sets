"""Exact abundance in every nontrivial proper principal ideal of actual rows."""
from pysat.formula import IDPool
from binary_cardinality import BinaryCardinality,neg
from frequency_order import count_bits

def add_cut(cnf,complement_rows):
    b=BinaryCardinality(IDPool(start_from=cnf.nv+1),cnf)
    m=len(complement_rows);n=len(complement_rows[0]);width=m.bit_length()+1
    start=len(cnf.clauses)
    def conjunction(values):
        result=True
        for x in values:result=b.and_or(result,x,is_or=False)
        return result
    for i,A in enumerate(complement_rows):
        # Original B subset A iff complement(A) subset complement(B).
        included=[True if i==j else conjunction(
            b.and_or(neg(a),bb,is_or=True) for a,bb in zip(A,B))
            for j,B in enumerate(complement_rows)]
        members=count_bits(b,included,width)
        trivial=conjunction(neg(bit) for bit in members[1:])
        whole_family=conjunction(bit if m>>j&1 else neg(bit) for j,bit in enumerate(members))
        witnesses=[trivial,whole_family]
        for v in range(n):
            degrees=count_bits(b,[b.and_or(inc,neg(row[v]),is_or=False)
                for inc,row in zip(included,complement_rows)],width-1)
            carry=True
            for left,right in zip([False]+degrees,members):
                _,carry=b.full_adder([left,neg(right),carry])
            witnesses.append(carry)
        b.clause(*witnesses)
    return {'all_nontrivial_proper_principal_ideals_abundant':True,
            'whole_family_exempted_by_exact_member_count':True,
            'principal_ideal_abundance_clauses':len(cnf.clauses)-start}
