#!/usr/bin/env python3
"""Rigorous interval verifier for the full-kernel Example 4 theorem.

The script uses only Python's standard-library ``decimal`` module.
Transcendental functions are evaluated at guard precision and then enlarged
by one representable 55-digit number in each outward direction.  Algebraic
interval operations use directed rounding.

The verifier certifies only the compact inequalities.  The surrounding
analytic reductions are stated in the accompanying manuscript.
"""
from decimal import (
    Decimal as D, Context, localcontext,
    ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_EVEN, setcontext,
)

P = 55
G = 30
LOW = Context(prec=P, rounding=ROUND_FLOOR, Emin=-999999999, Emax=999999999)
UP = Context(prec=P, rounding=ROUND_CEILING, Emin=-999999999, Emax=999999999)
NEAR = Context(prec=P+G, rounding=ROUND_HALF_EVEN, Emin=-999999999, Emax=999999999)
# All stray scalar arithmetic (midpoints, exact complements, and widths) is
# performed at guard precision rather than Decimal's 28-digit default.
setcontext(NEAR.copy())

ZERO=D(0); ONE=D(1); TWO=D(2); HALF=D('0.5')
QCOEF=D('0.6494')      # strictly below 8 J_*
CUP=D('4.27')          # strictly above C_* = ln2/(2J_*)
ALOC=D('0.685'); BLOC=D('0.697')
QLO=D('0.6909'); QHI=D('0.691')
QSTAR_LO=D('0.6909077387254077545572611165046429183807812349958')
QSTAR_HI=D('0.6909077387254077545572611165046429183807812349960')


def loadd(a,b):
    with localcontext(LOW): return a+b

def hiadd(a,b):
    with localcontext(UP): return a+b

def losub(a,b):
    with localcontext(LOW): return a-b

def hisub(a,b):
    with localcontext(UP): return a-b

def lomul(a,b):
    with localcontext(LOW): return a*b

def himul(a,b):
    with localcontext(UP): return a*b

def lodiv(a,b):
    with localcontext(LOW): return a/b

def hidiv(a,b):
    with localcontext(UP): return a/b


def trans_bounds(x, kind):
    if kind != 'exp': assert x > 0
    with localcontext(NEAR):
        if kind == 'ln': y = x.ln()
        elif kind == 'sqrt': y = x.sqrt()
        elif kind == 'exp': y = x.exp()
        else: raise ValueError(kind)
    with localcontext(LOW): yl = +y
    with localcontext(UP): yh = +y
    # Guard precision is much finer than the final ulp. One outward ulp is ample.
    return yl.next_minus(LOW), yh.next_plus(UP)


class I:
    __slots__=('lo','hi')
    def __init__(self, lo, hi=None):
        self.lo = lo if isinstance(lo,D) else D(str(lo))
        self.hi = self.lo if hi is None else (hi if isinstance(hi,D) else D(str(hi)))
        assert self.lo <= self.hi
    def __add__(self,o):
        o=iv(o); return I(loadd(self.lo,o.lo),hiadd(self.hi,o.hi))
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo)
    def __sub__(self,o): return self+(-iv(o))
    def __rsub__(self,o): return iv(o)-self
    def __mul__(self,o):
        o=iv(o)
        valslo=[lomul(self.lo,o.lo),lomul(self.lo,o.hi),lomul(self.hi,o.lo),lomul(self.hi,o.hi)]
        valshi=[himul(self.lo,o.lo),himul(self.lo,o.hi),himul(self.hi,o.lo),himul(self.hi,o.hi)]
        return I(min(valslo),max(valshi))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=iv(o); assert not (o.lo <= 0 <= o.hi)
        if o.lo > 0:
            rec=I(lodiv(ONE,o.hi),hidiv(ONE,o.lo))
        else:
            rec=I(lodiv(ONE,o.hi),hidiv(ONE,o.lo))
        return self*rec
    def __rtruediv__(self,o): return iv(o)/self
    def sq(self):
        if self.lo >= 0: return I(lomul(self.lo,self.lo),himul(self.hi,self.hi))
        if self.hi <= 0: return I(lomul(self.hi,self.hi),himul(self.lo,self.lo))
        return I(0,max(himul(self.lo,self.lo),himul(self.hi,self.hi)))
    def sqrt(self):
        assert self.lo >= 0
        ll,_=trans_bounds(self.lo,'sqrt') if self.lo>0 else (ZERO,ZERO)
        _,hh=trans_bounds(self.hi,'sqrt') if self.hi>0 else (ZERO,ZERO)
        return I(max(ZERO,ll),hh)
    def exp(self):
        ll,_=trans_bounds(self.lo,'exp'); _,hh=trans_bounds(self.hi,'exp')
        return I(ll,hh)
    def width(self): return self.hi-self.lo


