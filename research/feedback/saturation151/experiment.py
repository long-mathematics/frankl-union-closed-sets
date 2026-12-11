"""Numerical diagnostic, not an exact certificate or actual set family."""
from __future__ import annotations
import argparse
from collections import defaultdict
import json
from math import sqrt
from pathlib import Path
import sys
import time
import numpy as np
import scipy.sparse as sp
import clarabel

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "caps"))
from base import F, S, k, gram
from exp import spec, gramdata

def solve(n, saturation=3, m=151, seconds=45, antichain=False, capweight=2,
          maxell=None, max_iter=120, save=None, exact=False, gap=1):
    if m != 151 or not 16 <= n <= 21:
        raise ValueError("This diagnostic uses the 151-member normalization and bounds")
    D = (m-1)//2
    L = m-n-2
    cap = D-n
    start = time.monotonic()
    ordinary, ranks, groups, linear, bound = spec(n,m,D,2,3,0,capweight,0)
    for b in range(3,n-3):
        ordinary.add([(S(b),1)],'new-star-zero',b,bb=0)
    if antichain:
        for b in range(3,n-1):
            ordinary.add([(S(b),1)],'new-antichain-zero',b,bb=0)
    total_inc=[(F(a),a) for a in ranks]
    second=[]
    for a in ranks:
        for b in ranks:
            for u in range(max(a,b),min(n,a+b)+1):
                if a+b-u:
                    second.append((k(a,b,u),a+b-u))
    if saturation:
        for h in range(cap):
            terms=[(v,-a) for v,a in second]
            terms += [(v,(2*h+1)*a) for v,a in total_inc]
            rhs=n*h*(h+1)-saturation*(cap-h)*(cap-h-1)
            ordinary.add(terms,'new-saturation',h,bb=rhs)
    if exact:
        s=saturation
        assert 3<=s<=n
        assert gap in (1,2)
        comps=[(S(b),n-1-b) for b in range(3,n-1)]
        ordinary.add(comps,'new-comps',bb=n-s)
        ordinary.add(total_inc+[(v,(4-gap)*a) for v,a in comps],
                     'new-tight-first-moment',bb=n*cap-gap*(n-s))
        if s==n:
            ordinary.eq(total_inc,'new-all-tight-S',bb=n*cap)
            ordinary.eq(second,'new-all-tight-Q',bb=n*cap*cap)
        else:
            ordinary.add(second+[(v,-(cap-gap+2)*a) for v,a in total_inc],
                         'new-tight-upper-Q',
                         bb=s*cap*(gap-2)-2*(cap-gap)*(n-s))
        if s==3:
            ordinary.add([(k(a,a+1,a+1),-1) for a in range(3,n-2)],
                         'new-three-tight-edges',bb=-2*n-3*gap)

    gram_blocks=[]
    for ell in range(n//2+1 if maxell is None else min(n//2,maxell)+1):
        rs,mat=gramdata(n,ranks,ell)
        if not rs:
            continue
        norms=[sqrt(gram(n,a,a,a,ell)) for a in rs]
        gram_blocks.append((rs,mat,norms))
    variables=set()
    for terms,rhs in ordinary.values():
        variables.update(v for v,a in terms)
    variables.update(v for v,a in linear)
    for mass,pop in groups:
        variables.update(v for v,a in mass+pop)
    for rs,mat,norms in gram_blocks:
        for row in mat:
            for cell in row:
                variables.update(v for v,a in cell)
    variables=sorted(variables,key=repr)
    nv=len(variables)
    index={v:i for i,v in enumerate(variables)}
    def scale(v):
        if type(v[0]) is int:
            return L if v[0]==v[1]==v[2] else L*L
        return {'w':(n+1)*L,'S':n+1,'cube':L}[v[0]]
    scales=np.array([scale(v) for v in variables],dtype=float)
    numv=nv+len(groups)
    ai=[];aj=[];av=[];rhs=[];cones=[]
    def addrow(terms,bb=0,normalize=False):
        co=defaultdict(float)
        for j,a in terms:
            co[j]+=float(a)
        if normalize:
            div=max([abs(bb),1.0]+[abs(a) for a in co.values()])
        else:
            div=1.0
        ii=len(rhs)
        for j,a in co.items():
            if a:
                ai.append(ii);aj.append(j);av.append(a/div)
        rhs.append(float(bb)/div)
    def conv(terms):
        return [(index[v],a*scales[index[v]]) for v,a in terms if a]
    for terms,bb in ordinary.values():
        addrow(conv(terms),bb,True)
    for j in range(nv):
        addrow([(j,-1)])
    terms=conv([(v,a/100.0) for v,a in linear])
    terms += [(nv+i,L*L) for i in range(len(groups))]
    addrow(terms,bound/100.0,True)
    cones.append(clarabel.NonnegativeConeT(len(rhs)))
    for i,(mass,pop) in enumerate(groups):
        addrow([(nv+i,1)])
        addrow([(j,-a/(L*L)) for j,a in conv(mass)])
        addrow([(j,-a/L) for j,a in conv(pop)])
        cones.append(clarabel.ExponentialConeT())
    for rs,mat,norms in gram_blocks:
        nn=len(rs)
        for j in range(nn):
            for i in range(j+1):
                div=norms[i]*norms[j]*L*L
                fac=1 if i==j else sqrt(2)
                addrow([(idx,-a*fac/div) for idx,a in conv(mat[i][j])])
        cones.append(clarabel.PSDTriangleConeT(nn))
    aa=sp.csc_matrix((av,(ai,aj)),shape=(len(rhs),numv))
    settings=clarabel.DefaultSettings()
    settings.verbose=False
    settings.max_iter=max_iter
    settings.max_threads=1
    settings.time_limit=seconds
    settings.tol_feas=1e-8
    settings.tol_gap_abs=1e-8
    settings.tol_gap_rel=1e-8
    solver=clarabel.DefaultSolver(sp.csc_matrix((numv,numv)),np.zeros(numv),
                                 aa,np.asarray(rhs),cones,settings)
    solution=solver.solve()
    result={'n':n,'m':m,'saturation':saturation,'exact':exact,'gap':gap,'antichain':antichain,
            'empty_weight':capweight,'status':str(solution.status),
            'iterations':solution.iterations,'solve_time':solution.solve_time,
            'elapsed':time.monotonic()-start,'primal_residual':solution.r_prim,
            'dual_residual':solution.r_dual,'variables':numv,'rows':len(rhs)}
    if solution.x:
        x=np.asarray(solution.x[:nv])*scales
        vals={v:x[index[v]] for v in variables}
        inc=sum(a*vals[v] for v,a in total_inc)
        q=sum(a*vals[v] for v,a in second)
        result.update(incidence=inc,second_moment=q,
            saturation_continuous_floor=(saturation*cap*cap+
                       (inc-saturation*cap)**2/(n-saturation)) if n>saturation else None,
            rank_counts={str(a):vals[F(a)] for a in ranks},
            mark_counts={str(a):vals.get(S(a),0) for a in range(3,n+1)})
        if save:
            Path(save).write_text(json.dumps({'result':result,
                'variables':[[list(v),float(vals[v])] for v in variables]},indent=2)+'\n')
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('n',type=int)
    p.add_argument('--saturation',type=int,default=3)
    p.add_argument('--m',type=int,default=151)
    p.add_argument('--seconds',type=int,default=45)
    p.add_argument('--empty-weight',type=int,default=2)
    p.add_argument('--antichain',action='store_true')
    p.add_argument('--maxell',type=int)
    p.add_argument('--max-iter',type=int,default=120)
    p.add_argument('--save')
    p.add_argument('--exact',action='store_true',help='exactly the specified number of tight columns, not exact arithmetic')
    p.add_argument('--gap',type=int,default=1,choices=[1,2])
    args=p.parse_args()
    print(json.dumps(solve(args.n,args.saturation,args.m,args.seconds,args.antichain,
          args.empty_weight,args.maxell,args.max_iter,args.save,args.exact,args.gap)),flush=True)
