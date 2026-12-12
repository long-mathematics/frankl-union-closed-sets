"""Read certificate headers and enumerate possible star multisets, independently of the package case selectors.
Run after alternative.py and the original checkers."""
from collections import defaultdict,Counter
from pathlib import Path
import gzip,json
assert __debug__
index=defaultdict(set)
minimum={}
counts=Counter()
for pkg in ['15','171','173','175','177','179','marked']:
    folder=Path('research/fifteen199' if pkg=='15' else pkg+'/research/crossed')
    lines=Path(f'logs/alt{pkg}.log').read_text().splitlines()
    assert lines[-1].startswith('minimum ')
    vals={line.split()[2]:int(line.split()[1]) for line in lines if line.startswith('PASS ')}
    assert min(vals.values())>0 and len(vals)==int(lines[0].split()[-1])
    arch={line.split()[1]:int(line.split()[2]) for line in Path(f'logs/{pkg}.log').read_text().splitlines() if line.startswith('PASS ') and '.gz ' in line}
    assert all(arch[f]>0 for f in vals)
    minimum[pkg]=min((vals[f],f) for f in vals)
    print(pkg,len(vals),'agree on sign. Minimum independent numerator and leaf',*minimum[pkg])
    for f in vals:
        with gzip.open(folder/'certs'/f) as data:
            c,_=json.load(data)
        n,m,t,b,wt,price,cut=c
        counts[m]+=1
        assert wt>0 and price>=0 and 161<=m<=177 and m%2==1
        if pkg=='marked':
            assert t==-1 and ((b=='all' and f.startswith('8@')) or (b=='big' and f.startswith('9@')))
        else:assert cut not in [1001,1002,1111,1112]
        index[n,m].add((t,b,wt,cut,pkg))
def stars(points,h):
    if h==0:
        yield ()
    else:
        for num in range(points//(h+1)+1):
            for small in stars(points-num*(h+1),h-1):
                yield small+(h,)*num
for m in range(161,178,2):
    pkg='171' if m<=169 else str(m+2)
    start=25 if m<=169 else 26
    prefix=[list(map(int,l.split()[1:])) for l in Path('logs/'+pkg+'.log').read_text().splitlines() if l.startswith('PASS ') and len(l.split())==8 and all(x.isdigit() for x in l.split()[1:])]
    assert any(lo==start and hi>=m//2-2 and a<=m<=b and [d,x,y]==[5,0,1] for lo,hi,a,b,d,x,y in prefix)
    review=Counter()
    for n in range(15,start):
        maxh=max(h for h in range(6) if 5*(2**h-1)+n-h<=m//2)
        assert maxh<=4
        for t in range(n//3+1):
            for hs in stars(n-3*t,maxh):
                h=max(hs,default=0)
                new=(n==15 and h>=2 or m<=175 and (n==16 and h>=2 or n==17 and h>=3))
                bucket='marked' if new else '15' if n==15 else pkg
                choices={(b,w,cut) for j,b,w,cut,p in index[n,m] if bucket==p and
                    (j==-1 or (0<=j<=7 and t==j) or (j==8 and t>=3) or (j==9 and t>=2))}
                opts={b for b,w,cut in choices}
                ok='broad' in opts
                if h>=3:ok |= 'big' in opts
                elif h:ok |= bool({'all','cmp'} & opts)
                else:ok |= bool({'all','anti'} & opts) or any(('weak',w,cut) in choices for b,w,cut in choices if b=='strong')
                assert ok,(n,m,t,hs,bucket)
                if not new and m<=175 or n==15 and not new:
                    assert n-1-h>(12 if n==15 else 13)
                review[bucket]+=1
    print(m,'leaves',counts[m],'order and triple configurations',sum(review.values()),dict(review),'prefix starts at',start)
print('Total leaves',sum(counts.values()))
