"""Additional check of the size proofs. Run with assertions from this directory.
Reads the repository's linear constraints, group masses and recurrence.
Independently forms harmonic squares, tangent slopes and dual residuals.
"""
import sys, gzip, json, math
from decimal import Decimal, getcontext
from functools import cache
from collections import Counter,defaultdict
from pathlib import Path
assert __debug__
pkg=sys.argv[1]
base=Path('research/fifteen199' if pkg=='15' else pkg+'/research/crossed')
sys.path.insert(0,str(base.resolve()))
if pkg=='15':import verify15 as main
else:import check as main
import seven
getcontext().prec=65
# Reorder the independently generated table for compatibility with file indexing.
raw=[tuple(map(int,x.split())) for x in open('orbits.txt')]
buckets=defaultdict(list)
for p in sorted(raw,key=lambda z:(sum(z),z)): buckets[p[:4]].append(p)
table=sum(buckets.values(),[])
assert len(table)==len(set(table))==1522
seven.frontier=lambda:table

@cache
def harm(i,j,a,b,l):
    # Each pair can match (both in, both out) or mismatch (A only, B only).
    if not l:return 1
    pos=i*j*harm(i-1,j-1,a,b,l-1) if i*j else 0
    neg=a*b*harm(i,j,a-1,b-1,l-1) if a*b else 0
    return pos-neg

@cache
def entry(n,x,y,u,l):return harm(x+y-u,n-u,u-y,u-x,l)

@cache
def marked(n,i,j,x,y,l):
    full=(1<<n)-1
    blocks=[3]*j+[2]*i+[1]*(n-3*j-2*i)
    rows=[full]; offset=0
    for b in blocks:
        rows.append(full-(((1<<b)-1)<<offset))
        for bit in range(offset,offset+b-1): rows.append(full-(1<<bit))
        offset+=b
    assert len(set(rows))==n+1
    return sum(entry(n,x,y,(s|t).bit_count(),l) for s in rows if s.bit_count()==x for t in rows if t.bit_count()==y)

def calc(case,dataset,problem):
    n,m,T,branch,c,price,cut=case
    L=m-n-2
    rows,A,groups,lin,rhs=problem
    lam,dirs,tan,ray=dataset
    S=10**48
    coeff=Counter()
    B=0
    def apply(row,u):
        for z,w in row:coeff[z]+=w*u
    assert len(lam)==len(rows) and all(type(w)is int and w>=0 for w in lam)
    for (row,b),w in zip(rows.values(),lam):
        if w:
            B+=w*b*10**32
            apply(row,w*10**32)
    assert len(dirs)==n//2+1
    for l,ds in enumerate(dirs):
        if not ds:continue
        order=[(0,a) for a in A if l<=a<=n-l]+[(1,b) for b in range(n-3,n+1-l) if rows.masks is not None]
        assert all(len(d)==len(order) and all(type(j)is int for j in d) for d in ds)
        for i,(p,a) in enumerate(order):
            for j in range(i,len(order)):
                q,b=order[j]
                factor=-sum(d[i]*d[j] for d in ds)*10**16*(1 if i==j else 2)
                if not factor: continue
                if p:
                    for key,_ in rows.masks:
                        coeff[key]+=factor*marked(n,*key[1:],a,b,l)
                else:
                    for u in range(max(a,b),min(a+b,n)+1):
                        key=('w',a,b,u) if q else (a,b,u)
                        coeff[key]+=factor*entry(n,a,b,u,l)
    assert ray in (0,1)
    if not ray:
        apply(lin,10**46)
        B+=rhs*10**46
        assert len(tan)==len(groups)
        for t,(mass,pop) in zip(tan,groups):
            assert type(t)is int and t>0
            # ln() correctly rounded at precision 65. Subtract a whole
            # scaled unit after flooring to cover Decimal roundoff.
            slope=(Decimal(t)/10**12).ln()+1
            apply(mass,math.floor(slope*S)-1)
            apply(pop,-L*t*10**36)
    # Use separate population budgets and the most adverse coefficient in each.
    caps={'diag':L,'off':L**2,'S':n+1,'w':L*(n+1),'order':1,'env':20*L,'tail':20*L**2,
          'seven':L,'cube':L,'o':L,'pairs':L,'extra':L}
    caps.update(tsq=m**3,um=3*m*m,up=3*m,rem=m*m,cl4=m,clt=m*m,clv=m,cl=1,occ=m,fibre=m*5,inside=m*m,atom=10*m,pure=m*m*5)
    floor=Counter()
    for z,f in coeff.items():
        assert type(f)is int
        if T==0 and z==(3,3,3):continue
        label=z[0] if isinstance(z[0],str) else 'diag' if len(set(z))==1 else 'off'
        assert label in caps
        floor[label]=min(floor[label],f)
    return sum(floor[z]*caps[z] for z in caps)-B

