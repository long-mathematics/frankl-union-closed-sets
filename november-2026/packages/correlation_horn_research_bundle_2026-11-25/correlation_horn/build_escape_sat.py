#!/usr/bin/env python3
"""Find a failure of one-step conditional-to-global abundance, x=0.

Variables f_A indicate distinct members, including empty and full. Every
union is enforced. Failure means x is strictly rare and every other y is
either strictly rare globally or strictly rare conditional on x absent.
All comparisons are signed cardinalities converted to ordinary literals.
"""
import argparse, hashlib, json
from pathlib import Path
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool

def build(n, pinned=None, union_closure=True, ordered=False):
    N=1<<n; pool=IDPool(); f=[pool.id(('member',a)) for a in range(N)]
    cnf=CNF();cnf.append([f[0]]);cnf.append([f[-1]])
    for a in range(N):
        for b in range(a+1,N):
            u=a|b
            if union_closure and u!=a and u!=b:cnf.append([-f[a],-f[b],f[u]])
    def rare(y,section_x=None,gate=None):
        section=[a for a in range(N) if section_x is None or not(a>>section_x&1)]
        literals=[f[a] if a>>y&1 else -f[a] for a in section]
        bound=sum(not(a>>y&1) for a in section)-1
        enc=CardEnc.atmost(literals,bound=bound,vpool=pool,encoding=EncType.seqcounter)
        for c in enc.clauses:cnf.append(([-gate] if gate is not None else [])+c)
    rare(0)
    for y in range(1,n):
        g=pool.id(('globally_rare',y));rare(y,gate=g);rare(y,section_x=0,gate=-g)
    if ordered:
        for y in range(1,n-1):
            z=y+1
            left=[f[a] for a in range(N) if (a>>y&1) and not(a>>z&1)]
            right=[f[a] for a in range(N) if (a>>z&1) and not(a>>y&1)]
            enc=CardEnc.atmost(left+[-v for v in right],bound=len(right),vpool=pool,encoding=EncType.seqcounter)
            cnf.extend(enc.clauses)
    if pinned is not None:
        for a in range(N):cnf.append([f[a] if a in pinned else -f[a]])
    return cnf,{'n':n,'members':f,'candidate':'one_step_escape_to_abundant','distinguished_coordinate':0,'other_coordinate_degrees_ordered':ordered}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('n',type=int);p.add_argument('out',type=Path);p.add_argument('--ordered',action='store_true')
    a=p.parse_args();a.out.mkdir(exist_ok=False)
    cnf,meta=build(a.n,ordered=a.ordered);cnf.to_file(a.out/'instance.cnf')
    meta.update(variables=cnf.nv,clauses=len(cnf.clauses),sha256=hashlib.sha256((a.out/'instance.cnf').read_bytes()).hexdigest())
    (a.out/'mapping.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(json.dumps({k:v for k,v in meta.items() if k!='members'}))
