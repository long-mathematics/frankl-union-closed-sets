"""D4 on at most 16 points. Uses the general lower bound in verify_sharp.py."""
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Run this script without -O or -OO.")

T = (7,11,52,224)
W = (630,630,819,420,502,672,336,336)
G = {0}
for t in T:
    G |= {x|t for x in G}
assert 255 in G and sum(W)==4345
C = [sum(v for i,v in enumerate(W) if a>>i&1)-2171 for a in range(256)]

def case(layer, slope, bonus):
    data = json.loads(Path(__file__).with_name('D4-'+layer+'.json').read_text())
    den, mu = data['den'],data['mu']
    assert type(den)==int and den>0 and mu==slope
    if layer=='base':
        yes = G
        no = {a for a in range(256) if a.bit_count() in (1,2)}
    else:
        yes = {255}
        no = {a for a in range(256) if a.bit_count()<=int(layer)}
    assert not yes & no
    R = [den*(2*v-mu) for v in C]
    for m,*row in data['rows']:
        assert type(m)==int and m>0
        assert all(type(a)==int and 0<=a<256 for a in row)
        if len(row)==2:
            x,z=row
            assert any(x|g==z for g in G)
            R[x]+=m
            R[z]-=m
        else:
            x,y,b,z=row
            assert x!=y and x|y==b
            assert all(any(a|g==z for g in G) for a in (x,y))
            R[x]+=m
            R[y]+=m
            R[b]-=m
            R[z]-=m
    value=sum(v if a in yes else min(0,v) for a,v in enumerate(R) if a not in no)
    assert value==data['bonus'] and value>=den*bonus
    print(layer,'2D -',mu,'times size >=',value,'/',den,'rows',len(data['rows']))

if __name__=='__main__':
    case('base',24,14328)
    case('1',21,0)
    case('0',18,0)
    # For each fixed local trace, pure nonempty exterior sets where it
    # occurs form a union-closed family on at most eight points. If a3=4,
    # the four triples span all eight points and hence force a8=1.
    # An absent five-set contains at most one present four-set.
    assert max(9*a3+3*(a4-a5)-21*int(a3==4)
               for a3 in range(5) for a4 in range(71) for a5 in range(57)
               if 4*a4<=56+4*a5)==69
    lower=14328-3*256-69*256
    assert lower>-4345
    print("PASS minimum contradiction gap",lower+4345)
