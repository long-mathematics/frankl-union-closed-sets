"""Exact checks for inverse_transport.md; no universal Frankl>.4 claim."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, factorial


def unit_log_bounds(x, terms=55):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lower = 2*sum(z**(2*j+1)/Q(2*j+1) for j in range(terms))
    tail = 2*z**(2*terms+1)/(Q(2*terms+1)*(1-z*z))
    return lower, lower+tail


LOG2 = unit_log_bounds(Q(2))


@lru_cache(None)
def log_bounds(value):
    """Outward rational logarithm enclosure, including huge integers."""
    x = Q(value)
    assert x > 0
    if x == 1:
        return Q(0), Q(0)
    n,d = x.numerator,x.denominator
    exponent = n.bit_length()-d.bit_length()
    if exponent >= 0:
        yn,yd = n,d << exponent
    else:
        yn,yd = n << (-exponent),d
    if yn < yd:
        yn *= 2
        exponent -= 1
    elif yn >= 2*yd:
        yd *= 2
        exponent += 1
    assert yd <= yn < 2*yd
    scale = 1 << 120
    floor = (yn*scale)//yd
    lo = unit_log_bounds(Q(floor,scale))[0]
    hi = unit_log_bounds(Q(floor+1,scale))[1]
    if exponent >= 0:
        return lo+exponent*LOG2[0],hi+exponent*LOG2[1]
    return lo+exponent*LOG2[1],hi+exponent*LOG2[0]


def entropy_bounds(probabilities):
    lower=upper=Q(0)
    for p in probabilities:
        assert p >= 0
        if p:
            lo,hi=log_bounds(p)
            lower -= p*hi
            upper -= p*lo
    return lower,upper


def psd_rank(matrix):
    """Exact Schur-complement PSD test, also returning rank."""
    a=[[Q(x) for x in row] for row in matrix]
    n=len(a)
    assert all(a[i][j] == a[j][i] for i in range(n) for j in range(n))
    rank=0
    for i in range(n):
        pivot=a[i][i]
        assert pivot >= 0
        if pivot == 0:
            assert all(a[i][j] == 0 for j in range(i+1,n))
            continue
        rank += 1
        for j in range(i+1,n):
            for k in range(j,n):
                a[j][k] -= a[j][i]*a[i][k]/pivot
                a[k][j] = a[j][k]
    return rank


def check_control(joint,rho):
    marginal=[sum(row) for row in joint]
    n=len(joint)
    covariance=[[joint[i][j]-marginal[i]*marginal[j] for j in range(n)]
                for i in range(n)]
    upper=[[(rho*marginal[i] if i == j else Q(0))
            -rho*marginal[i]*marginal[j]-covariance[i][j]
            for j in range(n)] for i in range(n)]
    psd_rank(covariance)
    psd_rank(upper)


def conditional_variance(family,coordinate,revealed):
    groups=defaultdict(list)
    mask=sum(1 << j for j in revealed)
    for word in family:
        groups[word & mask].append(word)
    mean=Q(sum((word >> coordinate) & 1 for word in family),len(family))
    second=Q(0)
    for words in groups.values():
        p=Q(sum((word >> coordinate) & 1 for word in words),len(words))
        second += Q(len(words),len(family))*p*p
    return second-mean*mean,groups


# Check posterior quantization and the exact martingale covariance energy
# for every nonempty family on three coordinates and every reveal order.
energy_checks=0
for supportmask in range(1,1 << 8):
    family=[word for word in range(8) if (supportmask >> word) & 1]
    for i in range(3):
        others=[j for j in range(3) if j != i]
        p=Q(sum((word >> i) & 1 for word in family),len(family))
        final_variance,groups=conditional_variance(family,i,others)
        ambiguity=Q(0)
        for words in groups.values():
            rate=Q(sum((word >> i) & 1 for word in words),len(words))
            assert rate in (Q(0),Q(1,2),Q(1))
            if rate == Q(1,2):
                ambiguity += Q(len(words),len(family))
        small=min(p,1-p)
        assert ambiguity <= 2*small
        assert final_variance >= small*(Q(1,2)-small)
        for order in permutations(others):
            revealed=[]
            energy=Q(0)
            for j in order:
                _,prefixgroups=conditional_variance(family,i,revealed)
                for words in prefixgroups.values():
                    a=Q(sum((word >> i) & 1 for word in words),len(words))
                    b=Q(sum((word >> j) & 1 for word in words),len(words))
                    d=Q(sum(((word >> i) & 1)*((word >> j) & 1)
                            for word in words),len(words))
                    c=d-a*b
                    if b in (0,1):
                        assert c == 0
                    else:
                        energy += Q(len(words),len(family))*c*c/(b*(1-b))
                revealed.append(j)
            assert energy == final_variance
            energy_checks += 1

sharp_family=list(range(5))
sharp_variance,_=conditional_variance(sharp_family,0,[1,2])
assert sharp_variance == Q(1,25)
binary_lo,binary_hi=entropy_bounds([Q(2,5),Q(3,5)])
information_lo=binary_lo-Q(4,5)*LOG2[1]
information_hi=binary_hi-Q(4,5)*LOG2[0]
assert Q('0.1184939225') < information_lo < information_hi < Q('0.1184939226')

# A genuine nontrivial channel transports a CP controlled coupling between
# uniform supports of different sizes. The original low-rank pool kernel
# has n=5,r=2,k=4 and maximal correlation1/6.
ground,r,k=5,2,4
source=[sum(1 << i for i in subset) for subset in combinations(range(ground),r)]
target=source[1:]
M,N=len(source),len(target)
pools=[sum(1 << i for i in subset) for subset in combinations(range(ground),k)]
latent=[]
for pool in pools:
    latent.append([Q(1,comb(k,r)) if word & pool == word else Q(0) for word in source])
joint=[[sum(v[i]*v[j] for v in latent)/len(latent) for j in range(M)] for i in range(M)]
channel=[]
for word in source:
    channel.append([Q(1,N) if word == source[0] else Q(int(word == other)) for other in target])
transported=[[sum(channel[a][i]*joint[a][b]*channel[b][j]
                  for a in range(M) for b in range(M)) for j in range(N)] for i in range(N)]
assert all(sum(row) == Q(1,M) for row in joint)
assert all(sum(row) == Q(1,N) for row in transported)
rho=Q(1,6)
check_control(joint,rho)
check_control(transported,rho)
old_rank,new_rank=psd_rank(joint),psd_rank(transported)
assert old_rank == 5 and new_rank <= old_rank
latent_images=[[sum(v[a]*channel[a][i] for a in range(M)) for i in range(N)] for v in latent]
assert transported == [[sum(v[i]*v[j] for v in latent_images)/len(latent_images)
                        for j in range(N)] for i in range(N)]
delta=Q(1,10)
assert 1-Q(len(set(source)&set(target)),max(M,N)) == delta
outputs_old=defaultdict(Q)
outputs_new=defaultdict(Q)
for a in range(M):
    for b in range(M):
        outputs_old[source[a]|source[b]] += joint[a][b]
for a in range(N):
    for b in range(N):
        outputs_new[target[a]|target[b]] += transported[a][b]
output_tv=sum(abs(outputs_old[x]-outputs_new[x]) for x in outputs_old.keys()|outputs_new.keys())/2
assert output_tv <= 2*delta
old_h=entropy_bounds([v for row in joint for v in row])
new_h=entropy_bounds([v for row in transported for v in row])
old_I_lower=2*log_bounds(M)[0]-old_h[1]
new_I_upper=2*log_bounds(N)[1]-new_h[0]
assert new_I_upper < old_I_lower

# Standalone exact certificate for the previously constructed model gain
# and its new dimension-free1/400-TV exclusion neighborhood.
model_n,model_r,model_s=10000,4001,5400
model_M=comb(model_n,model_r)
model_output=comb(model_n,model_s)
joint_count=factorial(model_n)//(factorial(4600)*factorial(1399)**2*factorial(2602))
input_log=log_bounds(model_M)
output_log=log_bounds(model_output)
joint_log=log_bounds(joint_count)
gain_lo=output_log[0]+Q(1,10)*joint_log[0]-Q(6,5)*input_log[1]
gain_hi=output_log[1]+Q(1,10)*joint_log[1]-Q(6,5)*input_log[0]
assert Q('80.231849092089') < gain_lo < gain_hi < Q('80.231849092090')
transport_delta=Q(1,400)
penalty_hi=(entropy_bounds([2*transport_delta,1-2*transport_delta])[1]
            +Q(20001,200)*LOG2[1]-log_bounds(Q(399,400))[0])
assert penalty_hi < 70
assert gain_lo-penalty_hi > 10

print('PASS: exact posterior, channel, and inverse-transfer checks.')
print('Uniform-family reveal-order energy identities:',energy_checks)
print('Sharp posterior variance at p=.4:',sharp_variance)
print('Forced information at p=.4:',float(information_lo),float(information_hi))
print('Transported global correlation control:',rho)
print('CP rank before/after transport:',old_rank,new_rank)
print('Transport input/output TV:',delta,output_tv)
print('Model penalized gain enclosure:',float(gain_lo),float(gain_hi))
print('1/400-TV penalty upper:',float(penalty_hi))
print('Certified robustness margin:',float(gain_lo-penalty_hi))
print('The OR-compatible inverse classification and universal>.4 bound remain unproved.')
