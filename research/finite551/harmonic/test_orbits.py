"""Check the conditional quadratic expression against explicit subsets."""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path[:0]=[str(folder),str(folder.parent/"middle"),str(folder.parent/"predecessors")]
from test_counts import family
from limits import var
from shapes import models
from harmonic import harmonics,data
from cube import cubes
from psdm import gram

def sample(label):
    F=family(label)
    D=list(models())[label][0]
    masks=[((1<<d)-1)<<sum(D[:i])for i,d in enumerate(D)]
    def key(A):
        s=[(A&m).bit_count()for m in masks]
        if label<4:s[:-1]=sorted(s[:-1])
        else:s[1:3]=sorted(s[1:3])
        return (380,label,*s)
    p=Counter({():1})
    den=Counter(key(A)for A in range(32768))
    for k,c in Counter(key(A)for A in F).items():p[k]=Fraction(c,den[k])
    pairs=Counter()
    for A in F:
        a=A.bit_count()
        for B in F:
            b=B.bit_count()
            if 3<=a<=b<=14:pairs[a,b,(A&B).bit_count()]+=1
    for (a,b,h),c in pairs.items():
        p[var(a,b,h,15)]=Fraction(c,comb(15,a)*comb(a,h)*comb(15-a,b-h))
    if label==3:
        assert all(sum(p[k]*v for k,v in row.items())<=0 for row in cubes())
    # Use whole orbits, including absent members, with a small support for direct pairing.
    keep={}
    for a in range(3,15):
        values=sorted((v,k)for k,v in den.items()if sum(k[2:])==a)
        for j,(v,k) in enumerate(values[:2]):
            if v<=180:keep[k]=(a+3*j)%9-4
    Y=[[keep.get(k,0)for k in keys]for _,keys,_,_ in data()]
    w=[(7*a+2)%13-6 for a in range(16)]
    z={A:w[A.bit_count()]*(A in F)-keep.get(key(A),0)for A in range(32768)if 3<=A.bit_count()<=14}
    support=[(A,A.bit_count(),v)for A,v in z.items()if v]
    prod=Counter()
    for A,a,v in support:
        for B,b,u in support:
            prod[a,b,(A|B).bit_count()]+=u*v
    margins=[]
    for l,r in enumerate(harmonics([(l,w,Y)for l in range(1,8)]),1):
        value=sum(c*gram(a,b,j,l)for (a,b,j),c in prod.items())
        assert value>=0 and value==-sum(p[k]*v for k,v in r.items())
        margins.append(value)
    print('Layer',label,'members',len(F),'test support',len(support),'forms',*margins)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for label in range(6):sample(label)
