from swaps import *
def mk(m,a,kind):
    r=n-a
    # direct Gram of indicators and counts on the random a-set.
    if kind=='up':
        marks=[(301,(n,),a,1,d)for d in range(r+1)]
    elif kind=='dn':
        marks=[(310,a,d,t)for t in range((cap(a-1,a) if a>m else 0)+1)for d in range(r+1)]
    def cross(b,h,k):
        if kind=='up':
            d=k[-1]
            return plus(*[(1,Yentry(m,a,d,i,b-h-i,h))for i in range(b-h+1)])
        t=k
        w=comb(a,h)*comb(r,b-h)
        if not b or b==15 or a==b==h:return plus(*[(w,{(310,a,d,t):1})for d in range(r+1)])
        return {(321,a,b,h,t):w}
    U=[(b,h)for b in sizes(15,m)if b<15 for h in intersects(a,b,15)]
    k0=list(range(r+1)) if kind=='up' else list(range(cap(a-1,a)+1))
    ca=comb(n,a)
    C=[[plus((ca,cross(b,h,marks[t] if kind=='up' else t)))for t in k0]for b,h in U]
    A=[[{k:v for k,v in C[0][i].items()} if i==j else {} for i in k0]for j in k0]
    return U,C,A
@cache
def block(a,b,c,h,j):
    w=Counter()
    # fixed A, B intersects in h, C in j. Count options for B and C.
    ca=comb(n,a)
    for u in intersects(h,j,a):
        for v in intersects(b-h,c-j,n-a):
            w[var(b,c,u+v,n)]+=ca*comb(a,h)*comb(n-a,b-h)*comb(h,u)*comb(a-h,j-u)*comb(b-h,v)*comb(n-a-b+h,c-j-v)
    return w
def mat(m,a,kind):
    U,C,A=mk(m,a,kind)
    G=[[block(a,b,c,h,j)for c,j in U]+W for (b,h),W in zip(U,C)]
    G.extend([list(w)+t for w,t in zip(zip(*C),A)])
    return U,G
def joined(m,a):
    U,C,A=mk(m,a,'up')
    _,D,B=mk(m,a,'dn')
    ca=comb(n,a)
    E=[[{(310,a,d,t):ca}for t in range(len(B))]for d in range(len(A))]
    G=[[block(a,b,c,h,j)for c,j in U]+V+W for (b,h),V,W in zip(U,C,D)]
    G.extend([list(w)+t+z for w,t,z in zip(zip(*C),A,E)])
    G.extend([list(w)+list(z)+t for w,t,z in zip(zip(*D),B,zip(*E))])
    return G
@cache
def allmat(m,a,kind):
    if kind=='joint':
        assert a>m
        return joined(m,a)
    return mat(m,a,kind)[1]
def joincuts(m,rays):
    for a,kind,w in rays:
        assert (a==m and kind=='up') or (m<a<15 and kind=='joint')
        G=allmat(m,a,kind)
        assert len(G)==len(w) and all(type(x)==int for x in w)
        yield plus(*[(-x*y,R)for x,row in zip(w,G) for y,R in zip(w,row)if x*y])
