"""Evaluate every coupling identity on two explicit union-closed examples."""
import sys
from pathlib import Path
from fractions import Fraction
from collections import Counter
from math import comb
import gzip,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from check import links,sigpair,shape4

def test():
    with gzip.open(root/'lean.gz','rt')as stream:
        anchors,_=json.load(stream)
    M=range(32768)
    count=Counter(map(shape4,M))
    # Count the denominator from the multinomial numbers of labelled pairs.
    def denom(key):
        from math import factorial
        # If the swap belongs to a distinct orbit we will count the
        # numerator in just the displayed ordered orbit as well.
        parts=key[1:]
        w=24
        for v in Counter(parts[:4]).values():w//=factorial(v)
        for a,b,h in parts:
            w*=comb(3,a)*comb(a,h)*comb(3-a,b-h)
        return w
    def order(a,b):
        c=[]
        for j in range(5):
            s=a&(7<<(3*j))
            t=b&(7<<(3*j))
            c.append((s.bit_count(),t.bit_count(),(s&t).bit_count()))
        return (9,*sorted(c[:4]),c[4])
    # Canonical ordered keys for a joint variable can put the anchor second.
    tests=list(links(anchors))
    for extra in [[5633, 1888, 2259, 8388, 20673, 26241, 216], [6402, 1116, 12740, 28736, 22538, 25889, 16901, 1305]]:
        F={0,32767}
        for a in [7,56,448,3584]+extra:
            F|={a|b for b in F}
        assert {x for x in F if x.bit_count()<=3}=={0,7,56,448,3584}
        assert all(x|y in F for x in F for y in F)
        X=Counter(shape4(x)for x in F)
        Q=Counter()
        J=Counter()
        for x in F:
            for y in F:
                a=x.bit_count();b=y.bit_count();h=(x&y).bit_count()
                if a<=6:J[a,b,h]+=1
                if a in (4,5,6) or b in (4,5,6):
                    k=order(x,y)
                    assert sigpair(x,y)==min(k,order(y,x))
                    Q[k]+=1
        v={():Fraction(1)}
        for k in {z for r in tests for z in r}:
            if not k:continue
            if k[0]==99:
                a,b,h=(0,k[1],0) if len(k)==2 else k[1:]
                v[k]=Fraction(J[a,b,h],comb(15,a)*comb(a,h)*comb(15-a,b-h))
            elif k[0]==9:
                v[k]=Fraction(Q[k],denom(k))
            else:
                v[k]=Fraction(X[k],count[k])
        assert all(sum(z*v[k]for k,z in row.items())==0 for row in tests)
        print('Audit family size',len(F),'coupling rows',len(tests),'exact')
if __name__=='__main__':test()
