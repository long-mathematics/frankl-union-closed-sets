"""Exact small-fiber check on six elements. Run under ordinary Python 3."""
from itertools import combinations
from collections import Counter

def close(h, a):
    return h | {a} | {a | b for b in h}

def enumerate_families(h, candidates):
    if not candidates:
        yield h
        return
    x, *rest = candidates
    yield from enumerate_families(h, rest)
    yield from enumerate_families(close(h,x), rest)

def verify():
    for r in (4,5):
        level = [i for i in range(64) if i.bit_count()==7-r]
        for j in range(4 if r==4 else 2):
            h={63}
            for a in ([3,12,48][:j] if r==4 else [1][:j]):
                h=close(h,a)
            least,forced,total=99,99,0
            for b in enumerate_families(h,level):
                f=Counter(v.bit_count() for v in b)
                cost=sum((3*i+2*r-18)*k for i,k in f.items())
                least=min(least,cost)
                total+=1
                if r==4:
                    if cost<0:
                        assert j==2 and f[3]>=3 and f[4]==1 and not f[5]
                        assert all(x==63 or x<=15 for x in b)
                    bonus=min(2*max(0,3-f[4]),5*(not f[5]))
                else:
                    bonus=7*(not f[5])
                forced=min(forced,cost+bonus)
            print(r,j,least,forced,total,flush=True)
            assert (least>=-2 and forced>=1) if r==4 else (least>=0 and forced>=4 and (j or least>=4))
if __name__=='__main__':
    verify()
