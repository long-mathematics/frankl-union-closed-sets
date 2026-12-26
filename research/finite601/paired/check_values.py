"""Rational checks of the scalar constants and conditional losses."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import inherited
from paired import loglower
def phi(x):
    return x*x-x-1
p=Q(16180339,10**7)
P=p+Q(1,10**7)
assert phi(p)<0<phi(P)
def log(x):
    a=Q(loglower(Q(x)),10**8)
    return a,a+Q(2,10**8)
a,A=log(2)
b,B=log(3)
assert 2*a-Q(3,4)*B-P*A/2>=Q(3,2000)
assert b-P*A>=-Q(3,125)
assert 2*b-Q(16,3)+2*p>0
assert p*a>Q(28,25)
for q in (Q(1,2),Q(3,5)):
    assert p*(2-q)*(1+q)**2>4*(1+q*q)
assert Q(3,2000)-Q(3,125)*(Q(3,5)-Q(1,2))<0
print("First-coordinate constants PASS")
trials=0
for q in range(1,23):
    for r in range(q+1):
        for w in range(q-r+1):
            for c in range(-4,28):
                assert 4*r*w<=4*c*w+(q-c)**2
                trials+=1
print("Loss comparisons",trials)
