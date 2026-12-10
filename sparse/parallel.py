#!/usr/bin/env python3
"""Run all residue classes of the depth-three search, checking each exit and receipt."""
import argparse
from concurrent.futures import ThreadPoolExecutor,as_completed
import hashlib,json,pathlib,subprocess,sys,time
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('n',type=int)
p.add_argument('m',type=int)
p.add_argument('-j','--jobs',type=int,default=4)
p.add_argument('--parts',type=int,default=16)
p.add_argument('--depth',type=int,default=5)
p.add_argument('--exe',default='./finite')
p.add_argument('--logs',default='runs')
a=p.parse_args()
if not (1<=a.parts<=10000 and 1<=a.jobs<=512 and a.m%2==1 and 13<=a.n<=60 and 2*a.n+1<=a.m<=119 and 3<=a.depth<=6):
    p.error('Require 13<=n<=60, 2n+1<=odd m<=119, depth 3..6, jobs 1..512 and parts 1..10000.')
exe=Path(a.exe).resolve()
sha=hashlib.sha256(exe.read_bytes()).hexdigest()
folder=Path(a.logs)/f'n{a.n}_m{a.m}_l{a.depth}_p{a.parts}_{sha[:16]}'
folder.mkdir(parents=True,exist_ok=True)
def run(i):
    args=list(map(str,[a.n,a.n,a.m,a.m,a.depth,i,a.parts]))
    out=folder/f'{i:05d}.log'
    expect='PASS '+' '.join(args)
    if out.exists() and out.read_text().strip().splitlines()[-1:]==[expect]:
        return (i,'cached')
    start=time.monotonic()
    r=subprocess.run([str(exe),*args],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    valid=r.returncode==0 and r.stdout.strip().splitlines()[-1:]==[expect]
    target=out if valid else out.with_suffix('.incomplete')
    target.write_text(r.stdout)
    if not valid:
        print(f'Incomplete shard {i}. Inspect {target}',file=sys.stderr,flush=True)
        return (i,'incomplete')
    return i,round(time.monotonic()-start,3)
done={}
with ThreadPoolExecutor(max_workers=a.jobs) as pool:
    tasks=[pool.submit(run,i) for i in range(a.parts)]
    for t in as_completed(tasks):
        i,timing=t.result()
        done[i]=timing
        print(f'{len(done)}/{a.parts} shard {i} {timing}',flush=True)
if set(done)!=set(range(a.parts)) or 'incomplete' in done.values() or hashlib.sha256(exe.read_bytes()).hexdigest()!=sha:
    sys.exit('INCOMPLETE. A surviving profile is not a counterexample.')
(folder/'manifest.json').write_text(json.dumps(dict(n=a.n,m=a.m,depth=a.depth,sha256=sha,parts=a.parts,results=done),indent=2))
print(f'PASS n={a.n} m={a.m} depth={a.depth} all {a.parts} shards')
