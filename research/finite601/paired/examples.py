"""Check all three sections on the same examples used by the first replay."""
from pathlib import Path
from random import Random
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import direct
from direct import closure, points, improve
from sections import gram, intersects, cell, more

def exact(fam,z):
 def val(r):return sum(z[k]*v for k,v in r.items())
 for l in range(8):
    U,G=gram(929,l)
    for i,line in enumerate(G):
        for j,entry in enumerate(line):
            assert entry==G[j][i]
            if i==j:assert val(entry)>=0,(l,i,U[i])
 # compare every pair count, including both input orientations, with the literal sum
 for x in range(3):
    for y in range(x,3):
        E=Counter()
        def rows(i,t):
            if t==1:return [A for A in fam if not i&A]
            if t==2:return [A^i for A in fam if i&A]
            return [A for A in fam if not i&A and (A|i)in fam]
        for i in points:
            L=rows(i,x);R=rows(i,y)
            for A in L:
                for B in R:E[A.bit_count(),B.bit_count(),(A&B).bit_count()]+=1
        for a in range(2 if x==2 else 3 if x==0 else 0,15):
            if x==1 and a in (1,2):continue
            for b in range(2 if y==2 else 3 if y==0 else 0,15):
                if y==1 and b in (1,2):continue
                for h in intersects(a,b,14):
                    r=cell(929,x,a,y,b,h)
                    assert val(r)==E[a,b,h],(x,a,y,b,h,val(r),E[a,b,h])
 print('ok',len(fam))

 # Compare signs with the weighted degree residuals before rescaling.
 rows_iter=iter(more(929))
 for a in range(3,15):
    for b in range(a,15):
        assert val(next(rows_iter))==0
    for kind in range(3):
        excess=0
        for i in points:
            lower={A for A in fam if not A&i}
            upper={A^i for A in fam if A&i}
            section=(lower&upper,lower-upper,upper-lower)[kind]
            excess+=(len(upper)-len(lower)+1)*sum(A.bit_count()==a for A in section)
        r=next(rows_iter)
        v=val(r)
        assert (v==0)==(excess==0) and v*excess>=0
 assert next(rows_iter,None) is None

if __name__=="__main__":
 direct.cached=list(improve(601,929))
 rng=Random(1903)
 for j in range(6):
    seeds=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
    fam=closure(seeds)
    exact(fam,direct.check(fam,j))
