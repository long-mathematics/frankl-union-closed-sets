"""Directed integer check of the four-bit estimate after collapsing a low bit."""
S=10**12
def up(a,b):return -(-a//b)
def exp_lo(x):
    # (1+x/2^38)^(2^38) with rounding at scale S^3
    m=S**3
    r=m+(x*S*S//(1<<38))
    assert r>0
    for _ in range(38):
        r=r*r//m
    return r//(S*S)
from bisect import bisect_left,bisect_right
def lower(x):return exp_lo(x*S//100)
def upper(x):return up(S*S,lower(-x))
gap={i:max(0,lower(i)-S-i*S//100)for i in range(-2100,2101)}
levels=[lower(i) for i in range(-1000,1001)]
levels_hi=[upper(i) for i in range(-1000,1001)]
assert levels==sorted(levels) and levels_hi==sorted(levels_hi)
def mixed(data):
    # Two scores in increasing order at distance at most .200.
    unit=5
    bins=[]
    for i in range(0,1000,unit):
        block=data[i:i+unit]
        f=min(t[2] for t in block)
        g=max(t[3] for t in block)
        y=min(t[2]*exp_lo(t[0])//S for t in block)
        z=max(up(t[3]*S,exp_lo(-t[1])) for t in block)
        v=max((t[3] if t[4]>=0 else t[2])*t[4]for t in block)
        bins.append((f,g,y,z,up(v,S)))
    ans=[]
    for i,(a,b,y,z,v) in enumerate(bins):
        for c,d,r,t,w in bins[i:i+200//unit+2]:
            f=a+c;g=b+d
            lo=bisect_right(levels_hi,(y+r)*933*S//(1000*g))-1001
            hi=bisect_left(levels,up((z+t)*S,f))-1000
            assert -1000<=lo<=hi<=1000
            entropy=2772*a*c//(1000*f)
            price=579*60*entropy//1000-v-w-156*S//1000
            ans.append((lo,hi,f,g,price))
    return ans
def check():
    A=15570
    step=S//1000
    def fields(x):
        g=(178*x+327*x*x//S)//100
        P=-503412113*S//10**8+14484426*x//10**6-303*x*x//(100*S)
        P+=229702030*(S-x)**14//(10**8*S**13)+141274425*(S-x)**16//(10**8*S**15)
        return g,P
    def base(i):
        a=i*step;b=a+step
        l,p=fields(a);h,q=fields(b)
        # The absolute second derivative of log(Y/F) is at most 900.
        return (min(p,q)-120000000,max(p,q)+120000000,exp_lo(-h-2),up(S*S,exp_lo(l)),A*S//1000+462*b//10-61*a*a//S)
    data=[base(i)for i in range(1000)]
    assert min(x[0]for x in data)>-10*S and max(x[1]for x in data)<10*S
    pairs=mixed(data)
    best=1000*S
    for k in range(-100,101):
        T=k*S//10
        Q=[[10000*S]*2 for _ in range(5)]
        for l,h,fl,fu,linear in data:
            r=l+T if l+T>0 else min(0,h+T)
            c=9*max(0,exp_lo(r)-S-r)-linear
            for j in range(5):
                for e in range(2):
                    g=c+e*(4-j)*72375*S//10000
                    Q[j][e]=min(Q[j][e],g*(fl if g>=0 else fu)//S-78*S//1000)
                c+=13067*S//1000
        # Two-member groups. All quantities inside are in units S.
        for l,h,a,_,v in pairs:
            r=l+10*k if l+10*k>0 else min(0,h+10*k)
            cost=v+9*gap[r]*a//S
            for j in range(5):
                Q[j][0]=min(Q[j][0],cost)
                Q[j][1]=min(Q[j][1],cost+72375*(4-j)*a//10000)
                cost+=13067*a//1000
        z=0
        for j,(a,b) in enumerate(Q):
            if b<j*z:raise AssertionError((k,j,b-j*z))
            best=min(best,b-j*z)
            if j<4:z=max(0,up(j*z-a,4-j))
    print('Minimum slack in units of 1e-12',best)
    # Bound exp(r)-1-r for |r| <= .05 by the series.
    assert (50**2)*10000 < 14*2*1000*950
    gain=A*step+462*405*step//10-61*179*step+78*S//222-13067*4*406*step//1000-9*14*S//10000-up(579*50*S,599*222)
    print('Scaled additional gain in units of 1e-12',gain)
    return gain
