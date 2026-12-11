"""Surviving coarse three-tight-column marginal profile; not a certificate."""
import math
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"caps"))
from entropy.general_matched_entropy import general_correction
from scalar import capupper,LOG

phi=(1+math.sqrt(5))/2
full=[37,13,13,13,13,13,13,36]
assert sum(full)==151
assert all(sum(full[s] for s in range(8) if s&(1<<j))==75 for j in range(3))
for n in range(16,22):
    L,k=149-n,75-n
    q=L-k
    ordinary=[36,13,13,12,13,12,12,38-n]
    assert sum(ordinary)==L
    assert all(sum(ordinary[s] for s in range(8) if s&(1<<j))==k for j in range(3))
    correction=general_correction(n,L,k,2,3,0)
    margins=[]
    for c in range(65):
        mass=ordinary.copy()
        mass[0]+=c
        outputs=[sum(mass[i]*mass[j] for i in range(8) for j in range(8) if i|j==s) for s in range(8)]
        lower=phi*(q+c)*(sum(x*math.log(x) for x in mass if x)-(c*math.log(c) if c else 0))+correction
        lower+=4.48*2*(n-3)
        upper=sum(y*math.log(f) for y,f in zip(outputs,full) if y)
        upper-=outputs[0]*math.log(full[0])
        upper+=capupper(full[0],mass[0],c)/LOG
        margins.append((upper-lower,c))
    margin,weight=min(margins)
    print(n,"minimum_slack",round(margin,6),"empty_weight",weight,"correction",correction)
    assert margin>0
