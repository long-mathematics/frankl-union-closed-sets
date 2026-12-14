"""Joint output entropy of two or three final coordinates."""
import single,forest as original,newforest as forest
from single import S,step,phi0,L,K,el,logbot,roof,mul,up,table,HB,chord,isqrt,lru_cache
def nth(x,n):
    a=0;b=1<<((x.bit_length()+n-1)//n)
    while a+1<b:
        c=(a+b)//2
        if c**n<=x:a=c
        else:b=c
    return a
def saving(x):
    a=nth(x**10//S,9)+1
    return (S+x-nth((S+a)**9*S,10)-1)*965//1000
SV=table(saving)
def test():
    assert mul(400*step,single.binary(600*S//400))>673*step
    assert 2*93**10<100**10
    single.test()
    import light
    light.test()
    original.run()
    forest.run()
    import mid,strong
    mid.run()
    strong.test()
def cover(box,arr,terms,N,f,pad,c2,need,end,marks):
    if box[2]>0:
        from bounds import eu
        z=up(S**3,471*(box[2]*step)**2)
        y=el(arr[0]+sum(arr[8:]))
        credit=max(mul(S-eu(-j*100*step),y)-roof(j*100*step,z) for j in range(31))
        need-=credit//end
        if need<=0:return 4
    result=previous(box,arr,terms,N,f,pad,c2,need,end,marks)
    if result:return result
    return extra(box,arr,terms,N,f,pad,c2,need,end,marks) or extra(box,arr,terms,N,f,pad,c2,need,end,marks,True)
def previous(box,arr,terms,N,f,pad,c2,need,end,marks):
    if single.cover(box,arr,terms,N,f,pad,c2,need,end):return 2
    p,q,h,k,w,y=box
    if p<370 or q>410 or need>=61*S//10000:return False
    if marks==15 and p-box[5]<150 and logbot(end*k*step)+10000+roof(L,q*step)+roof(K,y*step)>(5953 if p>=400 else 5938)*step:return False
    final=514 if q<=406 and p-box[5]>=150 or q<=406 and logbot(end*k*step)+10000+roof(L,q*step)+roof(K,y*step)<=5878*step else 510
    # Three or more high bits
    budget=end*need
    base=max(0,budget-mul(381*step,395*step)*S//(k*step))
    if base>=end*forest.G:return False
    for d,share in [(440,46),(final,54)]:
        coeff=(9*mul(381*step,d*step)-roof(phi0+1,(1000-p)*step))//10
        if coeff<=0:return False
        if not charge(box,arr,terms,N,f,pad,c2,up(base*share,100),coeff,d):return False
    if need<forest.G:
        if all(charge(box,arr,terms,N,f,pad,c2,up(budget*share,100),(9*mul(381*step,d*step)-roof(phi0+1,(1000-p)*step))//10,d) for d,share in [(440,46),(final,54)]):return 3
    return False
def charge(box,arr,terms,N,f,pad,c2,goal,coeff,direction,limit=None,ways=2,start=0):
    k=box[3]
    C,A,B,t,z,u,v,r,*beta=arr
    active=[(w,b)for w,(b,_,_)in zip(beta,terms) if w]
    @lru_cache(None)
    def lower(a,b):
        def poly(x):return mul(A,x)-roof(B,roof(x,x))
        P=C+min(poly(a),poly(b))+sum(mul(w,el(-j*b) if j>0 else (S-b)**(-j)//S**(-j-1))for w,j in active)
        X=el(-roof(L,b)-roof(K,roof(b,b)))
        return el(P),X*S//(k*step)
    def cost(a,b,c,d):
        Y,X=lower(a,b);Z,W=lower(c,d)
        return (chord(Y,Z,SV) if ways==2 else 96*chord(Y,Z,SV)//100)+mul(current,chord(X,W,HB))
    maxgrid=max(f)
    @lru_cache(None)
    def slack(a,b):
        lo=a*N//S;hi=up(b*N,S)
        return (maxgrid-max(f[lo:hi+1]))//ways
    def check(a,b,l,h):
        c=a+l
        if c>S:return True
        d=min(S,b+h)
        v=cost(a,min(b,S-l),c,d)+slack(a,min(b,S-l))
        if v>=target:return True
        if b-a<=S//100000 or b-a<h-l:return False
        mid=(a+b)//2
        return check(a,mid,l,h) and check(mid,b,l,h)
    todo=[(start*step,(limit or (125 if direction in (521,548) else 285))*step)]
    while todo:
        l,h=todo.pop()
        current=coeff
        if direction in (510,514) and h<=150*step:current+=(9*mul(381*step,35*step))//10
        # On this interval the adjusted value at M_i is bounded by a local grid maximum.
        j=(S-h)*N//S;last=up((S-l)*N,S)
        credit=c2-pad-max(f[i]-r*(N-i)//N for i in range(j,last+1))
        target=up(goal-cost(S-h,S-l,S,S)-credit,4)
        if target<=0 or check(0,S-l,l,h):continue
        if h-l<=S//10000:return False
        mid=(l+h)//2
        todo.extend([(l,mid),(mid,h)])
    return True


def extra(box,arr,terms,N,f,pad,c2,need,end,marks,central=False):
    import mid,light,strong
    cutoff=strong.cutoff if central else light.cutoff
    check=mid if central else forest
    Q=595 if central else 590
    p,q,h,k,w,y=box
    if p<370 or q>1000-Q or need>=cutoff:return False
    if p-y<150 and logbot(end*k*step)+10000+roof(L,q*step)+roof(K,y*step)>((5920 if central else 5938)+(15 if p>=400 else 0))*step:return False
    lam=roof(phi0+1,(1000-p)*step)
    def pay(budget,d,share,limit,ways=2):
        den=10
        coeff=((den-1)*mul(381*step,d*step)-lam)//den
        if coeff<=0:return False
        return charge(box,arr,terms,N,f,pad,c2,up(budget*share,100),coeff,d,limit,ways)
    budget=end*need
    import high
    base=max(0,budget-max(high.fixed(q,k,end),high.bound(q,k,N,f,arr[7],c2,pad,need)))
    if base>=end*check.G:return False
    def pairs():
        bins=[(0,125),(125,160),(160,195),(195,235),(235,285)]
        @lru_cache(None)
        def piece(d,l,h,j):
            coeff=(9*mul(381*step,d*step)-lam)//10
            return charge(box,arr,terms,N,f,pad,c2,up(base*j,100),coeff,0,h,2,l)
        for a,b in bins:
            for x,y in bins:
                final=(Q*step-up(30*step*S,check.f(y*step)))//step
                pen=440
                if b+y<=405:
                    pen=max(pen,min(final,Q-check.error(b+y)//step))
                if not any(piece(pen,a,b,j) and piece(final,x,y,100-j)
                           for j in (48,49,47,46,50,45,51,44,52,43,53,42,54,41,55,40,56)):return False
        return True
    if not (pay(base,440,46,285) and pay(base,510,54,285)) and not pairs():return False
    if central:
        if not (pay(base,530,48,143) and pay(base,575,52,143)):return False
        bonus=end*min(mul(mul(381*step,d),mul(354*step,595*step-d)-40*step)for d in (55*step,420*step))
        if not (pay(budget-bonus,525,49,125) and pay(budget-bonus,541,51,125)):return False
        if not (pay(budget,420,29,125,3) and pay(budget,525,35,125,3) and pay(budget,541,36,125,3)):return False
        return 6
    if not (pay(base,526,48,143) and pay(base,570,52,143)):return False
    bonus=end*min(mul(mul(381*step,d),mul(305*step,Q*step-d)-38*step)for d in (55*step,420*step))
    if not (pay(budget-bonus,516,49,125) and pay(budget-bonus,540,51,125)):return False
    if not (pay(budget,420,29,125,3) and pay(budget,516,35,125,3) and pay(budget,540,36,125,3)):return False
    return 5
