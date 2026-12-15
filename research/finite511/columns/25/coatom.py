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
    assert 86*381*440>14*1020000
    assert check3(25,590,44*step//10,[12100,6300,2000],5368,450)==[66,89,185]
    assert check3(25,540,44*step//10,[10100,4400],5740,440)==[72,110]
    assert 86*381*420>14*955000
    assert check3(25,567,35*step//10,[11400,5850,1600],5406,420)==[68,92,219]
    for a,b,t in [(370,410,1029),(410,433,990)]:
        for p in (a,b):
            for d in (150,p):
                assert sum(eta(x*step)for x in (p-d,d,d,1000-p-d))>t*step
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
    # Round (sum v_i^(50/43))^(43/50) upwards, with fixed-point scaling
    u=sum(rootup(up(x**50,S**7),43) for x in v)
    return sum(v)-rootup(u**43*S**7,50)
def coatom(box,arr,scale,marks,need):
    if marks<25 or box[0]<370*scale or box[1]>460*scale or need>=44*step//10:return False
    if box[1]<=410*scale and box[0]-box[5]>=150*scale:
        widths=[66,89,185]
    else:widths=[72,110]
    if credit(*arr[:3],widths)>599*need:return True
    if 410*scale<=box[0] and box[1]<=433*scale and box[0]-box[5]>=150*scale and need<35*step//10:
        return credit(*arr[:3],[68,92,219])>599*need
    return False
