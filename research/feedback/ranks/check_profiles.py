"""Enumerate all positive-rank profiles and check the local inequalities."""
from pathlib import Path
from math import comb
import subprocess
import tempfile
ROOT=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'profiles'
    subprocess.run(['g++','-std=c++17','-O3',str(ROOT/'profiles.cpp'),'-o',str(exe)],check=True)
    for dim,num in zip(range(3,7),(12,71,681,11981)):
        data=subprocess.check_output([str(exe),str(dim)],text=True)
        profiles={tuple(map(int,line.split())) for line in data.splitlines()}
        assert len(profiles)==num
        rows=[tuple(map(int,line.split()))for line in (ROOT/f'h{dim}').read_text().splitlines()if line.strip()]
        assert all(len(p)==dim for p in profiles)
        assert all(len(r)==dim for r in rows)
        for p in profiles:
            for r in rows:
                assert sum(a*b for a,b in zip(p,r))<=0,(dim,p,r)
            for h in range(2,dim+1):
                assert p[h-1]>=comb(p[0],h)
            for j in range(1,dim):
                assert (dim-j)*p[j-1]-j*p[j]<=comb(dim,j+1)
        print(dim,'points',len(profiles),'profiles',len(rows),'inequalities')
for dim in range(2,16):
    for k in range(dim+1):
        for j in range(dim+1):
            for h in range(2,dim+1):
                assert comb(k,h)>=comb(j,h)+comb(j,h-1)*(k-j)
print('All profile and binomial-support inequalities passed.')
