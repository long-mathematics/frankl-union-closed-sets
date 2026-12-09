#!/usr/bin/env python3
import argparse,hashlib,json,shutil,sys
from pathlib import Path
from dual_types_binary import build
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--pair',choices=['22','23','33'],required=True);ap.add_argument('--higher-deletions',action='store_true');ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
pair={'22':[3,12],'23':[3,28],'33':[7,56]}[a.pair]
cnf,p,names=build(55,13,11,min_critical=6,min_size=3,irreducible_types=True,critical_pair=pair,require_triple=True,exact_min_size=False,exact_generators=True,minimum_pair_cuts=True,maximal_filter_cut=True,min_maximal=7,max_type_size=3,higher_deletions=a.higher_deletions)
p.update(critical_pair_shape_coverage='One of three disjoint shapes; see campaign3 structural reduction2.')
a.out.mkdir(exist_ok=False);cnf.to_file(a.out/'instance.cnf')
for name,data in [('parameters.json',p),('mapping.json',names),('build_command.json',{'argv':sys.argv,'cnf_sha256':hashlib.sha256((a.out/'instance.cnf').read_bytes()).hexdigest()})]:(a.out/name).write_text(json.dumps(data,indent=2)+'\n')
for name in ['build_g11_disjoint.py','dual_types_binary.py','binary_cardinality.py']:shutil.copyfile(H/name,a.out/name)
print(json.dumps({'pair':a.pair,'variables':cnf.nv,'clauses':len(cnf.clauses)}))
