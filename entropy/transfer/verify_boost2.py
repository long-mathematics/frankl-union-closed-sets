"""Additional arithmetic for boost2.md. Requires the pinned external JSON.
This checks the price envelopes and scalar bounds. It does not replay the
other external certificate calculations or any Lean proof.
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import gzip
from math import factorial
import hashlib
import json
import sys

if not __debug__:
    raise RuntimeError("Run without the -O flag")
if len(sys.argv) != 2:
    raise SystemExit("Usage: python verify_boost2.py /path/to/certificate/clock0905.json.gz")

raw = gzip.decompress(Path(sys.argv[1]).read_bytes())
assert hashlib.sha256(raw).hexdigest() == '8a00e5ceb95ac345b3eeb73dddd8208b988e04e8c78731c6ab049b01fc7bdde9'
cert = json.loads(raw)
p0 = F('.3850905')
delta = F('.00000106')
P = p0 + delta
s = 1-P
assert F(cert['target']) == p0
d = cert['unit']
x = cert['grid']
assert d==10**8 and len(x)==233 and cert['stages']==122
assert d*s==61490844 and all(type(i) is int and 0<=i<=d for i in x)
sums = Counter()
u = [[0]*len(x) for _ in range(123)]
for key,v in cert['leq']:
    assert type(v) is int and v>=0
    sums[key[0]] += v
    if key[0]=='row' and key[3]==0:
        _,b,i,_=key
        assert 0<=b<=122 and 0<=i<len(x)
        u[b][i]+=v
assert max(map(max,u))==182040593309
assert sums['meshUcurve']==90002082342 and sums['mesh']==9997917658
cuts = sums['affineBudget']+sums['insideBudget']
assert cuts==sums['finiteG']==10260782439
assert sums['adaptiveCharge']==425478465

# Upper envelopes u_b(x) <= w_b - j*10^9*(x-s) in raw units.
B = 10**9
diff = [10*(xi-61490844) for xi in x]  # 10^9*(x_i/d-s)
w = [min(max(v+j*z for v,z in zip(row,diff))
         for j in range(201)) for row in u[:122]]
assert sum(w)==13424770800501<122*110040000000
for xi,v in zip(x,u[122]):
    assert v*d*d <= B*(20*d*d + 500*xi*(d-xi))
assert 20+200*F('.38')==96
print('High envelope sum',sum(w), 'Middle envelope checked.')

a,b,M,C,t,r = map(F,['.115','.37','2.03','2.46','3.2','1.2'])
assert 0<t*M*F('.09')<=1
assert s>C*F('.09')
for rho in (F(1), F('.53')):
    assert r*r < 1+2*t*(s-C*F('.09'))/M-t*t*rho/(4*M*M)
L = (a/r+b)**(-2)
K = 800000
lam = sums['meshUcurve']+K
A = lam+sums['mesh']+cuts+sums['adaptiveCharge']
assert A==110687060904 and lam==90002882342
assert (cuts+sums['mesh'])*L >= lam
assert F('.61804')**2+F('.61804')>1
assert s/F('.61804')>F('.9949')
z = F('.694')
assert sum((z**j / factorial(j)) for j in range(9))>2
low = 2*s*lam-A
high = F(14658525,122)-delta*110040000000-K*F('.0051')*z
middle = 120712-delta*96000000000-K*F('.0051')*z
assert low>950 and min(high,middle)>950*z
print('Floors on n_H, n_M, E_L:',high,middle,low)

eta = F(900,A+900)
Q = P/(1-eta)
assert eta<F('.000002') and F(A+900,lam)<F('1.23')
assert F('.3850915631')<Q<F('.385092')
ratio = 1+1/(1-2*Q)
print('P, Q, linear ratio:',P,Q,ratio)
print('Decimal approximations:',float(P),float(Q),float(ratio))

Qstrong=P*(A+950)/A
assert Qstrong>F('.3850915633')
assert 1+1/(1-2*Qstrong)>F('5.351290596')
print('Larger floor 950 verified. Uniform bound',Qstrong, 'linear',1+1/(1-2*Qstrong))
assert F(A+950,lam)<F('1.23') and F(950,A+950)<F('.000002') and Qstrong<F('.385092')
assert Qstrong == F(76115452359238129,197655465900000000)
