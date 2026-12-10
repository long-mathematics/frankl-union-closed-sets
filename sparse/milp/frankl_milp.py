#!/usr/bin/env python3
"""Generate and independently check a fixed-profile union-closed family MILP.

Python 3.10+ standard library.  See README.md for proofs and examples.
All arrays use integer-mask order, low bit first.  An instance is a JSON file.
"""
import argparse
from dataclasses import dataclass
from itertools import combinations
import json
import math
from pathlib import Path
import re
import sys
from xml.etree import ElementTree

@dataclass(frozen=True)
class Instance:
    n: int
    m: int
    P: list
    degree_cap: int | None = None
    minimal: bool = False
    greedy: bool = False
    symmetry: str = 'profile'
    cut_depth: int = 1
    height: int | None = None

    def __post_init__(self):
        if type(self.n) != int or type(self.m) != int or self.n < 1 or not 1 <= self.m <= 2**self.n:
            raise ValueError('need n >= 1 and 1 <= m <= 2**n')
        if not isinstance(self.P, list) or not self.P or any(type(v)!=int or v<0 for v in self.P):
            raise ValueError('P must be a nonempty list of nonnegative integers')
        if len(self.P) != 1 << self.l or self.l > self.n:
            raise ValueError('len(P) must be a power of two between 1 and 2**n')
        if sum(self.P) != self.m-self.n-1:
            raise ValueError('residual profile must sum to m-n-1')
        if type(self.cap)!=int or not 0 <= self.cap < self.m:
            raise ValueError('need an integer degree cap in [0,m)')
        if self.symmetry not in ('off','degree','profile'):
            raise ValueError('symmetry must be off, degree, or profile')
        if type(self.cut_depth)!=int or not 0<=self.cut_depth<=self.n:
            raise ValueError('cut_depth must be an integer in [0,n]')
        if self.height is not None and (type(self.height)!=int or not 0<=self.height<=self.n):
            raise ValueError('height must be an integer in [0,n]')
        if not all(type(b)==bool for b in (self.minimal,self.greedy)):
            raise ValueError('minimal and greedy must be JSON booleans')
        if self.minimal and (self.n < 3 or self.m%2!=1 or self.degree_cap is not None):
            raise ValueError('minimal requires n >= 3, odd m, and the default cap')

    @property
    def cap(self):
        return (self.m-1)//2 if self.degree_cap is None else self.degree_cap

    @property
    def l(self):
        return len(self.P).bit_length()-1

    @property
    def totals(self):
        T=self.P.copy()
        T[-1]+=self.n+1-self.l
        for i in range(self.l):
            T[(len(T)-1) ^ (1<<i)]+=1
        return T

def bits(a):
    while a:
        b=a & -a
        yield b
        a-=b

def x(a):
    return f'x_{a}'

def z(a,b):
    return f'z_{a}_{b}'

def binaries(I):
    U=(1<<I.n)-1
    for a in range(U+1):
        yield x(a)
    if I.symmetry=='profile':
        for i in range(I.l,I.n-1):
            for h in range(len(I.P)):
                yield f'g_{i}_{h}'
    if I.minimal:
        for b in bits(U):
            yield f'c_{b}'
            for d in bits(U^b):
                yield f'w_{b}_{d}'

