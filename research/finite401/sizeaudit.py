"""Check analytic size elimination against a high precision minimization."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from regions import regions
from check import S,size_minimum
from decimal import Decimal as D,localcontext
from random import Random
if not __debug__:raise RuntimeError('enable assertions')
with localcontext() as ctx:
    ctx.prec=70
    rng=Random(325)
    count=interior=0
    for marks,lo,hi in regions:
        for delta in [-S//10,-1,0,1,S//100,S//5]:
            for _ in range(96):
                t=2*rng.randrange(12*S)
                c0=rng.randrange(-6*S,6*S)
                c2=rng.randrange(-6*S,6*S)
                target=rng.randrange(-400*S,400*S)
                tail=target*delta//S-marks*(c2-c0)+2*c0+t//2
                coefficient=D(marks*(c2-c0)+tail-2*c0-t//2)
                test=[D(lo),D(hi)]
                if delta>0 and lo< -coefficient/delta <hi:
                    test.append(-coefficient/delta)
                    interior+=1
                ref=min(delta*x.ln()-coefficient/x for x in test)-c0-t//2
                verified=size_minimum(S+delta,t,c0,c2,tail,marks,lo,hi)
                assert verified<=ref<=verified+10000
                count+=1
    print('Size minima compared with Decimal',count,'interior cases',interior)
