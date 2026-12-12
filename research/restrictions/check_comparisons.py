"""Rational enclosures for comparisons.md. Uses the existing note's log bounds."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

if not __debug__:
    raise RuntimeError("Enable assertions.")

base = SimpleNamespace(**run_path(str(Path(__file__).with_name('check_constants.py'))))
loglo,loghi = base.lo,base.hi
a,b = base.ln_one_two(Q(2))
assert Q('.69') < a < b < Q('.694')
assert loghi(Q(5,4)) < Q('.322')
assert loghi(Q(9,8)) < Q('.17')
assert loglo(Q(8,3)) > Q('1.26')
assert 5 < 8*a
for w in [Q(1),Q('1.322')]:
    assert 1-(w-1)/8-w/(2*(w-1)+Q('1.5')) > Q('.322')
assert Q('0.5')-Q('1.322')/8 > Q('.334')
assert Q('.75')/(Q('.75')+loghi(Q(3))) > Q('.31')
assert Q('.4375')-Q('.26')-Q('.17')>0
print("Multiple comparisons passed")

e=Q(7,10)
assert loghi(1/e) < Q('.515')
assert 2*(1+1/(2*e))/3 == Q(8,7)
assert Q(1,2)+1/(8*e)+1/(3*e) == Q(97,84)
assert Q(1,2)+1/(16*e)+1/(3*e) == Q(179,168)
assert Q(97,168)+Q(71,168)/4 < e
assert Q(71,168)<2*e*a
assert Q('.966')<2*e*a
for (d,j,k,c0,c1,c2) in [
    (Q(15,168),2,1,Q('.69842'),Q('.512'),Q('.0244')),
    (Q(17,84),1,2,Q('.69577'),Q('.524'),Q('.0551'))]:
    assert Q(97,168)+Q(71,504)-d*j/9<c0
    assert Q(71,168)+d/k<c1
    assert d*base.sqrtbounds(Q(2,3))[1]/3<c2
    base.quad(c0,c1,c2,e,Q('.966'))
print("Ordinary masks with at least three generators passed")

assert 1-Q(21,44) > Q('.515')
assert Q(5,14)<Q('.375') and Q(33,56)<Q('.59375')
assert 1/(6*e)<Q('.31') and Q(1,2)+1/(8*e)<Q('.68')
r,s,x=Q('.31'),Q('.68'),Q('.66')
v=x*r+(1-x)*s
ul,uh=base.sqrtbounds(x*(1-x))
L=1-2*uh+base.entropy(x)[0]-v*base.entropy(x*r/v)[1]
Dlo=(2*x-1)/uh+loglo((1-x)/x)-r*loghi(v/(x*r))+s*loglo(v/((1-x)*s))
Dhi=(2*x-1)/ul+loghi((1-x)/x)-r*loglo(v/(x*r))+s*loghi(v/((1-x)*s))
assert L>Q('.542') and 0<Dlo<Dhi<Q('.003')
assert Q(1,4)+1/(16*e)==Q(19,56)
assert loghi(Q(19,14)) < Q('.45')
r,s=Q(10,21),Q(47,84)
assert Q(1,2)+1/(24*e)==s and 1/(3*e)==r
assert 1-s+(s-r)/(4*b)>Q('.46')
print("Ordinary masks with two generators passed")
