from sandwich import middle
from split import splitblocks,splitdata
from inside import *
def compact():
    for r in range(7,14):
        L,G,norm=middle(r)
        # Keep the near-maximum classes. Discarding coordinates takes a principal submatrix.
        ids=[i for i,t in enumerate(L) if t[0]!='abs' or t[1]>=max(r-2,9)]
        m=lcm(*(v.denominator for i in ids for j in ids for v in G[i][j].values()))
        B=[[{k:int(v*m)for k,v in G[i][j].items()}for j in ids]for i in ids]
        yield ids,B,[m*norm[i]for i in ids]
    yield list(interior())[-1]
    yield from splitblocks()