def iv(x): return x if isinstance(x,I) else I(x)

def hull(*xs): return I(min(x.lo for x in xs),max(x.hi for x in xs))

def absmax(x): return max(abs(x.lo),abs(x.hi))

def intersect(x,lo,hi):
    return I(max(x.lo,D(str(lo))),min(x.hi,D(str(hi))))


def ln_point(x): return I(*trans_bounds(x,'ln'))

def h_point(x):
    # exact enclosure at a point x in [0,1]
    if x == 0 or x == 1: return I(0)
    lx=ln_point(x); l1=ln_point(ONE-x)
    return -(I(x)*lx + I(ONE-x)*l1)

LN2 = h_point(HALF)
SQ2 = I(2).sqrt()
SINV = I(1)/SQ2
SLO, SHI = SINV.lo, SINV.hi


def h_range(x):
    assert 0 <= x.lo <= x.hi <= 1
    hl=h_point(x.lo); hh=h_point(x.hi)
    lo=min(hl.lo,hh.lo)
    hi=max(hl.hi,hh.hi)
    if x.lo <= HALF <= x.hi: hi=max(hi,LN2.hi)
    return I(lo,hi)


def hp_range(x):
    # h'(x)=ln((1-x)/x), decreasing, for 0<x<1
    assert 0 < x.lo <= x.hi < 1
    lratio=lodiv(ONE-x.hi,x.hi); uratio=hidiv(ONE-x.lo,x.lo)
    ll,_=trans_bounds(lratio,'ln'); _,hh=trans_bounds(uratio,'ln')
    return I(ll,hh)


def J_point(x):
    return I(x)*h_point(x) - I('0.5')*h_point(x*x)


def map_piece(piece,T):
    if piece=='L':
        # compact low piece [0.1,0.5]
        return I('0.1')+I('0.4')*T, I(1), I('0.4'), I(0)
    if piece=='M':
        t2=T.sq(); Rt=((t2-I(1)).sq()+I(1)).sqrt(); d=t2+Rt
        X=I(1)/d
        X=I(max(HALF,X.lo),min(SHI,X.hi))
        Xp=-(I(2)*T/d.sq())*(I(1)+(t2-I(1))/Rt)
        return X,T,Xp,I(1)
    raise ValueError(piece)


def map_point(piece,t):
    if piece=='L': return D('0.1')+D('0.4')*t, ONE
    # middle; use point interval and midpoint of enclosure only for a center enclosure
    X,A,_,_=map_piece('M',I(t))
    assert X.lo <= X.hi
    return (X.lo+X.hi)/2,t


def min_with_derivs(X,Y,Xp,Yp):
    Dm=I(min(X.lo,Y.lo),min(X.hi,Y.hi))
    if X.hi < Y.lo: return Dm,Xp,I(0)
    if Y.hi < X.lo: return Dm,I(0),Yp
    return Dm,hull(I(0),Xp),hull(I(0),Yp)


def q_gap_data(p,T,q,U):
    X,A,Xp,Ap=map_piece(p,T); Y,C,Yp,Cp=map_piece(q,U)
    XY=X*Y
    Dm,Da,Db=min_with_derivs(X,Y,Xp,Yp)
    R=XY+A*C*(Dm-XY)
    R=I(max(ZERO,R.lo),min(HALF,R.hi))
    Ra=Xp*Y+Ap*C*(Dm-XY)+A*C*(Da-Xp*Y)
    Rb=X*Yp+A*Cp*(Dm-XY)+A*C*(Db-X*Yp)
    Bx=h_range(Y)+Y*(hp_range(X)-hp_range(XY))
    By=h_range(X)+X*(hp_range(Y)-hp_range(XY))
    Fa=I(QCOEF)*(I(1)-I(2)*R)*Ra-Bx*Xp
    Fb=I(QCOEF)*(I(1)-I(2)*R)*Rb-By*Yp
    V=R*(I(1)-R)
    Bval=X*h_range(Y)+Y*h_range(X)-h_range(XY)
    return X,Y,R,I(QCOEF)*V-Bval,Fa,Fb


def q_gap_point(p,t,q,u):
    T=I(t);U=I(u)
    X,A,_,_=map_piece(p,T);Y,C,_,_=map_piece(q,U)
    Dm=I(min(X.lo,Y.lo),min(X.hi,Y.hi))
    R=X*Y+A*C*(Dm-X*Y)
    V=R*(I(1)-R)
    Bv=X*h_range(Y)+Y*h_range(X)-h_range(X*Y)
    return I(QCOEF)*V-Bv


