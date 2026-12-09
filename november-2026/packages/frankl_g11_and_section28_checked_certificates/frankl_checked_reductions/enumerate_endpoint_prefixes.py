#!/usr/bin/env python3
"""Complete endpoint-case prefix orbits under its 288 small-type symmetries."""
import itertools,json
from pathlib import Path
H=Path(__file__).resolve().parent
pairs=[3,12,48,192];target=[1]+[2]*7+[3]*3
perms=[]
for blocks in itertools.permutations(range(3)):
 for flips in itertools.product(range(2),repeat=3):
  for zeros in itertools.permutations([8,9,10]):
   p=[0,1]+[0]*9
   for i in range(3):
    for j in range(2):p[2+2*i+j]=2+2*blocks[i]+(j^flips[i])
   p[8:]=zeros;perms.append(p)
assert len(perms)==288
def transform(T,p):return sum(1<<p[i] for i in range(11) if T>>i&1)
choices=[[P|(1<<i) for i in range(11) if not P>>i&1 and (P==3 or i!=0)] for P in pairs]
seen={};valid=0
for ts in itertools.product(*choices):
 loads=[sum(T>>i&1 for T in ts) for i in range(11)]
 if any(x>y for x,y in zip(loads,target)):continue
 valid+=1
 key=min(tuple(sorted(transform(T,p) for T in ts)) for p in perms)
 seen[key]=seen.get(key,0)+1
records=[{'triples':list(k),'labelled_prefixes':v} for k,v in sorted(seen.items())]
(H/'endpoint_prefixes.json').write_text(json.dumps({'automorphisms':288,'raw_prefixes':len(list(itertools.product(*choices))),'degree_compatible_prefixes':valid,'orbits':records},indent=2)+'\n')
(H/'endpoint_prefixes.txt').write_text('\n'.join(' '.join(map(str,r['triples'])) for r in records)+'\n')
print(json.dumps({'degree_compatible_prefixes':valid,'orbits':len(records)}))
