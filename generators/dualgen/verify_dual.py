"""Integer and rational interval proof of the bounds in dual.md.
Run with Python 3.10 or later. No third-party packages are needed.
"""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

# k, 1000*t, 1000*x, 1000*y, 1000*v, 10000*lower frequency target
ROWS = [
    ( 3,  732, 34431, 1131, 3510, 4555),
    ( 4,  697, 12671, 1073, 2808, 5297),
    ( 5,  668,  7778, 1055, 2564, 5847),
    ( 6,  645,  5657, 1045, 2423, 6276),
    ( 7,  625,  4481, 1038, 2328, 6624),
    ( 8,  608,  3736, 1031, 2260, 6911),
    ( 9,  593,  3221, 1025, 2208, 7153),
    (10,  581,  2844, 1019, 2169, 7358),
    (11,  570,  2554, 1014, 2138, 7535),
    (12,  560,  2325, 1008, 2111, 7688),
    (13,  552,  2138, 1004, 2089, 7820),
    (14,  545,  1984,  999, 2068, 7936),
    (15,  538,  1854,  996, 2047, 8038),
    (16,  533,  1743,  992, 2027, 8127),
    (17,  528,  1648,  989, 2006, 8206),
    (18,  523,  1566,  987, 1985, 8275),
    (19,  520,  1495,  985, 1962, 8336),
    (20,  516,  1433,  983, 1938, 8390),
    (21,  514,  1379,  982, 1914, 8438),
    (22,  511,  1331,  981, 1887, 8479),
    (23,  509,  1290,  980, 1860, 8516),
    (24,  507,  1254,  979, 1831, 8547),
    (25,  506,  1222,  979, 1800, 8575),
    (26,  505,  1194,  979, 1767, 8600),
    (27,  504,  1170,  980, 1732, 8621),
    (28,  503,  1149,  980, 1694, 8639),
    (29,  502,  1130,  981, 1654, 8655),
    (30,  502,  1114,  982, 1612, 8668),
    (31,  502,  1099,  983, 1568, 8680),
    (32,  501,  1087,  984, 1524, 8689),
]

def reduced_log(u):
    """Atanh expansion for 1 <= u <= 2. Scale = 10^32."""
    assert 1 <= u <= 2
    S = 10**32
    z = (u-1)/(u+1)
    lo = S*z.numerator//z.denominator
    hi = lo + 1
    lower, upper = 0, 0
    for j in range(1, 80, 2):
        lower += 2*lo//j
        upper += (2*hi+j-1)//j
        lo = lo*z.numerator**2//z.denominator**2
        hi = -((-hi*z.numerator**2)//z.denominator**2)
    # The tail is at most 2 z^81 / (81 (1-z^2)) <= z^81.
    return Q(lower, S), Q(upper+hi, S)

LOG2 = reduced_log(Q(2))

def log_range(u):
    assert isinstance(u,Q) and u>0
    j = u.numerator.bit_length()-u.denominator.bit_length()
    while u < Q(2)**j:
        j -= 1
    lo,hi = reduced_log(u/Q(2)**j)
    return lo + j*LOG2[j<0], hi + j*LOG2[j>=0]

def term(c,u):
    """Lower bound for c ln u."""
    return c*log_range(u)[c<0]

def check(row):
    k,T,X,Y,V,F = row
    t,x,y,v = (Q(j,1000) for j in (T,X,Y,V))
    target = Q(F,10000)
    assert 0 < t < 1 and x>1 and y>0 and v>=1
    q = 1-t*t
    a = t*q**k
    b = q**k
    r = 1-(t/(1+t))**2
    B = 2*(1-t)*t*t*q**(k-1)*sum(r**j for j in range(k))
    assert a>0 and b>a and B>0
    c = b+B
    lower = term(-t,t)+term(t-1,1-t)+term(a,a)+a/2
    for u,sign in ((c,-1),(b,1),(c-a,1),(b-a,-1)):
        lower += term(sign*u*u/(2*B),u)
    M = 1+2*y
    Z = ((1+y)**(2*k)+(1/v**2-1)*M**k+(v-1)*k*y*y*M**(k-1)
         + ((x*y*y+M)**k-M**k+(v**3-1)*k*x*y*y*M**(k-1))/(y**(2*k)*v**4))
    diff = ((2*k+1)*lower+term(-1,Z)+term(k*(1-target),x)+term(-2,v))
    assert diff>0, (k, diff)
    print('k',k,'mean frequency >',str(target),'gap in nats >',str(diff*10**9//(2*k+1))+'/10^9')

def tail():
    theta = Q(134,1000)
    divergence = term(theta,8*theta)+term(1-theta,8*(1-theta)/7)
    # Upper bound for (5/2) h(1/5).
    loss = -(term(Q(1,2),Q(1,5))+term(Q(2),Q(4,5)))
    assert divergence > 3*loss*Q(3,4)**33
    print('k >= 33 mean frequency > 433/500')

if __name__ == '__main__':
    assert [row[0] for row in ROWS] == list(range(3,33))
    for row in ROWS:
        check(row)
    tail()
