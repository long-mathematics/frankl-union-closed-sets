"""A pair of intersecting triples excludes any third triple. Every marked subfamily inherits this."""
from inside import *
from local import local,allpaths
def insidecuts():
 for p in allpaths(3):
    k=p[-1]
    if k<5:continue
    P={local(p,0,0,0):1}
    N={local(p,0,3,0):comb(k,3)}
    def pairs(h):return {local(p,3,3,h):comb(k,3)*comb(3,h)*comb(k-3,3-h)//2} if k>=6-h else {}
    A=pairs(0); B=plus((1,pairs(1)),(1,pairs(2)))
    # (N,A,B) at (0,0,0),(1,0,0),(2,1,0),(2,0,1),(3,3,0)
    yield plus((1,A),(1,B),(-1,N))
    yield plus((1,N),(-1,P),(-1,A),(-1,B))
    yield plus((2,N),(-3,P),(-1,A),(-1,B))
    yield plus((1,A),(3,B),(-3,P))
    yield plus((2,A),(3,B),(-2,N))
    yield plus((2,B),(-1,N))
    # on five points no 3-set and all three fours omitting a point of it
    yield plus((3,{local(p,3,4,2):1}),(-2,{local(p,0,3,0):1}))
