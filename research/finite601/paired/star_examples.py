"""Check the star counts with one to three centers, including exact five-edge centers."""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import inherited
from local import local
from limits import cap
from stars import star_rows

V=(1<<15)-1
points=[1<<i for i in range(15)]

def bits(A):
    return [i for i in points if A&i]

def small(p):
    # The five bases paired in the center direction form an upper ideal
    # on the points outside the star.
    leaves=sum(points[1:p+1])
    outside=V^1^leaves
    high=[a for a in range(V+1) if a&outside==a and a.bit_count()>=7]
    tail={outside^m for m in (0,4096,8192,12288,16384)}
    result={0}|set(high)|{a|1|leaves for a in high}
    for a in tail:
        result.update(a|1|b for b in range(leaves+1) if b&leaves==b)
    return {1:leaves},result

def large(sizes):
    stars={}
    x=1
    for n in sizes:
        stars[x]=sum(x<<j for j in range(1,n+1))
        x<<=n+1
    def legal(A):
        return all(A&x or not A&L for x,L in stars.items())
    # Members of rank >=7 obeying the implications, plus a closure on low ranks.
    seeds={0,1|8192|16384,4096|8192|16384,2048|4096|8192|16384}
    low=set()
    while seeds:
        B=seeds.pop()
        if B in low or B.bit_count()>=7:continue
        assert legal(B)
        seeds.update(A|B for A in low)
        seeds.update(B|y for x,L in stars.items()if B&x for y in bits(L))
        low.add(B)
    return stars,low|{A for A in range(V+1) if A.bit_count()>=7 and legal(A)}

def test(stars,family,rows):
    z=Counter({():1})
    c2=sum(L.bit_count()==2 for L in stars.values())
    sel={x:L&-L for x,L in stars.items()}
    n=len(family)
    deficit=15*(n-1)-2*sum(A.bit_count() for A in family)
    assert {x for x in points if V^x not in family}==stars.keys()
    for j in (12,13):
        z[local((15,j),0,0,0)]=Fraction(sum(14-L.bit_count()==j for L in stars.values()),15)
    for a,v in Counter(A.bit_count() for A in family).items():
        if 3<=a<=14:z[a,]=Fraction(v,comb(15,a))
    for x,L in stars.items():
        assert sum(not A&x for A in family)>=301
        for y in bits(L):
            assert all((not A&y or A&x) and (not A&x or (A|y) in family) for A in family)
    edges={i:sum(not A&i and A|i in family for A in family)for i in points}
    assert min(edges.values())>=5
    for A in family-{0}:
        a=A.bit_count()
        d=sum(not A&i and A|i in family for i in points)
        t=sum(bool(A&i) and A^i in family for i in points)
        u=sum(not A&x and A|x in family for x in stars)
        h=sum(bool(A&x) for x in stars)
        v=sum(bool(A&y) and A^y in family for y in sel.values())
        s=sum(bool(A&x) and not A&y for x,y in sel.items())
        den=3*comb(15,a)
        for mark,val in ((310,3),(312,u),(313,h),(314,v),(315,s)):
            z[mark,a,d,t]+=Fraction(val,den)
        if a<=6:
            assert t<= (cap(a-1,a) if a>3 else 0)
    # The two inequalities invoking strict failure can only be checked as identities.
    values=[sum(z[k]*w for k,w in row.items())for row in rows]
    def normalize(i,num):
        # Recover the divisor from a known nonzero rank coefficient.
        return num * Fraction(rows[i][7,],-comb(15,7))
    assert values[0]==normalize(0,2*sum(edges[y]for y in sel.values())+20*c2-deficit)
    assert values[2]==normalize(2,10*len(stars)+30*c2-deficit)
    assert all(v<=0 for i,v in enumerate(values) if i not in (0,2))
    print(len(family),"members, center edges",*[edges[x]for x in stars],"PASS")

if __name__=="__main__":
    rows=list(star_rows())
    assert len(rows)==166
    for n in (1,2):test(*small(n),rows)
    for L in ((1,),(2,),(1,1),(2,1),(2,2),(1,1,1),(1,2,2),(2,2,2)):
        test(*large(L),rows)
