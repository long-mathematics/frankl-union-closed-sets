"""Reconstruct the low tables using explicit OR and a separate loop over t."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import possible
from two import prefix,logs,LOG
from itertools import combinations_with_replacement,product
from collections import defaultdict

def audit(n,P,H,m=159,c=3):
    k=m//2-n
    N=m-2-n+c
    choices=defaultdict(list)
    for a,b in combinations_with_replacement(range(2,k+1),2):
        for i in range(a+1):
            if a+b-2*i>=3 and prefix(n,m,c,a,b,i)<P:
                choices[a,b].append(i)
    inp=[0]+[(1618034*(N-k)*i*logs(N,i)[1]+999999)//1000000 for i in range(1,N+1)]
    out=[0]+[i*logs(N*N,i)[0] for i in range(1,N*N+1)]
    lo=min(a for a,b in choices)
    recovered=set()
    for a,b,d in combinations_with_replacement(range(lo,k+1),3):
        for i,j,l in product(choices[a,b],choices[a,d],choices[b,d]):
            for t in range(min(i,j,l)+1):
                x=[0,a-i-j+t,b-i-l+t,i-t,d-j-l+t,j-t,l-t,t]
                x[0]=N-sum(x)
                r=x[0]-c
                if min(x)<0 or r<{15:32,18:33,19:35,20:37}[n] or r+1>t+n-2:
                    continue
                y=[0]*8
                for s,p in enumerate(x):
                    for v,q in enumerate(x):
                        y[s|v]+=p*q
                assert sum(y)==N*N
                gain=sum(out[w] for w in y)-sum(inp[w] for w in x)
                gain-=(3*k-a-b-d)*448*(LOG//100)
                if gain//LOG<H:
                    recovered.add((r,t,a+b+d))
    assert recovered==possible(n,P,H,m,c,32 if n==15 else None)
    print('Direct OR matches',n,P,H,len(recovered),flush=True)

if __name__=='__main__':
    for args in [(18,845,977),(18,520,652),(19,810,919),
                 (19,520,629),(20,775,849),(20,520,594)]:
        audit(*args)
