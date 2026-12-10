"""Exact comparisons for regular linear systems. Requires verify.py."""
from verify import Q,comb,ln,ceilq,mean,addterm,mul,softhi,upper,Path,json
if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def Fhi(a,b):
    return a*ln(ceilq(1+b/a))[1]+b*ln(ceilq(1+a/b))[1]

def low(d,k,t):
    n=d-1
    q=1-t**n
    rho=(t*(1-t**(n-1))/q)**n
    B=n*t**n*q**(k-1)*sum((1-rho)**j for j in range(k))
    # Jensen on each interval. The second mass bound is affine.
    a=t*q**k
    M=32
    loss=sum(Fhi(a,(1-t)*(q**k+B*Q(2*i+1,2*M))) for i in range(M))/M
    return t*ln(1/t)[0]+(1-t)*ln(1/(1-t))[0]-loss

def polys(d,zrow):
    n=d-1
    Z={(i,j):Q(v,1000) for (i,j),v in zip(
        [(i,j) for i in range(d) for j in range(d-i)],zrow)}
    assert len(zrow)==d*(d+1)//2
    out=[]
    for j in range(d):
        f,g=[Q(0)]*d,[Q(0)]*d
        for i in range(j+1):
            for h in range(n-j+1):
                c=comb(j,i)*comb(n-j,h)
                addterm(f,c*Z[i,h],i+h,n-i-h)
                addterm(g,c*Z[i,h]**2,i+h,n-i-h)
        out.append((f,g))
    return out

def priced(d,k,prices,rows):
    K=len(rows)
    assert len(prices)==d
    pp=[Q(v,10**7) for v in prices]
    w=-pp[-1]
    assert w>0
    e=[[Q(i==j) for j in range(d)] for i in range(d)]
    vals=[]
    tables=[polys(d,row) for row in rows]
    for bit in (0,1):
        h=Q(1-bit,k)
        for j in range(d):
            x=[(1-h)*e[j][i]+h*e[0][i] for i in range(d)]
            A=[(d-i)*x[i-1] if bit else -i*x[i] for i in range(1,d)]
            loss=Q(0)
            for v,T in enumerate(tables):
                a,b=Q(v,K),Q(v+1,K)
                f=[sum(x[i]*T[i][0][r] for i in range(d)) for r in range(d)]
                mu=mean(f,a,b)
                var=mean(mul(f,f),a,b)-mu**2
                for i in range(d):
                    if x[i]:
                        g,G=T[i]
                        var+=x[i]*(mean(G,a,b)-mean(mul(g,g),a,b))/k
                assert var>=0
                loss+=(softhi(mu)-bit*mu+var/8)/K
            vals.append(loss-sum(u*v for u,v in zip(A,pp))+w*((1-bit)*x[0]-Q(1,2)))
    return max(vals),w

if __name__=='__main__':
    print(' d     k     t      lower     upper     mean >')
    for d,k,T,prices,rows in json.loads(Path(__file__).with_name('linear_scores.json').read_text()):
        L=low(d,k,Q(T,1000))
        if prices:
            U,w=priced(d,k,prices,rows)
        else:
            A,B=upper(d,k,rows)
            assert B>A
            U,w=(A+B)/2,B-A
        count=-((-(L-U)*10**5)//w)-1+50000
        assert 10**5*(L-U)>w*(count-50000)
        print('%2d  %s%2d   .%03d   .%06d   .%06d   .%05d' %
              (d,' =' if prices else '>=',k,T,L*10**6//1,-((-U*10**6)//1),count))
        assert L>U