def constraints(I):
    """Yield a label, signed integer terms, relation and integer right side.

    Continuous variables use the LP default nonnegative lower bound.
    Every z is bounded above by 1 in the Bounds section.
    """
    U=(1<<I.n)-1
    masks=range(U+1)
    C=len(I.P)
    def sets(S):
        return [(1,x(a)) for a in S]
    yield 'top', [(1,x(U))], '=', 1
    for p,num in enumerate(I.totals):
        yield f'profile_{p}',sets(range(p,U+1,C)),'=',num
    if I.height is not None:
        # Accumulate selected nonempty rows along each saturated Boolean chain.
        yield 'height_empty',[(1,'d_0')],'=',0
        for a in range(1,U+1):
            for b in bits(a):
                yield f'height_{a}_{b}',[(1,f'd_{a}'),(-1,f'd_{a^b}'),(-1,x(a))],'>=',0
        yield 'height_top',[(1,f'd_{U}')],'<=',I.height
    if I.cap*2<I.m:
        for a in masks:
            if 1<=a.bit_count()<=2:
                yield f'small_{a}',[(1,x(a))],'=',0
    for b in bits(U):
        yield f'degree_{b}',sets(a for a in masks if a&b),'<=',I.cap
    # Selecting i but omitting j witnesses that j does not dominate i.
    for b,d in combinations(bits(U),2):
        if b>=C:
            yield f'sep_{b}_{d}',sets(a for a in masks if bool(a&b)!=bool(a&d)),'>=',1
        else:
            yield f'und_{b}_{d}',sets(a for a in masks if a&b and not a&d),'>=',1
            if d<C:
                yield f'und_{d}_{b}',sets(a for a in masks if a&d and not a&b),'>=',1
    if I.symmetry!='off':
        for i in range(I.l,I.n-1):
            b,d=1<<i,2<<i
            last=C if I.symmetry=='profile' else 0
            for h in range(last+1):
                rows=masks if h==0 else range(h-1,U+1,C)
                v=[(1 if a&b else -1,x(a)) for a in rows if bool(a&b)!=bool(a&d)]
                if h>0:
                    v.append((I.m+1,f'g_{i}_{h-1}'))
                if h<last:
                    v.append((-1,f'g_{i}_{h}'))
                yield f'order_{i}_{h}',v,'>=',0
    if I.greedy:
        for i in range(I.l):
            b=1<<i
            rows=[a for a in masks if not a&(b-1)]
            if i==0:
                yield 'first',sets(a for a in rows if a&b),'=',I.cap
            else:
                yield f'half_{i}',[(1 if a&b else -1,x(a)) for a in rows],'>=',0
            for d in bits(U^(2*b-1)):
                v=[(1 if a&b else -1,x(a)) for a in rows if bool(a&b)!=bool(a&d)]
                yield f'greedy_{b}_{d}',v,'>=',0
    # A nonempty missing C must miss some bit in the union of its selected subsets.
    for a in range(1,U+1):
        bs=list(bits(a))
        for b in bs:
            yield f'init_{a}_{b}',[(1,z(a,b)),(-1,x(a))],'>=',0
            for d in bs:
                if d!=b:
                    yield f'up_{a}_{b}_{d}',[(1,z(a,b)),(-1,z(a^d,b))],'>=',0
        if I.cut_depth==0:
            yield f'closure_{a}',[(1,z(a,b)) for b in bs]+[(-1,x(a))],'<=',len(bs)-1
        else:
            # Split one unit of mass over missing witnesses if a is absent.
            yield f'closure_{a}',[(1,f'p_{a}_{b}') for b in bs]+[(1,x(a))],'=',1
            for b in bs:
                yield f'miss_{a}_{b}',[(1,z(a,b)),(1,f'p_{a}_{b}')],'<=',1
            for depth in range(1,min(I.cut_depth,len(bs))+1):
                for omitted in combinations(bs,depth):
                    d=sum(omitted)
                    v=[(1,x(a^d)),(-1,x(a))]+[(-1,f'p_{a}_{b}') for b in omitted]
                    yield f'cut_{a}_{d}',v,'<=',0
    if I.minimal:
        # s_b_A is the unique principal row avoiding b. e_A selects residual rows.
        # No integrality declarations are required for s, e or the edge variables u,v.
        for b in bits(U):
            rows=[a for a in masks if not a&b]
            yield f'one_{b}',[(1,f's_{b}_{a}') for a in rows],'=',1
            for d in bits(U^b):
                v=[(1,f's_{b}_{a}') for a in rows if a&d]+[(-1,z(U^b,d))]
                yield f'max_{b}_{d}',v,'>=',0
        for a in masks:
            v=[(1,f'e_{a}'),(-1,x(a))]+[(1,f's_{b}_{a}') for b in bits(U^a)]
            yield f'residual_{a}',v,'=',-int(a==U)
        for b in bits(U):
            rows=[a for a in masks if not a&b]
            for a in rows:
                # u counts every full edge exactly. v may undercount residual
                # edges because only lower bounds on their total are needed.
                u=f'u_{b}_{a}'
                yield f'both_{b}_{a}',[(1,u),(-1,x(a)),(-1,x(a+b))],'>=',-1
                for h in (a,a+b):
                    yield f'full_inc_{b}_{a}_{h}',[(1,u),(-1,x(h))],'<=',0
                    yield f'inc_{b}_{a}_{h}',[(1,f'v_{b}_{a}'),(-1,f'e_{h}')],'<=',0
            yield f'edge_{b}',[(1,f'v_{b}_{a}') for a in rows],'>=',1
            full=[(1,f'u_{b}_{a}') for a in rows]
            yield f'three_edges_{b}',full,'>=',3
            yield f'edge_ratio_{b}',full+[(-2,f'v_{b}_{a}') for a in rows],'<=',1
            yield f'critical_{b}',sets(a for a in masks if a&b)+[(-I.cap,f'c_{b}')],'>=',0
            yield f'choose_{b}',[(1,f'w_{b}_{d}') for d in bits(U^b)],'=',1
            for d in bits(U^b):
                v=[(1 if a&d else -1,x(a)) for a in rows]+[(-I.m,f'w_{b}_{d}')]
                yield f'avoid_{b}_{d}',v,'>=',-I.m
        yield 'three_critical',[(1,f'c_{b}') for b in bits(U)],'>=',3

