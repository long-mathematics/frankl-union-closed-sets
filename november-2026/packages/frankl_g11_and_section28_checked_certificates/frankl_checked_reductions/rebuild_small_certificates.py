#!/usr/bin/env python3
"""Byte-exact rebuilds from archived source for the section and incidence proofs."""
import ast,hashlib,importlib.util,json,sys
from pathlib import Path
H=Path(__file__).resolve().parent;out=H/'small_certificate_rebuilds';out.mkdir(exist_ok=False);reports=[]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for name in ['universe_n7_anchor_model','universe_n8_anchor_model','universe_n9_min4_model']:
 model=H/name;p=json.loads((model/'parameters.json').read_text());sys.path.insert(0,str(model));spec=importlib.util.spec_from_file_location('snapshot_universe',model/'universe_section.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 cnf,params,mapping=module.build(p['n_exact_support'],p['members'],p['frequency_cap'],minimum=p['minimum_nonempty_size'],min_irred=p['minimum_actual_irreducibles'],deletion=p['irreducible_omits_abundant_point'],ordered=p['frequency_order'],anchor=p['anchor_member'])
 target=out/(name+'.cnf');cnf.to_file(target);assert digest(target)==digest(model/'instance.cnf');reports.append({'model':name,'verified':True,'cnf_sha256':digest(target),'source_sha256':digest(model/'universe_section.py')});sys.path.pop(0)
# The archived incidence builder is a command-line module. Execute only its
# construction prefix, ending before any output directory or solver call.
model=H/'incidence_g11_n13_bound55_model';source=model/'incidence_lower_bound.py';tree=ast.parse(source.read_text());body=[]
for node in tree.body:
 if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='name' for t in node.targets):break
 body.append(node)
else:raise AssertionError('Archived construction boundary not found')
sys.path.insert(0,str(model));sys.argv=[str(source)];namespace={'__file__':str(source),'__name__':'snapshot_prefix'};exec(compile(ast.Module(body=body,type_ignores=[]),str(source),'exec'),namespace)
cnf=namespace['cnf'];target=out/'incidence_base.cnf';cnf.to_file(target);assert digest(target)==digest(model/'instance.cnf');reports.append({'model':'incidence_base','verified':True,'cnf_sha256':digest(target),'source_sha256':digest(source)})
X=namespace['X'];pairs=[3,12,48,192];small=set(pairs+[1])
for T,x in X.items():
 if T.bit_count()<=2:cnf.append([x if T in small else -x])
for P in pairs:cnf.append([x for T,x in X.items() if T.bit_count()==3 and P&T==P])
target=out/'endpoint_incidence.cnf';cnf.to_file(target);assert digest(target)==digest(H/'endpoint_incidence_only_model/instance.cnf');reports.append({'model':'endpoint_incidence','verified':True,'cnf_sha256':digest(target)})
(out/'rebuild_verification.json').write_text(json.dumps({'all_exact_byte_rebuilds_passed':True,'models':reports},indent=2)+'\n');print(json.dumps(reports,indent=2))
