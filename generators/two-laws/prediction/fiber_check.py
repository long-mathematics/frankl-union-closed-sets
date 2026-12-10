"""Combining linear entropy and edge fibers. Requires linear.py and verify.py."""
from linear import *
def type_prices(d,k,prices,rows):
    T=len(rows)
    assert len(prices)==d+2
    pp=[Q(v,10**7) for v in prices]
    assert min(pp[-3:])>=0 and pp[-1]>0
    e=[[Q(i==j) for j in range(d)] for i in range(d)]
    tables=[polys(d,row) for row in rows]
    out={}
    for bit in (0,1):
        for h in range(1-bit,k+1):
            vals=[]
            for j in range(1,d):
                x=[Q(k-h,k)*e[j][i]+Q(h,k)*e[0][i] for i in range(d)]
                A=[(d-i)*x[i-1] if bit else -i*x[i] for i in range(1,d)]
                loss=Q(0)
                for v,F in enumerate(tables):
                    a,b=Q(v,T),Q(v+1,T)
                    f=[sum(x[i]*F[i][0][r] for i in (0,j)) for r in range(d)]
                    mu=mean(f,a,b)
                    var=mean(mul(f,f),a,b)-mu**2
                    for i in (0,j):
                        g,G=F[i]
                        var+=x[i]*(mean(G,a,b)-mean(mul(g,g),a,b))/k
                    assert var>=0
                    loss+=(softhi(mu)-bit*mu+var/8)/T
                vals.append(loss-sum(u*v for u,v in zip(A,pp)))
            out[bit,h]=max(vals)
    return out,pp[-3:]

def fiber_upper(d,k,prices,rows):
    V,(alpha,beta,w)=type_prices(d,k,prices,rows)
    scores=[]
    for b in range(k+1):
        for r in ([k] if not b else range(k-b+1)):
            for h in range(0 if b<=1 else -1,r+1):
                levels=[0]*(k+1)
                levels[0]=1
                for j in range(int(b==0),h+1):
                    levels[b+j]=comb(r,j)
                N=sum(levels)
                P=1-Q(sum(j*v for j,v in enumerate(levels)),N*k)
                L=Q((N-1-int(b==1))*b,N*k)
                add=1-P-L
                M=P-add
                cap=Q((r+b*int(b>1) if b else 0)*d,N*k)
                near=Q((levels[1]+int(b==1))*d,N*k)
                pred=(V[1,b]+sum(levels[j]*V[0,j] for j in range(1,k+1)))/N
                scores.append(pred-alpha*(cap-M)-beta*(2*add-near)-w*(P-Q(1,2)))
    return max(scores),w
if __name__=='__main__':
    print(' d   k    t      lower     upper     mean >')
    for d,k,T,prices,rows in json.loads(Path(__file__).with_name('fiber_scores.json').read_text()):
        L=low(d,k,Q(T,1000))
        U,w=fiber_upper(d,k,prices,rows)
        count=-((-(L-U)*10**5)//w)-1+50000
        assert 10**5*(L-U)>w*(count-50000)
        print('%2d  %2d  .%03d   .%06d   .%06d   .%05d' %
              (d,k,T,L*10**6//1,-((-U*10**6)//1),count),flush=True)
        assert L>U
