"""Verify the endpoint adjustment independently, at each vertex of the rank simplex."""
import sys, json, gzip
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from local import *
from math import lcm
if not __debug__:raise SystemExit("Assertions required")
def test(s,lo,hi,left,base):
    with gzip.open(root/f'upper{s}.json.gz','rt')as file:
        unit,weights,blocks=json.load(file)
    ranks=sizes(15,s)
    H=len(ranks)
    shift=sum(1 for _ in model(15,s,lo))
    factors=weights[shift:shift+2*H+1]
    box=blocks[0]
    Y=json.loads((root/f'adjust{s}.json').read_text())
    scale=lcm(*(comb(15,a)for a in ranks))
    # Use a slightly weaker upper bound with three decimals.
    def margin(pop,a,b,t):
        N={0:1,15:1,14:b,3:t,a:pop-2-b-t}
        mass=[N.get(t,0)*(scale//comb(15,t))for t in ranks]
        S=sum(factors[2*i]*x+factors[2*i+1]*(scale-x)for i,x in enumerate(mass))
        S+=scale*factors[-1]*(pop-lo)
        h=hi-pop
        bonus=h*S
        for y,coeff in zip(Y,box,strict=True):
            v=sum(d*N.get(b,0)for d,b in zip(coeff,ranks[:-1],strict=True))
            bonus+=scale*(2*h*y*v-h*h*y*y)
        return bonus*1000+(1000*pop-base)*scale*unit**2
    for a in range(4,14):
      for b in (12,15):
       for t in ((0,7) if s==3 else (0,)):
        assert margin(left,a,b,t)>0 and margin(hi,a,b,t)>0
        assert 2*margin(left+1,a,b,t)>=margin(left,a,b,t)+margin(left+2,a,b,t)
    print('Rank simplex',s,'vertices',40 if s==3 else 20,'base in thousandths',base,'both endpoints and concavity PASS')
if __name__=='__main__':
    test(4,1000,1495,1409,1430833)
    test(3,1100,1633,1555,1570688)
