#!/usr/bin/env python3
"""Compare the SAT arithmetic with direct counts on every pinned 4-label
family containing empty and full, including non-closed positive cases.
Uses Minisat22, independently of the native CaDiCaL certificate run.
"""
import argparse,json
from pathlib import Path
from pysat.solvers import Minisat22
from build_escape_sat import build

H=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--ordered',action='store_true');args=p.parse_args()
cnf,meta=build(4,union_closure=False,ordered=args.ordered);f=meta['members'];checked=positive=0
with Minisat22(bootstrap_with=cnf.clauses) as solver:
    for mask in range(1<<14):
        F={0,15}|{a for a in range(1,15) if mask>>(a-1)&1}
        M=len(F);d=[sum(a>>i&1 for a in F) for i in range(4)]
        G=[a for a in F if not(a&1)]
        expected=2*d[0]<M and all(2*d[y]<M or 2*sum(a>>y&1 for a in G)<len(G) for y in range(1,4))
        if args.ordered:expected=expected and d[1]<=d[2]<=d[3]
        actual=solver.solve(assumptions=[f[a] if a in F else -f[a] for a in range(16)])
        assert actual==expected,(F,actual,expected)
        checked+=1;positive+=actual
report={'passed':True,'pinned_families':checked,'arithmetic_positive_cases':positive,'solver':'Minisat22',
        'ordered':args.ordered,
        'scope':'Exhaustive arithmetic encoding check, with closure disabled to include positive cases.'}
(H/('ordered_encoding_validation.json' if args.ordered else 'encoding_validation.json')).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