def write_lp(I,path):
    """Stream a short-line CPLEX LP file without a modeling package."""
    rows=nb=nc=0
    with Path(path).open('w',encoding='ascii') as f:
        f.write('Minimize\n obj: x_'+str((1<<I.n)-1)+'\nSubject To\n')
        for name,terms,op,rhs in constraints(I):
            line=' '+name+':'
            for c,var in terms:
                tok=(' + ' if c>0 else ' - ')+('' if abs(c)==1 else str(abs(c))+' ')+var
                if len(line)+len(tok)>190:
                    f.write(line+'\n')
                    line=' '
                line+=tok
            f.write(f'{line} {op} {rhs}\n')
            rows+=1
        f.write('Bounds\n')
        for a in range(1,1<<I.n):
            for b in bits(a):
                f.write(f' 0 <= {z(a,b)} <= 1\n')
                nc+=1
        if I.cut_depth:
            nc+=I.n*(1<<(I.n-1))
        if I.minimal:
            nc+=(3*I.n+2)*(1<<(I.n-1))  # arrays s,u,v plus one e per mask
        if I.height is not None:
            nc+=1<<I.n
        f.write('Binary\n')
        for var in binaries(I):
            f.write(' '+var+'\n')
            nb+=1
        f.write('End\n')
    return {'rows':rows,'binary':nb,'continuous':nc,'bytes':Path(path).stat().st_size}

def solution_masks(path):
    """Read plain x_A value lines, CPLEX XML, or JSON containing integer masks."""
    raw=Path(path).read_text(encoding='utf-8-sig').strip()
    if raw.startswith(('[','{')):
        obj=json.loads(raw)
        return obj if isinstance(obj,list) else obj['masks']
    if raw.startswith('<'):
        records=((node.get('name',''),node.get('value')) for node in ElementTree.fromstring(raw).iter()
                 if node.tag.rsplit('}',1)[-1]=='variable')
    else:
        records=[]
        for line in raw.splitlines():
            fields=line.strip().split()
            if fields and fields[0].startswith('x_'):
                if len(fields)<2:
                    raise ValueError('missing value for '+fields[0])
                records.append((fields[0],fields[1]))
    vals={}
    for name,val in records:
        if not re.fullmatch(r'x_[0-9]+',name):
            continue
        a=int(name[2:])
        y=float(val)
        if not math.isfinite(y) or min(abs(y),abs(y-1))>1e-6:
            raise ValueError('nonbinary value for '+name)
        if a in vals:
            raise ValueError('duplicate variable '+name)
        vals[a]=round(y)
    if not vals:
        raise ValueError('no x_A values recognized')
    return sorted(a for a,y in vals.items() if y)