def verify_q_pair(p,q,max_boxes=500000):
    stack=[(D(0),D(1),D(0),D(1),0)]
    count=0; depthmax=0; local_boxes=0; min_margin=None
    while stack:
        a,b,c,d,dep=stack.pop(); count+=1; depthmax=max(depthmax,dep)
        T=I(a,b);U=I(c,d)
        X,Y,R,gap,Fa,Fb=q_gap_data(p,T,q,U)
        if X.lo>=ALOC and X.hi<=BLOC and Y.lo>=ALOC and Y.hi<=BLOC:
            local_boxes += 1
            continue  # analytic local lemma
        if gap.lo>0:
            min_margin = gap.lo if min_margin is None else min(min_margin,gap.lo)
            continue
        tc=(a+b)/2; uc=(c+d)/2
        gc=q_gap_point(p,tc,q,uc)
        with localcontext(LOW):
            lb=gc.lo-absmax(Fa)*(b-a)/2-absmax(Fb)*(d-c)/2
        if lb>0:
            min_margin = lb if min_margin is None else min(min_margin,lb)
            continue
        assert dep<45 and count<max_boxes, (p,q,a,b,c,d,dep,gap.lo,lb,X.lo,X.hi,Y.lo,Y.hi)
        e1=absmax(Fa)*(b-a); e2=absmax(Fb)*(d-c)
        if e1>=e2:
            m=(a+b)/2; stack.append((a,m,c,d,dep+1));stack.append((m,b,c,d,dep+1))
        else:
            m=(c+d)/2; stack.append((a,b,c,m,dep+1));stack.append((a,b,m,d,dep+1))
    return count,depthmax,local_boxes,min_margin


# G(u)=h(e^{-u})/e^{-u}, and derivative, on positive intervals.
def G_range(U):
    X=(-U).exp()
    return h_range(X)/X

def Gp_range(U):
    X=(-U).exp()
    return -(ln_point(ONE-X.hi) if X.lo==X.hi else I(*trans_bounds(ONE-X.hi,'ln'))) / X  # unused


def gp_range(U):
    X=(-U).exp()
    # -ln(1-X)/X; numerator decreases/increases carefully via interval arithmetic
    W=I(1)-X
    assert W.lo>0
    llo,_=trans_bounds(W.lo,'ln'); _,lhi=trans_bounds(W.hi,'ln')
    return -I(llo,lhi)/X


def scalar_F(kind,T):
    if kind==1:
        return (I(1)+I(CUP))*G_range(T)-I(2)*I(CUP)*G_range(T/I(2))
    A=LN2/I(2)
    return (I(1)+I(CUP))*G_range(T)-I(CUP)*G_range(T-A)-I(CUP)*G_range(A)


def scalar_Fp(kind,T):
    if kind==1:
        return (I(1)+I(CUP))*gp_range(T)-I(CUP)*gp_range(T/I(2))
    A=LN2/I(2)
    return (I(1)+I(CUP))*gp_range(T)-I(CUP)*gp_range(T-A)


def verify_scalar(kind,left,right,max_boxes=200000):
    stack=[(left,right,0)]; count=0; md=0; min_margin=None
    while stack:
        a,b,dep=stack.pop();count+=1;md=max(md,dep)
        T=I(a,b); V=scalar_F(kind,T)
        if V.lo>0:
            min_margin = V.lo if min_margin is None else min(min_margin,V.lo)
            continue
        c=(a+b)/2; vc=scalar_F(kind,I(c)); der=scalar_Fp(kind,T)
        with localcontext(LOW): lb=vc.lo-absmax(der)*(b-a)/2
        if lb>0:
            min_margin = lb if min_margin is None else min(min_margin,lb)
            continue
        assert dep<50 and count<max_boxes,(kind,a,b,dep,V.lo,lb)
        m=(a+b)/2;stack.append((a,m,dep+1));stack.append((m,b,dep+1))
    return count,md,min_margin


