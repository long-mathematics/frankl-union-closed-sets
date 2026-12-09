#!/usr/bin/env python3
"""Independent finite checks of the fibre-count bounds for maximal8 orbits."""
import itertools,json
from pathlib import Path
H=Path(__file__).resolve().parent
def closure(gs):
 F={0}
 for G in gs:F|={A|G for A in tuple(F)}
 return F
small=[]
for pairs,expected in [([3,12,48,192,768,1025],64),([3,12,48,192,768,5],56)]:
 gs=[sum(1<<j for j,P in enumerate(pairs) if P&(1<<i)) for i in range(11)]
 F=closure(gs);assert len(F)==expected
 induced={sum(1<<j for j,P in enumerate(pairs) if P&mask==P) for mask in range(2048)}
 assert {63^A for A in induced}==F
 small.append({'pairs':pairs,'projection_members':len(F),'two_methods_agree':True})
# Three unavoidable-coordinate predicates for a zero-projection generator.
# Singleton predicates are the five base bits; one extra predicate is bit0 OR bit1.
counts=[]
predicates=[(i,) for i in range(5)]+[(0,1)]
for indices in itertools.combinations_with_replacement(range(6),3):
 clauses=[predicates[i] for i in indices]
 if indices.count(5)>1:continue
 if any(sum(v in c for c in clauses)>2 for v in [0,1]):continue
 if any(sum(v in c for c in clauses)>1 for v in [2,3,4]):continue
 satisfying=[s for s in range(32) if all(any(s&(1<<v) for v in c) for c in clauses)]
 assert len(satisfying)<=8
 counts.append({'predicates':clauses,'unavoidably_covered_projections':len(satisfying),'family_lower_bound':64-len(satisfying)})
# One forced singleton coordinate plus four flexible matching edges.
single=[]
for predicates in itertools.combinations_with_replacement(range(5),3):
 if predicates.count(0)>2 or any(predicates.count(i)>1 for i in range(1,5)):continue
 bad=sum(all(s&(1<<i) for i in predicates) for s in range(32));assert bad<=8
 single.append({'predicates':predicates,'unavoidably_covered_projections':bad,'family_lower_bound':64-bad})
result={'pair_projection_checks':small,'path2_matching3_predicates':counts,'matching4_single_isolate_predicates':single,'all_checks_passed':True,'path_predicate_cases':len(counts),'single_predicate_cases':len(single)}
(H/'fibre_invariant_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'all_checks_passed':True,'pair_projection_sizes':[x['projection_members'] for x in small],'path_predicate_cases':len(counts),'single_predicate_cases':len(single)}))
