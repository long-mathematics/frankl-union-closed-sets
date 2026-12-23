"""Transport along a marked center and then along its chosen leaf."""
from limits import cap,comb,plus
from fractions import Fraction
from hostcuts import integer
def transport(lo):
    def classes(a):
        return [(d,t) for d in range(16-a)for t in range((cap(a-1,a) if a>3 else 0)+1)]
    def count(tag,a,f):
        return {(tag,a,d,t):3*comb(15,a) for d,t in classes(a) if f(d,t)}
    def U(a,f):return count(312,a,f)
    def S(a,f):return count(315,a,f)
    def V(a,f):return count(314,a,f)
    anypair=lambda d,t:True
    excess={():75,(14,):-75}
    terms=[]
    for a in range(3,15):
        # Center edges lead to splits, each split leads to a removable leaf.
        for h in range(1,16-a):
            yield plus((1,U(a,lambda d,t:d>=h)),(-1,S(a+1,lambda d,t:d>=h and t>=1)))
            yield plus((1,S(a,lambda d,t:d>=h)),(-1,V(a+1,lambda d,t:d>=h-1 and t>=1)))
        line=plus(*[(t,S(a+1,lambda i,j:j==t)) for t in range(1,a+2)],
                  *[(1-d,S(a,lambda i,j:i==d))for d in range(2,16-a)],
                  (-1,U(a,lambda d,t:d>=1)))
        yield line
        yield plus((-1,line))
        if a<14:
            yield plus(*[(d-1,U(a,lambda i,j:i==d))for d in range(2,16-a)],
                       *[(-t,U(a+1,lambda i,j:j==t and i>=1)) for t in range(1,a+2)])
        yield S(a,lambda d,t:d==0)
        for h in range(1,a+1):
            yield plus((1,S(a,lambda d,t:t>=h)),(-1,V(a+1,lambda d,t:t>=h)))
            # Each predecessor of a split except the center removal is another split.
            if a>=4:
                yield plus(*[(t-1,S(a,lambda d,j:j==t))for t in range(h,a+1)],
                           *[(-(d-1),S(a-1,lambda i,t:i==d)) for d in range(2,17-a)])
        for h in range(1,15-a):
            # j-fold extensions via all marked directions except the chosen leaf
            yield plus(*[(comb(d-1,h),S(a,lambda i,t:i==d))for d in range(h+1,16-a)],
                       (-comb(a+h-1,h),S(a+h,anypair)))
        for d,t in classes(a):
            if not d:continue
            forced=max(5,((lo+1)+(1<<a)-1)//(1<<a),(1<<(d-1))+max(0,t-1))
            terms.append((Fraction(-5,forced),{(315,a,d,t):3*comb(15,a)}))
    yield integer(plus((1,excess),*terms))
    yield plus((1,excess),*[(-1,U(a,lambda d,t:d>=1))for a in range(3,15)])
