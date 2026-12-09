#!/usr/bin/env python3
"""Rebuild a saved dual CNF from its own source snapshot and exact parameters."""
import argparse,hashlib,importlib.util,inspect,json,sys
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('model',type=Path);ap.add_argument('out',type=Path);a=ap.parse_args();a.model=a.model.resolve();a.out.mkdir(exist_ok=False)
sys.path.insert(0,str(a.model));spec=importlib.util.spec_from_file_location('saved_dual',a.model/'dual_types_binary.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
p=json.loads((a.model/'parameters.json').read_text());kwargs={'m':p['m'],'n':p['n'],'g':p['g'],'cap':p['frequency_cap'],'min_critical':p['min_critical'],'fix_triple':p['fix_degree_three_type'],'min_size':p['minimum_nonempty_member_size'],'irreducible_types':p['irreducible_types'],'critical_pair':p['critical_pair_types'],'require_triple':p['require_degree_three_type'],'exact_min_size':p['minimum_nonempty_member_size_exact'],'exact_generators':not p['generator_redundancy_allowed'],'minimum_pair_cuts':p['minimum_pair_deletion_cuts'],'maximal_filter_cut':p['maximal_filter_cut'],'min_maximal':p['min_maximal_types'],'max_type_size':p['max_generator_degree']}
if 'higher_deletions' in inspect.signature(module.build).parameters:kwargs['higher_deletions']=bool(p.get('higher_irreducible_deletions'))
cnf,rebuilt_parameters,mapping=module.build(**kwargs);cnf.to_file(a.out/'instance.cnf');(a.out/'mapping.json').write_text(json.dumps(mapping,indent=2)+'\n')
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
checks={f:digest(a.out/f)==digest(a.model/f) for f in ['instance.cnf','mapping.json']};assert all(checks.values()),checks
result={'verified':True,'exact_byte_rebuild':checks,'model':str(a.model),'kwargs':kwargs,'cnf_sha256':digest(a.out/'instance.cnf'),'source_sha256':digest(a.model/'dual_types_binary.py'),'cardinality_source_sha256':digest(a.model/'binary_cardinality.py'),'argv':sys.argv}
(a.out/'rebuild_verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
