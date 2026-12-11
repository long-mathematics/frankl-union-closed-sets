"""Exact replay for rank inequalities in principal filters."""
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
import json
import interval

def make(data):
    lo,hi,compressed,b=data['lo'],data['hi'],data['c'],data['b']
    assert 1<=lo<hi<=32768 and compressed in (0,1) and b in (5,6)
    rows=interval.make(lo,hi,data['en'],data['gr'],compressed)
    rows.append(({interval.P(3):1,interval.Q(3):1},5 if compressed and hi<=213 else 7))
    if b>=6:
        rows.append(({p(a):-1 for p in (interval.P,interval.Q) for a in range(3,6)},-30 if compressed else -21))
    def add(terms):
        line=defaultdict(int)
        for v,c in terms:line[v]+=c
        rows.append((dict(line),0))
    assert data['extra']==1
    for a in interval.A:
        D=15-a
        def count(h,c):
            return [(v,c)for v in (([interval.Y(a,a+h,a+h)]if a+h in interval.A else [])+[interval.W(a,a+h,a+h)])]
        # g_h >= choose(g_1,h), and each affine segment between successive
        # integer values is a global lower support for this convex sequence.
        for j in range(1,min(12,D)):
            for h in range(2,min(j+1,D)+1):
                add(count(1,comb(j,h-1))+count(h,-1)+[(interval.f(a),comb(j,h)-j*comb(j,h-1))])
        # Every missing (j+1)-set contains at most one member of rank j.
        for j in range(1,D-1):
            add(count(j,D-j)+count(j+1,-j)+[(interval.f(a),-comb(D,j+1))])
        if 3<=D<=6:
            for row in interval.read(f'h{D}'):
                add([(v,w*c) for j,w in enumerate(row,1) for v,c in count(j,1)])
    return rows

def replay(file):
    data=json.loads(Path(file).read_text())
    rows=make(data)
    coefficients=defaultdict(Fraction);rhs=Fraction()
    den=data['den']
    assert type(den)is int and den>0
    for i,w in data['prices']:
        assert type(i)is type(w)is int and 0<=i<len(rows) and w>0
        row,b=rows[i];rhs+=w*b
        for v,c in row.items():coefficients[v]+=w*c
    if not data.get('infeasible',False):
        for p in interval.P,interval.Q:
            for a in range(3,data['b']+1):coefficients[p(a)]+=den
    score=((data['hi']+15)*sum(min(0,v) for k,v in coefficients.items()if k!='y')-rhs)/den
    assert score==Fraction(data['score']),file
    print(Path(file).name,'bound',float(score),flush=True)
    return data,score

if __name__=='__main__':
    root=Path(__file__).parent
    allcert=[replay(p)for p in sorted((root/'certificates').glob('*.json'))]
    for compressed,b,target,first in [(0,5,27,1),(1,5,33,1),(0,6,39,1),(1,6,59,126)]:
        segments=[(d['lo'],d['hi'])for d,s in allcert if d['c']==compressed and (d['b']==b and s>target-1 or d.get('infeasible',False) and s>0)]
        for L in range(first,32769):
            assert any(lo<=L<=hi for lo,hi in segments),(compressed,b,L)
        print('Coverage passed',compressed,'K',b,'>=',target)
