"""Common residual row reducible, or at least k actual irreducibles."""
from pysat.formula import IDPool
from binary_cardinality import BinaryCardinality,neg

def add_cut(cnf,complement_rows,target_index,tags,minimum):
 pool=IDPool(start_from=cnf.nv+1);b=BinaryCardinality(pool,cnf);target=complement_rows[target_index]
 many=pool.id();b.add(tags,minimum,'atleast',gate=many);choices=[many]
 for i,left in enumerate(complement_rows):
  if i==target_index:continue
  for j in range(i+1,len(complement_rows)):
   if j==target_index:continue
   right=complement_rows[j];w=pool.id();choices.append(w)
   # The distinct actual rows other than A are proper below A whenever
   # their complement intersection equals the complement of A.
   for q,l,r in zip(target,left,right):
    b.clause(-w,neg(q),l);b.clause(-w,neg(q),r);b.clause(-w,neg(l),neg(r),q)
 b.clause(*choices)
 return {'many_irreducibles_flag':many,'decomposition_witnesses':choices[1:],'minimum':minimum,'target_index':target_index}
