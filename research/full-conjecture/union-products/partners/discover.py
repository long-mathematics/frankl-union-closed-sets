"""Optional cut search with SciPy/HiGHS. The proof uses only check.py."""
from pathlib import Path
import sys
from itertools import combinations_with_replacement
from math import gcd, log
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import F, IMAGE, count, splits, pair_images, apply_vertex, apply_pair, verify


def scores(a,t):
    m,n=len(F[a]),len(F[t])
    total=log(count(F[a],F[t]))
    return [m*total-m*((len(l)*log(count(l,F[t]))+len(r)*log(count(r,F[t])))/m
            + sum(not x&i for x in F[t])/n * (log(m)-(len(l)*log(len(l))+len(r)*log(len(r)))/m))
            for i,l,r in splits(a)]


def find(partners,a,b):
    q=np.array([scores(a,t)+([] if a==b else scores(b,t)) for t in partners])
    n=len(splits(a))+(0 if a==b else len(splits(b)))
    if not len(q):
        return [1]+[0]*(n-1)
    for i in range(n):
        if min(q[:,i]) >= -1e-12:
            return [int(j==i) for j in range(n)]
    if np.any(q.max(axis=1)<-1e-10):
        return
    q=q[np.max(abs(q),axis=1)>1e-12]
    if not len(q):
        return [1]+[0]*(n-1)
    sol=linprog([0]*n+[-1],A_ub=np.c_[-q,np.ones(len(q))],b_ub=np.zeros(len(q)),
                A_eq=[[1]*n+[0]],b_eq=[1],method="highs")
    if not sol.success or sol.fun>1e-10:
        return
    for k in range(1,81):
        w=np.rint(sol.x[:n]*k).astype(int)
        if max(w)>0 and (q@w).min()>=-1e-10:
            z=(w//gcd(*map(int,w))).tolist()
            try:
                verify(partners,a,b,z)
                return z
            except AssertionError:
                pass


def search(out):
    live=set(F)
    while True:
        size=len(live)
        for a in sorted(live):
            if a not in live or a!=min(IMAGE[a]):
                continue
            z=find(sorted(live),a,a)
            if z:
                print(a,a,*z,file=out)
                apply_vertex(live,a)
        print("individual",size,len(live),flush=True,file=sys.stderr)
        if size==len(live):
            break
    print("pairs",file=out)
    adj={a:set(live) for a in live}
    while True:
        changes=0
        for a,b in combinations_with_replacement(sorted(live),2):
            if b not in adj[a] or (a,b)!=min(pair_images(a,b)):
                continue
            z=find(sorted(adj[a]&adj[b]),a,b)
            if z:
                print(a,b,*z,file=out)
                apply_pair(adj,a,b)
                changes+=1
        print("pairs",changes,sum(map(len,adj.values())),flush=True,file=sys.stderr)
        if not changes:
            break
    assert not any(adj.values())


if __name__=='__main__':
    search(sys.stdout)
