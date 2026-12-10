"""Check interval and shard coverage. Option --replay recomputes each log."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse, hashlib, re, subprocess
root=Path(__file__).resolve().parent
runs=[('replay.log',19,67,51,133,1,'5a098e9c0ea76ad19dfe74b518a6a86c710394642915b28651f6d107f8d0896f')]
def require(pred,info):
 if not pred: raise SystemExit(f'FAIL {info}')
def check(path,lo,hi,a,b,t,sha,work):
 raw=(root/path).read_bytes()
 require(hashlib.sha256(raw).hexdigest()==sha,path)
 lines=iter(raw.decode('ascii').splitlines())
 totals=[0]*10
 known={}
 for r in range(t):
  args=[str(i)for i in (lo,hi,a,b,5,r,t)]
  block=[]
  seen=set()
  for line in lines:
   block.append(line)
   if line.startswith('PASS '):
    require(line=='PASS '+' '.join(args),line)
    break
   match=re.fullmatch(r'n=(\d+) m=(\d+)((?: \d+/\d+){5})',line)
   require(match,line)
   n,m=map(int,match.groups()[:2])
   require(lo<=n<=hi and a<=m<=b and m%2==1 and (n,m)not in seen,line)
   seen.add((n,m))
   counts=list(map(int,re.findall(r'\d+',match[3])))
   require(all(x>=y for x,y in zip(counts[::2],counts[1::2]))and counts[-1]==0,line)
   if not r: known[n,m]=counts[:6]
   require(known.get((n,m))==counts[:6],line)
   for i in range(6 if r else 0,10): totals[i]+=counts[i]
  else: raise SystemExit(f'Missing PASS for {path} shard {r}')
  require(seen==set(known),path)
  work.append((args,block))
 require(next(lines,None)is None,path)
 print(path,'OK',*(f'{x}/{y}'for x,y in zip(totals[::2],totals[1::2])))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--replay',action='store_true')
 args=p.parse_args()
 source=root/'finite135.cpp'
 require(hashlib.sha256(source.read_bytes()).hexdigest()=='1156c133fb7dabf50423dc53da1278823d96888bf7f1f369c3b15b341fb1143e',source)
 work=[]
 for run in runs: check(*run,work)
 print('Recorded invocation checked.',flush=True)
 if args.replay:
  with TemporaryDirectory() as tmp:
   exe=Path(tmp)/'finite135'
   subprocess.run(['g++','-O3','-std=c++17',str(source),'-o',str(exe)],check=True)
   def replay(item):
    case,expected=item
    output=subprocess.check_output([str(exe)]+case,text=True)
    require(output.splitlines()==expected,case)
   for item in work: replay(item)
   print('All replayed outputs match.')
