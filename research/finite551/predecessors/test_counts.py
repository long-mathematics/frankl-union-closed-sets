"""Direct tests on union-closed families which need not be strict failures."""
from fractions import Fraction
from collections import Counter
from math import comb,prod
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"middle"))
from shapes import models,shape_rows
from flagged import newrows
from limits import var,cap
def family(label):
    V=32767
    pure=[[],[7],[7,56],[7,56,448],[7,25],[7,11]][label]
    F={0}
    for A in pure+[15,5664,21124,30081,20574,4797,22063,16670,19533,6294,15942,25971,24293]:
        F.update([x|A for x in F])
    F.update(V^(1<<i)for i in range(15))
    assert V in F and sorted(A for A in F if 0<A.bit_count()<=3)==pure
    return F
def replay(label):
    F=family(label)
    V=32767
    blocks=list(models())[label][0]
    masks=[((1<<d)-1)<<sum(blocks[:i])for i,d in enumerate(blocks)]
    p=Counter({():1})
    def key(A):
        s=[(A&mask).bit_count()for mask in masks]
        if label<4:s[:-1]=sorted(s[:-1])
        else:s[1:3]=sorted(s[1:3])
        return (380,label,*s)
    den=Counter(key(A)for A in range(32768))
    for k,n in Counter(key(A)for A in F).items():p[k]=Fraction(n,den[k])
    size=Counter(A.bit_count()for A in F)
    for j in range(3,15):p[(j,)]=Fraction(size[j],comb(15,j))
    def degree(A,inside):
        return sum((A^(1<<i))in F for i in range(15)if ((A>>i)&1)==inside)
    counts=Counter()
    for A in F:
        a=A.bit_count()
        if a in (0,15):continue
        t=degree(A,1);d=degree(A,0)
        assert t<=(cap(a-1,a) if a>3 else 0)
        counts[(301,(15,),a,1,d)]+=1
        if a>=4:counts[(310,a,d,t)]+=1
        for B in F:
            b=B.bit_count();h=(A&B).bit_count()
            if a==3 and 3<=b<=14 and A!=B:counts[var(3,b,h,15)]+=1
            if a>3 and 3<=b<=14 and A!=B:counts[(321,a,b,h,t)]+=1
    for k,n in counts.items():
        if k[0]==301:v=comb(15,k[2])
        elif k[0]==310:v=comb(15,k[1])
        else:
            a,b,h=k[:3] if k[0]==3 else k[1:4]
            v=comb(15,a)*comb(a,h)*comb(15-a,b-h)
        p[k]=Fraction(n,v)
    def val(row):return sum(p[k]*v for k,v in row.items())
    def pluspart(rows):return sorted(x for r in rows if (x:=val(r))>0)
    # Compare every positive residual to the predicted exceptions for this family.
    deficit=165-10*size[14]+sum(2*A.bit_count()-15 for A in F)
    degrees=[d+sum(2*(A&mask).bit_count()-d for A in F)for mask,d in zip(masks,blocks)]
    exchange=list(range(label)) if label<4 else [1,2]
    if exchange:
        mean=Fraction(sum(degrees[i]for i in exchange),len(exchange))
        for i in exchange:degrees[i]=mean
    expected=sorted(x for x in degrees+[deficit] if x>0)
    assert pluspart(shape_rows(len(F),len(F)))==expected
    pred=Counter((A.bit_count(),degree(A,1))for A in F if 4<=A.bit_count()<=14)
    want=sorted(Fraction(n*deficit,comb(15,a))for (a,t),n in pred.items()if deficit>0)
    assert pluspart(newrows())==want
    print('Layer',label,'members',len(F),'predecessor classes',len(pred))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for i in range(6):replay(i)
