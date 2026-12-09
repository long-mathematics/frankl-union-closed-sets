#!/usr/bin/env python3
"""Exact witnesses for a lower bound on the number of actual irreducibles."""
from pysat.formula import IDPool
from binary_cardinality import BinaryCardinality,neg

def add_irreducible_bound(cnf,rows,minimum):
    pool=IDPool(start_from=cnf.nv+1);b=BinaryCardinality(pool,cnf)
    def conjunction(values):
        vs=[]
        for v in values:
            if v is False:return False
            if v is not True:vs.append(v)
        if not vs:return True
        if len(vs)==1:return vs[0]
        z=pool.id()
        for v in vs:b.clause(-z,v)
        b.clause(z,*[neg(v) for v in vs]);return z
    inclusion={}
    for i,A in enumerate(rows):
        for j,B in enumerate(rows):
            if i==j:continue
            implication=[b.and_or(neg(a),bb,is_or=True) for a,bb in zip(A,B)]
            inclusion[i,j]=conjunction(implication)
    tags=[]
    for i,A in enumerate(rows):
        t=pool.id();tags.append(t);witnesses=[]
        for v,a in enumerate(A):
            if a is True:continue
            w=pool.id();witnesses.append(w);b.clause(-w,neg(a))
            for j,B in enumerate(rows):
                if i!=j:b.clause(-w,neg(inclusion[i,j]),B[v])
        b.clause(-t,*witnesses)
    b.add(tags,minimum,'atleast')
    return {'tag_variables':tags,'required_irreducibles':minimum}

def extend(cnf,p,names,minimum=10):
    rows=[row+[bool(bits&1),bool(bits&2)] for block,bits in [('L',0),('R',2),('S',1),('T',3)] for row in names['rows'][block]]
    start=len(cnf.clauses);add_irreducible_bound(cnf,rows,minimum)
    p.update(minimum_actual_irreducibles=minimum,variables=cnf.nv,clauses=len(cnf.clauses),actual_irreducible_cut_clauses=len(cnf.clauses)-start)
    return cnf,p,names
