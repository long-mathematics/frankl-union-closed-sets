"""Replay the capped-degree certificates with the Python standard library.

Run python3 -B verify_cap.py from any working directory. No optimization
package is imported. The verifier reconstructs the ordinary inequalities from
base.py and exp.py, recomputes every entropy bound and Gram quadratic form,
then checks a strict integer contradiction. The default also checks complete
ground-size coverage and the sequential degree-cap induction through D=82.

The mathematical inputs include the repository's fourteen-point theorem,
its universal 151-set theorem, the local trace hulls h3 through h6, the
overlapping-triple bounds, and the written proofs of the new model rows.
This script verifies the new finite arithmetic. It does not replay those
upstream certificate packages.

Use --available to verify all existing certificates and report incomplete
coverage without claiming the induction is finished. Use --through D to
limit the completed induction or --certificate FILE for one exact replay.
Assertions must be enabled.
"""
from collections import defaultdict
from functools import cache
from math import comb, perm
from pathlib import Path
import argparse
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError('Run without -O so that every assertion is checked.')

ROOT = Path(__file__).resolve().parent
# These imports contain only model definitions and standard-library code.
from base import LOG, logs
from exp import spec
from scalar import scalar

FORBIDDEN = {'numpy', 'scipy', 'clarabel', 'highspy', 'mosek', 'coptpy', 'gurobipy'}
assert not any(name.split('.')[0] in FORBIDDEN for name in sys.modules)


def integer(value, low=None, high=None):
    assert type(value) is int, ('integer required', value, type(value))
    if low is not None:
        assert value >= low, ('below bound', value, low)
    if high is not None:
        assert value <= high, ('above bound', value, high)
    return value


def variable_group(v, n, d):
    """Validate an actual count variable and return its total-mass block."""
    assert type(v) is tuple and v, ('invalid variable', v)
    if type(v[0]) is int:
        assert len(v) == 3
        a, b, u = v
        integer(a, d, n-2)
        integer(b, a, n-2)
        integer(u, b, min(n, a+b))
        return 'F' if a == b == u else 'y'
    assert type(v[0]) is str
    if v[0] == 'w':
        assert len(v) == 4
        _, a, b, u = v
        integer(a, d, n-2)
        integer(b, d, n)
        integer(u, max(a,b), min(n,a+b))
        return 'w'
    if v[0] == 'S':
        assert len(v) == 2
        integer(v[1], d, n)
        return 'S'
    if v[0] == 'cube':
        assert len(v) == 2
        integer(v[1], 3, n-3)
        return 'cube'
    raise AssertionError(('unexpected variable group', v))


def check_row(row, n, d):
    terms, rhs = row
    integer(rhs)
    for v, a in terms:
        variable_group(v, n, d)
        integer(a)
    return terms, rhs


@cache
def integer_kernel(n,a,b,u,ell):
    h=a+b-u
    return sum((-1)**t * comb(ell,t) * perm(h,ell-t)
               * perm(n-u,ell-t) * perm(a-h,t) * perm(b-h,t)
               for t in range(ell+1))


