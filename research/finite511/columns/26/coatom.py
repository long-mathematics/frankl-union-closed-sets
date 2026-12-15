from bounds import *
def binary(x):
    return mul(S+x,logbot(S+x))-roof(x,logbot(x)+10000)
def f(w):
    t=w*step
    return binary(el(-roof(L+2*K,t)+mul(K,mul(t,t))))
def check3(n,q,goal,Ds,hs=5740,margin=475):
    # For each additional column use entropy cost b + k*w.
    # W bounds the total weight selected so far. Bin y=w+actual_weight/N.
    W=0
    widths=[]
    for j,k in enumerate(Ds):
        N=n-3-j
        width=up(hs*1000+k*1000,N*k)
        base=q*step
        if j:
            eta=f(W)*S//(S+eu(-roof(L+2*K,W*step)+mul(K,mul(W*step,W*step))))
            base-=up(goal*S*S,mul(381*step,margin*step)*eta)
        rad=up((N-1)*W,N)
        for t in range(1,width+1):
            upper=(hs*step+k*step)*1//N+1-k*(t-1)*step//1000
            ff=f(t+rad)
            low=up(goal*S,mul(381*step,margin*step))
            def gain(x):return mul(mul(381*step,x),base-up(x*S,ff))
            if (upper>=low and gain(upper)<=goal) or base-up(low*S,ff)<margin*step:
                raise AssertionError((j,t,upper,base,ff))
        W=width+rad
        widths.append(width)
    return widths
def constants():
    assert logbot(599*S)+10000<6396*step
    for p in [370,460]:
        assert mul(p*step,binary((1000-p)*S//p))>658*step
    assert 6396-658<=5740
    assert (phi0+1)*630<1020*S
    assert (phi0+1)*590<955*S
    assert 85*381*475>15*1020000
    assert 85*381*450>15*955000
    assert check3(26,590,4*step,[12300,6650,2300])==[64,85,167]
    assert check3(26,540,4*step,[10900,5350],margin=450)==[67,95]
    assert check3(26,568,4*step,[10900,5350],margin=475)==[67,95]
def rootup(x,k):
    a,b=0,1<<((x.bit_length()+k-1)//k)
    while a+1<b:
        c=(a+b)//2
        if c**k<x:a=c
        else:b=c
    return b
def credit(C,A,B,widths):
    def value(x):
        return el(C+mul(A,x)-roof(B,roof(x,x)))
    v=[min(value(S),value(S-w*step))for w in [0]+widths]
    # Round (sum v_i^(20/17))^(17/20) upwards, with fixed-point scaling
    u=sum(rootup(up(x**20,S**3),17) for x in v)
    return sum(v)-rootup(u**17*S**3,20)
def coatom(box,arr,scale,marks,need):
    if marks<26 or box[0]<370*scale or box[1]>460*scale or need>=4*step:return False
    if box[1]<=410*scale:
        widths=[64,85,167]
    elif box[0]>=410*scale or box[1]<=432*scale:
        widths=[67,95]
    else:return False
    return credit(*arr[:3],widths)>599*need
