"""Three-bit transfer for the fixed price on the test box."""
from transfer import S, up, exp_lo

def check():
    # The tuple gives (A, B, C, D, E) at scale 10^5.
    A,B,C,D,E = [v*S//100000 for v in (1436000,5144800,6810300,5908,1729100)]
    def fields(x):
        g=(178*x+327*x*x//S)//100
        p=-503412113*S//10**8+14484426*x//10**6-303*x*x//(100*S)
        p+=229702030*(S-x)**14//(10**8*S**13)+141274425*(S-x)**16//(10**8*S**15)
        return g,p
    n=5000
    data=[]
    peak=0
    for i in range(n):
        a=i*S//n
        b=(i+1)*S//n
        l,p=fields(a)
        h,q=fields(b)
        linear=A+up(B*b,S)-C*a*a//(S*S)
        tol=up(900*S,8*n*n)+20
        assert min(p,q)-tol > -9*S and max(p,q)+tol < 9*S
        fl=exp_lo(-h-2)
        fu=up(S*S,exp_lo(l))
        data.append((min(p,q)-tol,max(p,q)+tol,fl,fu,linear))
        peak=max(peak,linear+up(D*S,fl))
    print("Peak",peak)
    assert 722*(peak+50*S//1000)<=579*32*S
    best=1000*S
    for k in range(-200,201):
        T=k*S//20
        Q=[[10000*S]*2 for _ in range(4)]
        for l,h,fl,fu,linear in data:
            r=l+T if l+T>0 else min(0,h+T)
            c=9*max(0,exp_lo(r)-S-r)-linear
            for j in range(4):
                for e in range(2):
                    g=c+e*(3-j)*965*S//100
                    Q[j][e]=min(Q[j][e],g*(fl if g>=0 else fu)//S-D)
                c+=E
        z=0
        for j,(a,b) in enumerate(Q):
            if b<j*z:raise AssertionError((k,j,b-j*z))
            best=min(best,b-j*z)
            if j<3:z=max(0,up(j*z-a,3-j))
    print('Minimum slack in units of 1e-12',best)
    assert (25**2)*100000<33*2*1000*975
    gain=A+(B*405-C*179-E*3*406)//1000+D*1000//222-9*33*S//100000-up((A+D)*1000,579*221)
    print('Scaled additional gain in units of 1e-12',gain)
    return gain
