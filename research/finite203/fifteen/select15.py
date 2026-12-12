"""Re-evaluate the 150 retained fifteen-column certificates for sizes 179..201.
Use an isolated scratch directory as described in research/finite203/README.md.
"""
from pathlib import Path
import contextlib,io
import gzip,json,sys
if not __debug__:raise RuntimeError("Use Python with assertions enabled")
sys.path.insert(0,str(Path.cwd()))
import alternative as alt
pkg=alt.pkg
assert pkg in ('15','171','marked')
main=alt.main
if pkg!='15':
    for shape in main.SHAPES:main.envelope(*shape)

def jobs():
    for m in range(179,202,2):
        if pkg=='marked':
            for mode,branch,cut in ((9,'big',518),(8,'all',1000)):
                c=(15,m,-1,branch,1,45,cut)
                yield c,mode,None,alt.base/'certs'/f'{mode}@15-{m}--1-{branch}-1-45-{cut}_.gz'
        elif pkg=='171':
            if m>=199:
                for t in range(6):
                    c=(15,m,t,'all',1,45,470)
                    yield c,9,None,alt.base/'certs'/f'15-{m}-{t}-all-1-45-470.gz'
        elif m<=197:
            for t in range(6):
                for b in (('anti','cmp') if t<5 else ('anti',)):
                    names=[b]
                    if t==1 and m==195 and b=='cmp':names=['one','many']
                    if t==1 and m==197:
                        names=['anti-low','anti-high'] if b=='anti' else ['one-low','one-high','many']
                    for name in names:
                        price=46 if t==1 and m>=193 and b=='cmp' else 30
                        yield (15,m,t,b,1,price,390),9,(m,t,name,price),main.output(m,t,name,price)

def run(job):
    case,mode,args,f=job
    with gzip.open(f) as src:header,data=json.load(src)
    assert tuple(header)==case
    if args:
        with contextlib.redirect_stdout(io.StringIO()):
            system=main.build(*args)
    else:
        system=(main.double if mode==8 else main.build)(case)
    a=main.replay(case,data,system)
    b=alt.calc(case,data,system)
    assert min(a,b)>0
    return f.name,a,b

if __name__=='__main__':
    import multiprocessing as mp
    todo=list(jobs())
    assert len(todo)==len({j[-1] for j in todo})=={'15':114,'171':12,'marked':24}[pkg]
    with mp.get_context('fork').Pool(4) as workers:
        results=list(workers.imap(run,todo))
    for x in results:print(*x)
    print(pkg,len(results),'leaves, minimum numerators over 10^48',min(a for f,a,b in results),min(b for f,a,b in results))