def gram_row(n, d, ell, direction):
    """Expand minus a squared norm, so that the returned row is <= 0."""
    integer(ell, 0, n//2)
    ranks = range(max(d,ell), min(n-2,n-ell)+1)
    assert type(direction) is list and len(direction) == len(ranks)
    for a in direction:
        integer(a)
    terms = defaultdict(int)
    for i,a in enumerate(ranks):
        for j,b in enumerate(ranks):
            for u in range(max(a,b),min(n,a+b)+1):
                kernel = integer_kernel(n,a,b,u,ell)
                terms[(min(a,b),max(a,b),u)] -= direction[i]*direction[j]*kernel
    return list(terms.items()), 0


def entropy_row(L, groups, linear, bound, weights):
    """Rebuild a tangent inequality with rational positive rank weights."""
    assert type(weights) is list and len(weights) == len(groups)
    denominator = 10**9
    terms = defaultdict(int)
    for v, a in linear:
        terms[v] += integer(a)*LOG*denominator
    rhs = integer(bound)*LOG*denominator
    for (mass,pop),w in zip(groups,weights):
        integer(w,1)
        # For every output mass x and capacity C,
        # x log(x/(LC)) >= x(1+log(w/den))-LC*w/den.
        log_lower, log_upper = logs(w,denominator)
        integer(log_lower)
        integer(log_upper,log_lower)
        for v,a in mass:
            integer(a,0)
            terms[v] += a*100*denominator*(log_lower+LOG)
        for v,a in pop:
            integer(a,0)
            terms[v] -= a*100*L*w*LOG
    return list(terms.items()), rhs


def read_certificate(path):
    with gzip.open(path,'rt',encoding='utf-8') as handle:
        record = json.load(handle)
    assert type(record) is dict
    header = {'n','m','D','e','d','lite','c','price','nell'}
    assert set(record) == header | {'data'}, ('unexpected certificate fields',path)
    for field in header:
        integer(record[field],0)
    n,m,D,e,d,lite,c,price,nell = (record[t] for t in
                                  ('n','m','D','e','d','lite','c','price','nell'))
    integer(D,75,82)
    integer(n,15,D-e)
    assert m == 2*D+3+(D-75)//2
    assert e == (4 if D<=76 else 3)
    assert d == 3, 'The global case must allow triples.'
    assert lite in (0,1)
    integer(nell,0,n//2)
    assert type(record['data']) is list and record['data']
    return record


def verify_certificate(path):
    record = read_certificate(path)
    n,m,D,e,d,lite,c,price,nell = (record[t] for t in
                                  ('n','m','D','e','d','lite','c','price','nell'))
    assert path.name == f'{D}-{m}-{n}.json.gz', ('filename mismatch',path)
    ordinary, ranks, groups, linear, bound = spec(n,m,D,e,d,lite,c,price)
    L=m-n-2
    for row in ordinary.values():
        check_row(row,n,d)

    combined = defaultdict(int)
    rhs = 0
    kinds = defaultdict(int)
    for entry in record['data']:
        assert type(entry) is list and len(entry) == 2
        tag, multiplier_text = entry
        assert type(tag) is list and tag and type(tag[0]) is str
        assert type(multiplier_text) is str and multiplier_text.isascii()
        assert multiplier_text.isdigit()
        multiplier = int(multiplier_text)
        assert str(multiplier) == multiplier_text
        integer(multiplier,1)
        if tag[0] == 'gram':
            assert len(tag) == 3
            integer(tag[1],0,nell)
            row=gram_row(n,d,tag[1],tag[2])
            kind='gram'
        elif tag[0] == 'en':
            assert len(tag) == 2
            row=entropy_row(L,groups,linear,bound,tag[1])
            kind='entropy'
        else:
            assert all(type(x) in (str,int) for x in tag)
            key=tuple(tag)
            assert key in ordinary, ('unknown row',path,key)
            row=ordinary[key]
            kind='ordinary'
        terms,b = check_row(row,n,d)
        rhs += b*multiplier
        for v,a in terms:
            combined[v] += a*multiplier
        kinds[kind] += 1

    # The first block omits diagonal pair variables, which are F variables.
    # Its total is <=L^2 because off-rank pairs appear once in stored form.
    masses={'y':L*L, 'F':L, 'w':(n+1)*L, 'S':n+1, 'cube':L}
    minima={t:0 for t in masses}
    for v,a in combined.items():
        group=variable_group(v,n,d)
        minima[group]=min(minima[group],a)
    floor=sum(masses[group]*a for group,a in minima.items())
    margin=floor-rhs
    assert type(margin) is int and margin>0, ('nonpositive contradiction',path,margin)
    return {'D':D,'m':m,'n':n,'margin':margin,'kinds':dict(kinds)}


def scope(through, directory, available=False, quiet=False):
    integer(through,75,82)
    # The previously certified 151-set theorem implies these smaller-cap
    # bounds by trimming a hypothetical larger family to 2c+1 members.
    previous={c:0 for c in range(1,75)}
    results={}
    missing=[]
    total_scalar=0
    complete=True
    for D in range(75,through+1):
        s=3+(D-75)//2
        m=2*D+s
        assert s>max(previous.values())
        # This is the independently audited capped-degree edge lemma.
        e=s-previous[D-2]+1
        assert e==(4 if D<=76 else 3)
        certificate_grounds=[]
        scalar_grounds=[]
        missing_here=[]
        for n in range(15,D-e+1):
            path=directory/f'{D}-{m}-{n}.json.gz'
            if path.exists():
                result=verify_certificate(path)
                assert result['D']==D and result['m']==m and result['n']==n
                results[(D,n)]=result
                certificate_grounds.append(n)
                if not quiet:
                    print('PASS',path.name,'positive integer margin',
                          result['margin'],flush=True)
            elif scalar(n,m,D,e):
                scalar_grounds.append(n)
                total_scalar+=1
            else:
                missing_here.append(n)
                missing.append((D,m,n))
        if missing_here:
            complete=False
        # This assignment is provisional whenever an earlier case is missing.
        # No completed theorem is reported unless the entire induction passes.
        previous[D]=s-1
        print(f'D={D} target={m} edge_floor={e} certificates={certificate_grounds}'
              f' scalar={scalar_grounds} missing={missing_here}',flush=True)

    if missing:
        print('INCOMPLETE. The following required certificate cases are missing.')
        for D,m,n in missing:
            print(f'  {directory / f"{D}-{m}-{n}.json.gz"}')
        if not available:
            raise AssertionError(('incomplete induction',missing))
    else:
        print(f'COMPLETE. Verified {len(results)} certificates and {total_scalar}'
              f' scalar ground cases through degree cap {through}.')
        print('Grounds at most 14 use the upstream fourteen-point theorem.'
              ' Grounds above D-edge_floor are impossible by the residual'
              ' degree bound. The new induction uses the upstream 151-set'
              ' theorem for degree caps at most 74.')
        print('Certified upper sizes',
              [(D,2*D+previous[D]) for D in range(75,through+1)])
    assert not any(name.split('.')[0] in FORBIDDEN for name in sys.modules)
    return complete


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through',type=int,default=82)
    parser.add_argument('--directory',type=Path,default=ROOT/'certs')
    parser.add_argument('--available',action='store_true')
    parser.add_argument('--quiet',action='store_true')
    parser.add_argument('--certificate',type=Path)
    args=parser.parse_args()
    if args.certificate:
        result=verify_certificate(args.certificate)
        print('PASS',args.certificate.name,result)
    else:
        scope(args.through,args.directory,args.available,args.quiet)


if __name__=='__main__':
    main()
