#!/usr/bin/env python3
"""Active-point cut for the distinguished isolated avoiding section only."""
from pysat.formula import IDPool
from binary_cardinality import BinaryCardinality,neg
def add_support_cut(cnf,parameters,names,minimum):
 w=parameters['ordinary_coordinates'];pool=IDPool(start_from=cnf.nv+1);b=BinaryCardinality(pool,cnf);tags=[]
 # S,T have absence bit x=1. Their y column is active because S is nonempty.
 assert names['rows']['S']
 for i in range(w):
  tag=pool.id();tags.append(tag);absences=[row[i] for block in ['S','T'] for row in names['rows'][block]]
  b.clause(-tag,*[neg(a) for a in absences])
  for a in absences:b.clause(a,tag)
 b.add(tags,minimum-1,'atleast')
 parameters.update(isolated_section_minimum_active_points=minimum,variables=cnf.nv,clauses=len(cnf.clauses));names['isolated_section_active_ordinary']=tags
 return cnf,parameters,names
