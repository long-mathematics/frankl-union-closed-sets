"""Charge complete edges in up to three directions and retain the empty output."""
import single,forest as original,newforest as forest
from single import S,step,phi0,L,K,el,logbot,roof,mul,up,table,HB,chord,isqrt,lru_cache
def fifth(n):
    a=0;b=1<<((n.bit_length()+4)//5)
    while a+1<b:
        c=(a+b)//2
        if c**5<=n:a=c
        else:b=c
    return a
def saving(x):
    a=isqrt(isqrt(x**5//S))+1
    return (S+x-fifth((S+a)**4*S)-1)//2
SV=table(saving)
def test():
    single.test()
    import light
    light.test()
    original.run()
    forest.run()
def cover(box,arr,terms,N,f,pad,c2,need,end,marks):
    if box[2]>0:
        from bounds import eu
        z=up(S**3,433*(box[2]*step)**2)
        y=el(arr[0]+sum(arr[8:]))
        credit=max(mul(S-eu(-j*100*step),y)-roof(j*100*step,z) for j in range(31))
        need-=credit//end
        if need<=0:return 4
    result=previous(box,arr,terms,N,f,pad,c2,need,end,marks)
    if result:return result
    return 5 if extra(box,arr,terms,N,f,pad,c2,need,end,marks) else False
def previous(box,arr,terms,N,f,pad,c2,need,end,marks):
    if single.cover(box,arr,terms,N,f,pad,c2,need,end):return 2
    p,q,h,k,w,y=box
    if p<370 or q>410 or need>=61*S//10000:return False
    if marks==15 and logbot(end*k*step)+10000+roof(L,q*step)+roof(K,y*step)>5938*step:return False
    final=514 if q<=406 and logbot(end*k*step)+10000+roof(L,q*step)+roof(K,y*step)<=5878*step else 510
    # Three or more high bits
    budget=end*need
    base=max(0,budget-mul(381*step,420*step)*S//(k*step))
    if base>=end*forest.G:return False
    for d,share in [(440,46),(final,54)]:
        coeff=(9*mul(381*step,d*step)-roof(phi0+1,(1000-p)*step))//10
        if coeff<=0:return False
        if not charge(box,arr,terms,N,f,pad,c2,up(base*share,100),coeff,d):return False
    if need<forest.G:
        if all(charge(box,arr,terms,N,f,pad,c2,up(budget*share,100),(9*mul(381*step,d*step)-roof(phi0+1,(1000-p)*step))//10,d) for d,share in [(440,46),(final,54)]):return 3
    for d,share in [(521,49),(548,51)]:
        coeff=(9*mul(381*step,d*step)-roof(phi0+1,(1000-p)*step))//10
        if coeff<=0:return False
        if not charge(box,arr,terms,N,f,pad,c2,up(budget*share,100),coeff,d):return False
    return 3
def charge(box,arr,terms,N,f,pad,c2,goal,coeff,direction,limit=None,ways=2):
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
        return 2*chord(Y,Z,SV)//ways+mul(current,chord(X,W,HB))
    def check(a,b,l,h):
        c=a+l
        if c>S:return True
        d=min(S,b+h)
        v=cost(a,min(b,S-l),c,d)
        if v>=target:return True
        if b-a<=S//100000 or b-a<h-l:return False
        mid=(a+b)//2
        return check(a,mid,l,h) and check(mid,b,l,h)
    todo=[(0,(limit or (125 if direction in (521,548) else 285))*step)]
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


def extra(box,arr,terms,N,f,pad,c2,need,end,marks):
    from light import cutoff
    p,q,h,k,w,y=box
    if p<370 or q>410 or need>=cutoff:return False
    if logbot(end*k*step)+10000+roof(L,q*step)+roof(K,y*step)>5938*step:return False
    lam=roof(phi0+1,(1000-p)*step)
    def pay(budget,d,share,limit,ways=2):
        den=ways*5
        coeff=((den-1)*mul(381*step,d*step)-lam)//den
        if coeff<=0:return False
        return charge(box,arr,terms,N,f,pad,c2,up(budget*share,100),coeff,d,limit,ways)
    budget=end*need
    base=max(0,budget-mul(381*step,420*step)*S//(k*step))
    if base>=end*forest.G:return False
    if not (pay(base,440,46,285) and pay(base,510,54,285)):return False
    # Third reveal before selected pair, d >= 1/(m h); for d below .39
    # paired entropy <=.035 so b >= .305(.590-d)-.035.
    lo=S*S//(end*k*step)
    if lo>390*step:return False
    bonus=end*min(mul(mul(381*step,d),mul(305*step,590*step-d)-35*step)for d in (lo,390*step))
    if not (pay(budget-bonus,521,49,125) and pay(budget-bonus,548,51,125)):return False
    if not (pay(budget,390,30,167,3) and pay(budget,521,34,125,3) and pay(budget,548,36,125,3)):return False
    return 3
