import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bounds import S,step,phi0,up,eta,logbot,lru_cache
# linear forms for empty, singleton i, doubleton missing i, full
# variables p,d1,d2,d3,y
v0=(0,-1,-1,-1,-1)
v1=[(-1,)+tuple(int(j!=i)for j in range(3))+(1,)for i in range(3)]
v2=[(1,)+tuple(-int(j==i)for j in range(3))+(-1,)for i in range(3)]
v3=(0,0,0,0,1)
vs=[v0,*v1,*v2,v3]
# Output represented via squared exclusion probabilities
# a=empty, b_i=q-D_i, q=1-p
coeff=[[1,0,0,0,0]]
for i in range(3):coeff.append([-1]+[int(i==j)for j in range(3)]+[0])
for i in range(3):coeff.append([1]+[-int(i!=j)for j in range(3)]+[1])
coeff.append([-1,1,1,1,-3])
sqvs=[v0]+[(-1,)+tuple(-int(i==j)for j in range(3))+(0,)for i in range(3)]+[(-1,0,0,0,0)]
@lru_cache(100000)
def slope(x):return -S-logbot(x)
