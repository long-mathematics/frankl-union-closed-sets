"""Exact tensor-product cubic interpolation for the final three sign checks."""
from fractions import Fraction as R
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
def values(z,t):
    h=R(z,1+z)
    c=(R(19,2)+R(529,50)*t)/(1+t)
    y=1+h/2
    b=R(7,3)-3*h/2
    L=c-y-b
    B=b/L
    X=R(1,2)-y/(2*L)
    Q0=1-X+B/2
    a=R(21,10)
    gamma=R(305,1000)
    F0=R(173,100)*Q0-R(79,1000)
    F1=2*(Q0-B)-gamma*X
    D=F0-F1
    s=gamma*a-2*B
    G0=2*Q0-gamma*(1-2*X+2*X**2+B**2/6+a*X+4/(27*a))
    factor=L**3*(1+z)**3*(1+t)**3
    return [factor*f for f in (G0+s*X-1,F0-1,D*(G0-1)+s*(F0-1))]
def cubic(v):
    a,b,c,d=v
    f=(d-3*c+3*b-a)/6
    e=(c-2*b+a)/2-3*f
    return a,b-a-e-f,e,f
for k in range(3):
    rows=[cubic([values(z,t)[k] for t in range(4)]) for z in range(4)]
    result=[cubic(v) for v in zip(*rows)]
    assert all(c>0 for row in result for c in row)
    for z,t in [(4,4),(6,5),(0,17)]:
        assert sum(result[i][j]*t**i*z**j for i in range(4) for j in range(4))==values(z,t)[k]
    print('PASS polynomial',k+1,'16 positive coefficients, minimum',min(map(min,result)))
