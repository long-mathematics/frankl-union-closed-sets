#!/usr/bin/env python3
"""Add proved avoiding-section and coordinate-projection cuts to frozen full55."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'round4/full55_solver'))
from block_sat import build, neg

def strengthen(cnf,p,names,section=True,edges=False,maximal_band=False,residual_min4=False):
    pool=IDPool(start_from=cnf.nv+1)
    counts={}
    def add(*lits):
        values=[]
        for v in lits:
            if isinstance(v,bool):
                if v:return
            elif v not in values:
                if -v in values:return
                values.append(v)
        cnf.append(values)
    def card(lits,k,gate=None):
        variables=[]
        for v in lits:
            if isinstance(v,bool):k-=int(v)
            else:variables.append(v)
        if k<=0:return
        if k>len(variables):add(*([] if gate is None else [-gate]));return
        for clause in CardEnc.atleast(variables,bound=k,vpool=pool,encoding=EncType.seqcounter).clauses:
            add(*([] if gate is None else [-gate]),*clause)
    w=p['ordinary_coordinates']
    if section:
        assert p['m']==55 and p['n']==13
        start=len(cnf.clauses)
        for i in range(w):
            card([row[i] for b in ['S','T'] for row in names['rows'][b]],14)
        counts['isolated_x_avoiding_section_cap14']=len(cnf.clauses)-start
    if edges:
        start=len(cnf.clauses)
        flat=[row+[bool(bits&1),bool(bits&2)] for b,bits in [('L',0),('R',2),('S',1),('T',3)] for row in names['rows'][b]]
        # Each witness selects one unordered pair differing exactly at v.
        # One-way implications suffice since the lower bound is existential.
        for v in range(w+2):
            choices=[]
            for i,left in enumerate(flat):
                for right in flat[i+1:]:
                    if any(isinstance(a,bool) and isinstance(b,bool) and ((a==b)==(u==v))
                           for u,(a,b) in enumerate(zip(left,right))):continue
                    witness=pool.id();choices.append(witness)
                    for u,(a,b) in enumerate(zip(left,right)):
                        if u==v:
                            add(-witness,a,b);add(-witness,neg(a),neg(b))
                        else:
                            add(-witness,neg(a),b);add(-witness,a,neg(b))
            card(choices,3)
        counts['three_internal_edges_per_coordinate']=len(cnf.clauses)-start
    if maximal_band:
        assert p['m']==55 and p['n']==13
        start=len(cnf.clauses)
        for i in range(w):
            dominators=[]
            for blocks in [['S','T'],['R','T']]:
                terms=[row[i] for b in blocks for row in names['rows'][b]]
                d=pool.id();dominators.append(d)
                for lit in terms:add(-d,lit)
                add(d,*[neg(lit) for lit in terms])
            dominators += [v for (a,b),v in names['order'].items() if a==i]
            dominated=pool.id()
            for lit in dominators:add(-lit,dominated)
            add(-dominated,*dominators)
            column=[row[i] for rows in names['rows'].values() for row in rows]
            card(column,31,gate=dominated)
            card([neg(lit) for lit in column],25,gate=-dominated)
        counts['exact_full_undominated_frequency_band']=len(cnf.clauses)-start
    if residual_min4:
        assert p['m']==55 and p['n']==13
        start=len(cnf.clauses)
        card([neg(lit) for lit in names['rows']['L'][-1]],2)
        counts['unique_common_residual_member_size_atleast4']=len(cnf.clauses)-start
    p['additional_cut_clause_groups']=counts
    p['isolated_x_avoiding_section']=section
    p['minimum_internal_edges']=3 if edges else None
    p['full_undominated_frequency_band']=maximal_band
    p['unique_common_residual_member_minimum_size']=4 if residual_min4 else 3
    p['variables']=cnf.nv;p['clauses']=len(cnf.clauses)
    return cnf,p,names

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--edges',action='store_true')
    ap.add_argument('--maximal-band',action='store_true')
    ap.add_argument('--residual-min4',action='store_true')
    ap.add_argument('--no-section',action='store_true')
    ap.add_argument('--no-band',action='store_true')
    a=ap.parse_args();a.out.mkdir(exist_ok=False)
    cnf,p,names=build(frequency_band=not a.no_band)
    cnf,p,names=strengthen(cnf,p,names,section=not a.no_section,edges=a.edges,maximal_band=a.maximal_band,residual_min4=a.residual_min4)
    cnf.to_file(a.out/'instance.cnf')
    p['cnf_sha256']=hashlib.sha256((a.out/'instance.cnf').read_bytes()).hexdigest()
    (a.out/'parameters.json').write_text(json.dumps(p,indent=2)+'\n')
    mapping={'rows':names['rows'],'order':{f'{i},{j}':v for (i,j),v in names['order'].items()}}
    (a.out/'mapping.json').write_text(json.dumps(mapping,indent=2)+'\n')
    print(json.dumps(p,indent=2))
if __name__=='__main__':main()