def nonempty_height(masks):
    """Maximum number of nonempty selected sets in a strict inclusion chain."""
    lengths={}
    for a in sorted(set(masks)-{0}):
        # Every proper submask is smaller as an integer.
        lengths[a]=1+max((v for b,v in lengths.items() if b&a==b),default=0)
    return max(lengths.values(),default=0)

def check_direction(F,E,b):
    """Test minimality bounds in direction b using the two sets of masks."""
    r=sum((a|b) in F for a in F if not a&b)
    residual=sum((a|b) in E for a in E if not a&b)
    if r<3:
        raise ValueError(f'fewer than three edges in direction {b}')
    if 2*residual<r-1:
        raise ValueError(f'too few residual edges in direction {b}')

def verify(I,masks):
    """Check the mathematical witness directly, ignoring all solver auxiliaries."""
    def need(test,msg):
        if not test:
            raise ValueError(msg)
    U=(1<<I.n)-1
    bs=list(bits(U))
    need(isinstance(masks,list) and len(masks)==I.m,'wrong number of masks')
    need(all(type(a)==int and 0<=a<=U for a in masks),'invalid mask')
    F=set(masks)
    need(len(F)==I.m and U in F,'duplicates or missing full set')
    if I.height is not None:
        height=nonempty_height(F)
        need(height<=I.height,'height cap exceeded')
    for a,b in combinations(F,2):
        need((a|b) in F,f'missing union of {a} and {b}')
    columns=[{a for a in F if a&b} for b in bs]
    deg=[len(c) for c in columns]
    need(max(deg)<=I.cap,'degree cap exceeded')
    need(len({frozenset(c) for c in columns})==I.n,'twin elements')
    for i in range(I.l):
        need(all(j==i or not columns[i]<=columns[j] for j in range(I.n)),'dominated prefix bit')
    S={U}
    for b in bs:
        union=0
        for a in F:
            if not a&b:
                union|=a
        need(union in F,'missing principal row')
        S.add(union)
    need(len(S)==I.n+1,'incorrect number of principal rows')
    E=F-S
    prof=[0]*len(I.P)
    for a in E:
        prof[a&(len(prof)-1)]+=1
    need(prof==I.P,'wrong residual profile')
    if I.minimal:
        need(deg.count(I.cap)>=3,'fewer than three critical elements')
        for b in bs:
            check_direction(F,E,b)
            A=[a for a in F if not a&b]
            need(2*max(sum(bool(a&d) for a in A) for d in bs)>=len(A),'avoidance test')
    if I.greedy:
        for i in range(I.l):
            b=1<<i
            A=[a for a in F if not a&(b-1)]
            f=sum(bool(a&b) for a in A)
            need(f==max(sum(bool(a&d) for a in A) for d in bs),'prefix is not greedy')
            need(f==I.cap if i==0 else 2*f>=len(A),'greedy lower bound')
    report={'valid':True,'frankl_counterexample':2*max(deg)<I.m,'degrees':deg,
            'masks':sorted(F),'residual_profile':prof}
    if I.height is not None:
        report['height']=height
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['build','check'])
    p.add_argument('instance',type=Path)
    p.add_argument('path',type=Path,help='LP output for build, solution input for check')
    a=p.parse_args()
    try:
        I=Instance(**json.loads(a.instance.read_text()))
        if a.command=='build':
            if a.path.resolve()==a.instance.resolve():
                raise ValueError('choose a separate LP output file')
            report=write_lp(I,a.path)
        else:
            report=verify(I,solution_masks(a.path))
    except (ValueError,KeyError,TypeError,OSError,ElementTree.ParseError) as error:
        print('Error:',error,file=sys.stderr)
        return 1
    print(json.dumps(report,indent=2))
    return 0

if __name__=='__main__':
    raise SystemExit(main())
