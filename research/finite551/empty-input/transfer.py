"""Directed integer check of the four-bit empty-input estimate."""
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