def scalar_checks():
    # J(0.69)>0.081175, hence 8J_*>0.6494 and C_*<4.27.
    assert J_point(D('0.69')).lo > D('0.081175')
    assert LN2.hi < D('8.54')*D('0.081175')
    # q_* lies in the local interval: J' positive at left and negative at right.
    def Jp(x):
        return -(I(1-x)*ln_point(1-x)+I(x)*ln_point(1+x))
    assert Jp(QLO).lo>0 and Jp(QHI).hi<0
    # Strong concavity on local interval: -J'' >= 1.08; J'' decreases.
    jpp=ln_point((ONE-ALOC)/(ONE+ALOC))+I(1)/(I(1)+I(ALOC))
    assert jpp.hi < D('-1.08')
    # J_*<0.082 using J_*=.5(1-q*)ln(1+q*) and q*>ALOC.
    upper=I('0.5')*I(ONE-QLO)*ln_point(ONE+QLO)
    assert upper.hi < D('0.082')
    # Exact sign checks used to prove that L is increasing on the local box.
    # For L^2, the derivative has the sign of
    # -(4x^3-2x^2-1)(12x^4-24x^3+12x^2+4x-3).
    def Fpoly(z): return D(4)*z**3-D(2)*z**2-D(1)
    def Qpoly(z): return D(12)*z**4-D(24)*z**3+D(12)*z**2+D(4)*z-D(3)
    def Qp(z): return D(4)*(D(12)*z**3-D(18)*z**2+D(6)*z+D(1))
    def Qpp(z): return D(24)*(D(6)*z**2-D(6)*z+D(1))
    assert Fpoly(BLOC) < 0
    assert Qpoly(ALOC) > 0 and Qp(BLOC) > 0 and Qpp(BLOC) < 0

    # Local derivative constants for a and L=a-(1-x)a'.
    def avec(x):
        return ((I(1)-I(2)*I(x).sq())/(I(2)*I(x)*(I(1)-I(x)))).sqrt()
    assert avec(ALOC).hi < D('0.378')
    # L^2 exact rational formula, increasing on the interval; check at BLOC.
    y=I(BLOC)
    num=(I(4)*y*y*y-I(2)*y*y-I(1)).sq()
    den=I(8)*y*y*y*(y-I(1))*(I(2)*y*y-I(1))
    Lsq=num/den
    assert Lsq.hi < D('4.05')**2
    # Secant derivative and final local coefficient comparison.
    assert D('0.697')*(D('0.378')*D('4.05')-ONE) < D('0.375')
    left=D('1.08')/D(4)+(D('0.37')**2)/D(4)
    right=D(8)*D('0.082')*(D('0.375')**2)
    assert left>right
    # Small-x analytic strip constants. For y<=1/2 use B<=xy.
    # For 1/2<=y<=1/sqrt(2), k(y)>=1/sqrt(2), while
    # -(1-y)ln(1-y)<=1/e<0.368; hence the ratio is <(10/9)*0.521.
    assert D(5) < QCOEF*D(9)
    assert D('0.368') < D('0.521')*D('0.707')
    assert D(10)*D('0.521') < D(9)*QCOEF
    # e>2.718 implies 1/e<0.368 (verified using exp at 1).
    eI=I(1).exp()
    assert eI.lo > D('2.718') and ONE < D('0.368')*D('2.718')
    # Small-t high-region lower bound at t<=.05 (coarse monotone estimate).
    t=D('0.05'); C=CUP
    # coefficient of -ln t is positive after 1/(1-t/2)<=40/39.
    assert C < D(39)
    # resulting lower bound at t=.05
    lnt=ln_point(t)
    expr=(ONE+C)*(ONE-lnt)-C-C*D(40)/D(39)*(-lnt+LN2+I(t/2))
    assert expr.lo>0
    # large-t high-region tail: t-2C>0 for t>=16.
    assert D(16)-D(2)*CUP>0



def constant_enclosures():
    """Rigorous enclosures of q_*, J_*, m_*, C_*, and 1-m_*."""
    def Jp(x):
        return -(I(1-x)*ln_point(1-x)+I(x)*ln_point(1+x))
    assert Jp(QSTAR_LO).lo > 0
    assert Jp(QSTAR_HI).hi < 0
    Q=I(QSTAR_LO,QSTAR_HI)
    JI=Q*h_range(Q)-I('0.5')*h_range(Q.sq())
    MI=I('0.5')+JI/LN2
    CI=LN2/(I(2)*JI)
    CUC=I('0.5')-JI/LN2
    assert CUC.lo > D('0.3828852549667978')
    assert CUC.lo > D('0.38288525996679779655820455519')
    assert CUC.hi < D('0.38288525996679779655820455522')
    return Q,JI,MI,CI,CUC

def main():
    scalar_checks()
    constants=constant_enclosures()
    # Q inequality on x,y <=1/sqrt(2), excluding x<.1 analytic strip and local box.
    stats={}
    for p,q in [('L','L'),('L','M'),('M','M')]:
        stats[p+q]=verify_q_pair(p,q)
    # high-region scalar reductions. First range begins at .05; smaller t analytic.
    stats['H1']=verify_scalar(1,D('0.05'),D('0.694'))
    # second starts slightly below ln2 and runs to 16; larger t analytic.
    stats['H2']=verify_scalar(2,D('0.693'),D(16))
    print('verified exact full-kernel Bellman inequalities')
    for name,val in zip(('q*','J*','m*','C*','1-m*'),constants):
        print(name, '[', val.lo, ',', val.hi, ']')
    for k,v in stats.items():
        if k in ('LL','LM','MM'):
            print(k, 'boxes', v[0], 'depth', v[1], 'analytic-local', v[2],
                  'min-certified-margin', v[3])
        else:
            print(k, 'boxes', v[0], 'depth', v[1],
                  'min-certified-margin', v[2])

if __name__=='__main__': main()
