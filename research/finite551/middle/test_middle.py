import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from test_inside import *
from sandwich import middle
from split import splitdata
from itertools import combinations
def values(fam):
    z=get_values(fam)
    for A in fam-{0,V}:
        a=size(A)
        if a<7:continue
        t=sum(A^x in fam for x in points if x&A)
        for B in fam-{V}:
            if B!=A and B|A==B:z[321,a,size(B),a,t]+=F(1,comb(15,a)*comb(15-a,size(B)-a))
    return z
def testall(fam,mats):
    z=values(fam)
    down=defaultdict(Counter); up=defaultdict(Counter)
    for A in fam:
        a=size(A)
        if a<14:
            for r in range(max(6,a),14):
                for O in combinations([x for x in points if not A&x],r-a):
                    down[A+sum(O)][a]+=1
        for r in range(6,min(14,a)):
            for O in combinations([x for x in points if A&x],r):up[sum(O)][a]+=1
    def score(row):return sum(z.get(k,0)*w for k,w in row.items())
    for r in range(6,14):
        entries=Counter(); others=[Counter(),Counter()]
        if r>=7:L,G,_=mats[r]
        for C,ns in down.items():
            if size(C)!=r:continue
            us=up[C]; k=max(ns); d=us[r+1]; t=ns[r-1]
            if k==r:
                for hit,mu in enumerate([15-r-d,d]):
                    Vv=[ns[a]for a in range(3,r)]+[int(d==j) for j in (range(1,16-r) if hit else range(15-r))]
                    for i,a in enumerate(Vv):
                        if a:
                            for j,b in enumerate(Vv):
                                if b:others[hit][i,j]+=a*b*mu
            if r<7:continue
            def f(y):
                key,h,*tail=y
                if key=='up':return us[h]
                if key=='abs':return ns[tail[0]] if h==k else 0
                if k!=r:return 0
                if key=='in':return ns[h]
                if key=='t':return int(t==h)
                if key=='d':return int(d==h)
                assert False
            vec=[(i,f(y))for i,y in enumerate(L) if f(y)]
            for i,a in vec:
                for j,b in vec:entries[i,j]+=a*b
        if r>=7:
            for i,row in enumerate(G):
                for j,entry in enumerate(row):
                    s=score(entry)*comb(15,r)
                    assert s==entries[i,j],(r,L[i],L[j],s,entries[i,j])
        for h in [0,1]:
            _,mat,sc=splitdata(r,h)
            mult=sc[-1]//(15-r) if h else sc[-1]
            for i,row in enumerate(mat):
                for j,entry in enumerate(row):assert score(entry)*comb(15,r)==others[h][i,j]*mult,(r,h,i,j)
if __name__=='__main__':
    if not __debug__:raise RuntimeError()
    rng=Random(1903)
    mats={r:middle(r) for r in range(7,14)}
    for j in range(6):
        base=[7,56,448]+[sum(rng.sample(points,4+i%6)) for i in range(5+j)]
        fam=closure(base)
        testall(fam,mats)
        print(j,len(fam),'passed',flush=True)
