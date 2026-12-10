"""Audit the external price sums and the scalar estimates in transfer.md.
Call with the path to Asaka Astronage's certificate/clock0905.json.gz.
Without a path only the scalar estimates are checked. No Lean replay or
componentwise verification of the external numerical certificate is performed.
"""
from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path
import sys
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without the -O flag")

def exp_lower(x):
    """A lower bound on exp(x) for x >= 0."""
    assert x >= 0
    v = F(1)
    for j in range(40, 0, -1):
        v = 1 + v * x / j
    return v

def exp_upper(x):
    assert 0 <= x < 41
    v = 1 / (1 - x / 41)
    for j in range(40, 0, -1):
        v = 1 + v * x / j
    return v

P = F('.3850905')
prices = dict(meshUcurve=90002082342, mesh=9997917658, affineBudget=1118469339,
              insideBudget=9142313100, adaptiveCharge=425478465)
K = 725000
lam = prices['meshUcurve']+K
A = sum(prices.values()) + K
assert A-K == 110686260904
if len(sys.argv) > 1:
    raw = gzip.decompress(Path(sys.argv[1]).read_bytes())
    assert hashlib.sha256(raw).hexdigest() == '8a00e5ceb95ac345b3eeb73dddd8208b988e04e8c78731c6ab049b01fc7bdde9'
    cert = json.loads(raw)
    assert F(cert['target']) == P
    sums, counts = Counter(), Counter()
    for key, v in cert['leq']:
        assert type(v) is int and v >= 0
        sums[key[0]] += v
        counts[key[0]] += 1
    assert all(sums[k] == v for k,v in prices.items())
    assert sums['finiteG'] == sums['insideBudget'] + sums['affineBudget'] == 10260782439
    assert sums['blend'] == 8530124712
    assert [counts[k] for k in prices] == [1,1,2,77,72]
    print('External hash and price sums verified.')
else:
    print('No certificate supplied. Using the stated external prices.')

s = 1-P
L1 = (F('.115')/F(25451121,20000000) + F('.37'))**(-2)
L53 = (F('.115')/F(29385429,20000000) + F('.37'))**(-2)
blend = 8530124712
cuts = prices['insideBudget'] + prices['affineBudget']
assert (lam-K)-prices['mesh']*L53-blend*L1 <= 0
assert ((lam-K) + prices['mesh']*(L53*(2*s-2)-1)
        + blend*L1*(2*s-2) - cuts - prices['adaptiveCharge']) >= 9998
assert cuts-blend == 1730657727 and cuts-blend > K/L1
assert s/F('.61804') > F('.9949')
assert P*exp_lower(F('.95428'))>1 and s*exp_lower(F('.48629'))>1
assert P*F('.95428') + s*F('.48629') < F('.667')
assert 120712 > F(14658525,122)
assert F(14658525,122)/F('.667')-F('.0051')*K > 176400
assert 9998+F('.229819')*K > 176400
eta = F(176400, A+176400)
Q = P / (1-eta)
assert F(A+176400, lam) < F('1.23')
assert eta < F('.000002')
assert F('.3850911137122') < Q < F('.385092')
assert F('5.3512735712') < 1+1/(1-2*Q) < 6
assert 14666333 - 122*64 == 14658525 and 120776-64 == 120712
assert F(14658525,122)>9998 and 120712>9998
assert exp_upper(F('4.49')) < 90 < exp_lower(F('4.5'))
delta0 = F('.075') * F('4.5') / 90
cap = F('.389')
assert Q + delta0 < cap
assert F('1.5')*90 / F('4.5') == 30
tiny = F(1,10**6)
assert 2/tiny < exp_lower(F(90))
c = F('.38196')
u = 1-c
assert u*u+u>1
for p0,a,rmax in [(F('.37'),F(1),F('.7')),(F('.376'),F('.63'),F('.233'))]:
    assert 90*(p0-c)+30*a*(cap-p0)+u*rmax<0
assert 2+tiny<exp_lower(F('.7'))
assert 2-2*F('.37')+tiny<exp_lower(F('.233'))
lo = F('.376')
assert 1-2*lo+tiny < F('.249')
assert 1+F('.249')<exp_lower(F('.223'))
assert 1 < F('.002') * exp_lower(30*(F('.99')-2*cap))
assert 101 < F('.001') * exp_lower(F(80))
assert F('.249') < F('.035') * exp_lower(F(2))

# p <= Q.
assert 30*(cap-lo)==F('.39')
assert exp_upper(5*Q)<7
assert (7-1-5*lo)/(lo-F(1,30)) < 13
assert (5+13)*(cap-lo)+F('.035')+F('.001')<=F('.27')
assert 2<30*F('.037')*exp_lower(1-F('.39'))
assert 5*(lo*(1-lo)-2*eta-F('.037'))-4*F('.002')>F('.97')
assert F('1.23')*F('.39')+F('.23')*F('.223')<F('.54')
assert F('.97')-F('.27') > F('.54')

# p > Q.
assert F('.075')*F('1.5')==F('.1125')
assert F('1.8')*cap < F('.71')
assert 1/(P-F(1,30))<F('2.85')
assert F('1.8')*F('.075')*F('4.5')**2/90 < F('.032')
assert F('.29')*F('4.49')>1
assert F('.273')*exp_lower(F('.29')*F('4.49'))>1
assert F('2.85')*F('.075')*F('4.5')*F('.273')<F('.263')
assert F('.032')+F('.263')+F('.035')+F('.001')<F('.332')
assert 2<30*F('.028')*exp_lower(1-F('.1125'))
assert 2*P-P*P-cap-F('.028')-cap*F('.002') > F('.204')
assert F('1.23')*F('.1125')+F('.23')*F('.223')<F('.19')
assert F('1.23')*F('.075')/P < F('.24')
assert (F('.204')*F('1.8')-F('.24'))*F('4.49')> F('.19')+F('.004')+F('.332')
print('Scalar comparisons verified. Q =', Q, 'and linear factor =', 1+1/(1-2*Q))
