"""Independent direct subset checks for the repeated twelve-point pattern."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
if not __debug__:raise RuntimeError("Enable assertions")
def subsets(x):
    v=x
    while True:
        yield v
        if not v:return
        v=(v-1)&x
def unit(p):return lcm(*(Q(u).denominator for u in p))
def isum(x,p):return sum(c for i,c in enumerate(p) if x>>i&1)
def block(h,case='plain'):
    base={'plain':[21,21,16,16],'boost':[600,600,402,402],
          'a':[23,21,16,16],'c':[21,21,18,16]}[case]
    return [Q(a,2)*h for a in base]
def advance(h,p):return h+(sum(p)+2*sum(p[:2]))/Q(13)
def fulltest(i,p,trace,tail,row,h=0):
    assert sum(row)+h==p[i]
    U=(1<<len(tail))-1
    edges=[7,11,trace+16*U]
    links={e^(1<<i):w for e,w in zip(edges,row) if e>>i&1}
    assert sum(links.values())==sum(row)
    assert min(row)>=0
    V=0
    for y in links:V|=y
    d=unit(p+tail+row)
    pr=[int(x*d) for x in p+tail]
    w={e:int(a*d) for e,a in links.items()}
    for v in subsets(V):
        if any(v!=e and e&v==e for e in w):continue
        assert sum((2**((e&v).bit_count())-1)*a for e,a in w.items())<=isum(v,pr)
def high():
    H=1
    x=block(H,'boost')
    h=advance(H,x);y=block(h)
    h=advance(h,y);z=block(h)
    h=advance(h,z)
    assert h>2**12
    for i in (0,1):fulltest(i,x,3,y+z,[101,101,97],1)
    fulltest(2,x,3,[],[200,0,0],1)
    fulltest(3,x,3,[],[0,200,0],1)
    p=x+y+z;d=unit(p);pr=[int(a*d) for a in p]
    for v in subsets(4095):
        assert isum(v,pr)>=d*12*(2**v.bit_count()-1)
    print('4096 subsets and all repeated fixed tests passed')

def head(j,mask):
    # At zero use every subset of the two following blocks as an initial
    # segment of the extra edge, even when the full edge uses later points.
    front=j==0
    mode='none' if front else 'c' if mask&12 else 'a'
    a=[3,3,2,2]
    if front:
        if mask&12:a[2]=Q(7,3)
        elif mask==1:a=[5,4,3,3]
    b=[a]
    hs=[0,advance(0,a)]
    for i in range(1,5):
        b.append(block(hs[-1],mode if j==i else 'plain'))
        hs.append(advance(hs[-1],b[-1]))
    if not front or mask&12:
        for v in [0,1]:fulltest(v,a,3,b[1]+b[2],[1,1,1])
        fulltest(3,a,3,[],[0,2,0])
        if not front:fulltest(2,a,3,[],[2,0,0])
    if not front:
        h=hs[j];p=b[j]
        if mode=='a':
            v=0;row=[4*h,4*h,Q(5,2)*h]
        else:
            v=2;row=[Q(13,2)*h,0,Q(3,2)*h]
        assert p[v]==block(h)[v]+h
        assert all(p[u]==block(h)[u] for u in range(4) if u!=v)
        # Direct check of coexistence with the later rich B when mask=3.
        if mask==3:fulltest(v,p,mask,b[j+1]+b[j+2],row,h)
        rows=[(v,row)]
    elif mask&12:rows=[(2,[Q(11,6),0,Q(1,2)])]
    elif mask==1:rows=list(enumerate([[2,1,2],[2,2,0],[3,0,0],[0,3,0]]))
    else:rows=list(enumerate([[1,1,1],[1,1,1],[2,0,0],[0,2,0]]))
    early=sum(b[j+1:3],[])
    coeff=2 if front else 6*hs[j]
    # Full Cartesian product of local subsets and early tail subsets.
    for v,row in rows:
        assert sum(row)+hs[j]==b[j][v]
        assert all(not m or e>>v&1 for m,e in zip(row,[7,11,mask]))
        for t in subsets((1<<len(early))-1):
            if front and mask==3 and t==255:continue
            assert 12*hs[3]>=coeff*2**t.bit_count()
            for s in subsets(15^(1<<v)):
                links=[e^(1<<v) for e in [7,11] if e>>v&1]
                if any(e&s==e and (s!=e or t) for e in links):continue
                bill=sum(m*(2**(s&e).bit_count()-1) for m,e in zip(row,[7,11]))
                bill+=row[2]*(2**((s&mask).bit_count()+t.bit_count())-1)
                assert bill<=isum(s,b[j])+isum(t,early)
                if not any(e&s==e for e in links):
                    assert row[2]*2**(s&mask).bit_count()<=coeff
if __name__=='__main__':
    high()
    for j,mask in product(range(3),[1,3,4,5,12,13]):head(j,mask)
    print('18 starting cases passed')
    print('PASS')