def cases():
    if pkg=='15':
        for m in range(161,178,2):
            for b in (['all'] if m<=173 else ['cmp','anti']):
                yield (15,m,-1,b,1,30,390),9
        return
    seen=set()
    for f in sorted((base/'certs').glob('*.gz')):
        with gzip.open(f) as inp: c=tuple(json.load(inp)[0])
        n,m,t,b,*_=c
        if m>177 or (pkg!='marked' and m<=175 and n<=17 and b=='big'):continue
        mode=int(f.name[0]) if '@' in f.name else 9
        seen.add((c,mode))
    yield from sorted(seen)
def leaves(c,mode):
    if pkg=='15':
        yield (c,mode,(),None,main.output(c[1],-1,c[3],30))
        return
    root=('-'.join(map(str,c)))
    if pkg not in ['171','173']:root=str(mode)+'@'+root
    if pkg not in ['171','173']:root+='_'
    def expand(path,seg):
        label=root+('_' if pkg=='173' and path else '')+''.join(str(i) for *_,i in path)+(str(seg[1])+'u' if seg else '')
        split=base/'certs'/(label+('_' if pkg=='173' and not path else '')+'.split')
        if not split.exists():
            yield c,mode,path,seg,base/'certs'/(label+'.gz')
        else:
            w,a,b=json.loads(split.read_text())
            assert len(w)==c[0]-4 and all(type(i)==int for i in [*w,a,b]) and a<=b
            for j in range(3):yield from expand(path+((w,a,b,j),),seg)
    if pkg=='179' and root in ranges:
        k,ends,K=ranges[root]
        assert k==c[0]-6 and K==15
        l=0
        for h in ends:
            assert h>=l and type(h)==int
            yield from expand((),(k,l,h,K))
            l=h+1
        assert l==c[1]-c[0]-1
    else:yield from expand((),None)
def run(job):
    c,mode,path,seg,f=job
    with gzip.open(f) as inp: saved,data=json.load(inp)
    assert tuple(saved)==c
    if pkg=='15':sy=main.build(c[1],-1,c[3],30)
    elif pkg=='179':sy=main.model(c,mode,seg,path,f.name in main.GAP)
    else:
        if pkg in ['171','173','marked']:sy=main.double(c) if mode==8 else main.build(c)
        else:sy=main.enhanced_system(c,mode)
        for j,(w,a,b,i) in enumerate(path):main.split(*sy[:2],w,a,b,i,j)
    r=sy[0]
    n,m,t,b,*_=c
    for lab,(row,rhs) in r.items():
        if lab[0] not in ('atoms','pops','force'):continue
        u=lab[1]
        h=(4 if 75+n-4<=m//2 else 3) if b in ('big','broad') else 2
        if pkg!='marked' and (n==15 or m<177 and n<=17):h=min(h,1 if n<=16 else 2)
        if u<n-1-h:continue
        def co(key):return sum(w for z,w in row if z==key)
        if lab[0]=='atoms' or lab[0]=='pops':assert co((u,u,u))==co(('S',u)),(f,lab)
        if lab[0]=='force' and lab[-1]==u:
            a=lab[-2]
            assert co((a,u,u))==co(('w',a,u,u)),(f,lab)
    margin=calc(c,data,sy)
    assert margin>0,(f,margin)
    return margin,f.name
if __name__=='__main__':
    import multiprocessing as mp
    ranges=json.loads((base/'ranges.json').read_text()) if pkg=='179' else {}
    roots=defaultdict(set)
    jobs=[]
    for c,mode in cases():
        roots[c].add(mode)
        jobs.extend(leaves(c,mode))
    assert all(v in ({8},{9},{0,1,2}) for v in roots.values())
    assert len(jobs)==len({f for *_,f in jobs}) and all(f.exists() for *_,f in jobs)
    print(pkg,'cases',len(roots),'leaves',len(jobs),flush=True)
    if pkg!='15':
        for shape in main.SHAPES:main.envelope(*shape)
    with mp.get_context('fork').Pool(4) as pool:
        vals=[]
        for val in pool.imap(run,jobs):
            vals.append(val)
            print('PASS',*val,flush=True)
        print('minimum',*min(vals))
