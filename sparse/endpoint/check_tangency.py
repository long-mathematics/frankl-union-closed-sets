"""Independent derivative formulas for the tangency square of BB v1.2.1.

Use the interval operations and constants from the authors' verify_exact.py.
The Git blob identifier is pinned in README.md. Run with assertions enabled.
"""
from verify_exact import I, D, XSTAR, LOG2, HSTAR, KSTAR, MW4, h, hp


def hpp(x):
    return -1/(x*(1-x))


def profile(x):
    """Value and two derivatives of psi in the smooth middle interval."""
    d = x-XSTAR
    value = (LOG2*h(x)/HSTAR).sqrt()*(-KSTAR*d-I('.7')*d*d).exp()
    slope = hp(x)/h(x)
    first = slope/2-KSTAR-I('1.4')*d
    second = (hpp(x)/h(x)-slope*slope)/2-I('1.4')
    return value, value*first, value*(second+first*first)


def factor(x, left):
    """The factors x A(x) and (1-x) A(x) of the min(x,y)=x branch."""
    z = 1-2*x*x
    first = (-4*x/z-1/x+1/(1-x))/2
    second = (-4/z-16*x*x/(z*z)+1/(x*x)+1/((1-x)*(1-x)))/2
    a = (z/(2*x*(1-x))).sqrt()
    f, df = (x, 1) if left else (1-x, -1)
    return f*a, (df+f*first)*a, (2*df*first+f*(first*first+second))*a


def certify(n=40):
    if not __debug__:
        raise RuntimeError('assertions required')
    # Enclose the full square even with uncertainty in its center.
    # All endpoints below are exact Decimal addition and multiplication.
    r = D('0.008')
    step = 2*r/n
    assert step*n == 2*r
    grid = [I(XSTAR.lo-r+i*step, XSTAR.hi-r+(i+1)*step) for i in range(n)]
    assert D('.5') < grid[0].lo and grid[-1].hi < D(181)/256
    data = [(x, profile(x), factor(x, True), factor(x, False)) for x in grid]
    for x, (p, px, pxx), (u, ux, uxx), _ in data:
        for y, (q, qy, qyy), _, (v, vy, vyy) in data:
            t = x*y+u*v
            tx, ty = y+ux*v, x+u*vy
            xx = hpp(t)*tx*tx+hp(t)*uxx*v-pxx*q
            xy = hpp(t)*tx*ty+hp(t)*(1+ux*vy)-px*qy
            yy = hpp(t)*ty*ty+hp(t)*u*vyy-p*qyy
            assert xx.lo > 0 and (xx*yy-xy*xy).lo > 0, ('K', x, y)
            # The second branch is exactly the transposed calculation.
            w = x*y
            xx = hpp(w)*y*y+2*MW4*pxx*q-y*hpp(x)
            xy = hpp(w)*w+hp(w)+2*MW4*px*qy-hp(x)-hp(y)
            yy = hpp(w)*x*x+2*MW4*p*qyy-x*hpp(y)
            assert xx.lo > 0 and (xx*yy-xy*xy).lo > 0, ('M', x, y)
    print('Positive definite Hessians on', n*n, 'boxes per gap, K by symmetry.')


if __name__ == '__main__':
    certify()
