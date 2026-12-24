"""Supplement to the pinned SZ replay. Python 3.10+ with assertions."""
from collections import Counter
from math import factorial
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import sys

SHA = "d63b7a6ecab39c20d0a2e7b691bac3b1b0ffc04c6edf47bb51590fe44dc2116c"
S, B, GAMMA, ETA = map(Q, (".5958", ".765", ".124", ".03"))
RATE, OLD, N = map(Q, (".00004085", ".000002", "1.515"))
C = 2*N*S-B-1+GAMMA*(2*S-1-2*ETA)-RATE
CAP, LOWER = Q(".12"), Q("1.38628")
assert C == Q(".05655155") and 2*S-1-2*ETA == Q(".1316")


def normal(b, new):
    return min((Q(".314") if new else Q(".315"))+100*b, Q(".4256"))


def boxes(data, reports, gaps, rate=RATE):
    DIFF = rate-OLD
    C = 2*N*S-B-1+GAMMA*(2*S-1-2*ETA)-rate
    assert C > 0 and DIFF >= 0
    stats = Counter()
    slopes = sorted(map(tuple, data["slopes"]))
    assert slopes[0] == (Q(".31596"), Q("5.22"))
    assert slopes[-1] == (Q(".4256"), 0)

    def switch(b, new):
        price = min(a+v*b for a,v in slopes)
        if new:
            price = min(price, normal(b, True), Q(".31565")+Q("6.14")*b)
        return price

    # A horizontal subdivision for the b parameter. The upper endpoint
    # prices below are monotone on the full interval.
    cuts = list(map(Q, ("0", ".0000003", ".000001")))
    cuts += [g[0] for g in reports["groups"]] + [Q(".0548"), Q(".1")]
    assert all(x<y for x,y in zip(cuts,cuts[1:]))
    assert CAP/LOWER < cuts[-1]
    assert sum(Q("11.2")**j / factorial(j) for j in range(41)) > 1/(Q(".05")*Q(".000295"))
    assert Q("12.2")*Q(".05") < Q(".723")*Q(".90")

    # Match each gap with its own checked row and sector.
    n = 0
    for a,b,rows in zip(data["edges"], data["edges"][1:], data["groups"]):
        sine = 2*b/(1+b*b)
        low_sine = 2*a/(1+a*a)
        for row in rows:
            l,h = row[:2]
            g,bmax,checked = gaps[n]
            n += 1
            assert row == checked
            assert 0 < bmax <= min(CAP/LOWER, sine*h/Q(".723"))
            if g >= DIFF*CAP:
                stats["whole bands"] += 1
                continue
            stats["refined bands"] += 1
            xi = row[-1] if len(row)==10 else row[7]
            signed = len(row)==11
            if not signed:
                assert 0 <= xi <= 1
                price = xi*normal(bmax,False)+(1-xi)*switch(bmax,False)

            def poly(z):
                return row[5]*z-N*z*z
            bias = g-min(poly(l),poly(h))
            for j in range(32):
                z0 = l+(h-l)*j/32
                z1 = l+(h-l)*(j+1)/32
                margin = bias+min(poly(z0),poly(z1))
                if margin >= DIFF*CAP:
                    stats["moment only"] += 1
                    continue
                lower = Q(0)
                if low_sine >= Q(".90") and l >= Q(".000295"):
                    norm2 = ((a+b)**2+(1-a*b)**2)/(1+a*b)**2
                    assert low_sine**2 >= Q(".90")**2*norm2
                    lower = Q(".05")*z0
                upper = min(bmax,sine*z1/Q(".723"))
                assert 0 <= lower <= upper <= cuts[-1]
                for x,y in zip(cuts,cuts[1:]):
                    lo,hi = max(x,lower),min(y,upper)
                    if lo>hi:
                        continue
                    # First use the cap on e in the elementary comparison.
                    cost = 2*GAMMA*normal(hi,True)
                    if C*LOWER >= cost and (C*LOWER-cost)*lo >= N*z1*z1:
                        stats["elementary"] += 1
                        continue
                    intercept = margin-DIFF*N*z1*z1/C
                    if signed:
                        offset = max(0,lo-row[-1],row[-1]-hi)
                        intercept += GAMMA*offset**2
                        gain = 2*GAMMA*Q(".00055")
                    else:
                        actual = xi*normal(hi,True)+(1-xi)*switch(hi,True)
                        gain = 2*GAMMA*(price-actual)
                    assert gain >= 0
                    slope = gain-DIFF*cost/C
                    assert min(intercept+slope*t for t in (lo,hi)) >= 0, (
                        n,j,lo,hi,intercept,slope)
                    stats["signed" if signed else "ordinary"] += 1
    assert n == len(gaps) == 637
    print("Refinement", sorted(stats.items()), flush=True)


def verify_inputs(root):
    sys.path.insert(0,str(root/"certificate"))
    import verify
    import verify_causal
    import verify_duo
    import verify_joint
    import core
    assert core.CFG["s"] == S and core.CFG["eta"] == ETA
    assert core.CFG["gamma"] == GAMMA and core.B == B and core.low == CAP
    assert 2*core.LN2[0] >= LOWER and verify.RHO == OLD
    # Additional rows of (6.5), at mean S itself.
    verify_joint.verify(S,ETA,Q(".4785"),Q(".314"),D=100)
    verify_joint.verify(S,ETA,Q(".4589"),Q(".4385"),D=-Q(".5"))
    assert Q(".4385")-CAP/LOWER > 0
    # Retain the report witnesses, add one line to their target.
    path = core.DATA/"weightedgain124.json"
    reports = json.loads(path.read_text(),parse_float=Q,parse_int=Q)
    extra = json.loads(path.read_text())
    extra["old"][0] = .314
    extra["slopes"].insert(0,[.31565,6.14])
    revised = root/"extra.json"
    revised.write_text(json.dumps(extra))
    exact = json.loads(revised.read_text(),parse_float=Q,parse_int=Q)
    assert exact == dict(reports,old=[Q(".314"),100],
        slopes=[[Q(".31565"),Q("6.14")]]+reports["slopes"])
    verify_causal.verify(revised)
    # Observe the exact (9.5) margins in the original, unchanged comparisons.
    gaps = []
    def capture(fn,pos):
        def run(*args):
            result = fn(*args)
            row = list(args[pos])
            if len(args)==15:
                assert pos == 7 and args[-1]<0
                b0 = Q(".43905")-args[4]/(2*GAMMA)
                assert args[-1] == -GAMMA*b0*b0
                row.append(b0)
            gaps.append((result[0],args[pos+3],row))
            return result
        return run
    verify_duo.block = capture(verify_duo.block,6)
    verify_duo.duoblock = capture(verify_duo.duoblock,7)
    verify.tail()
    data = json.loads((core.DATA/"duogain124.json").read_text(),
                      parse_float=Q,parse_int=Q)
    assert data["slopes"] == reports["slopes"]
    return data, reports, gaps


def replay(root):
    boxes(*verify_inputs(root))
    assert RATE < Q(".00005")   # small end in the parent replay
    K = B+GAMMA+Q(".5")
    delta,nu = RATE/K,1-Q(".5")/K
    bound = (1-S)/(1-delta)
    assert bound == Q(11228676,27779183) > Q(".40421188772")
    assert bound-Q(319461404097,790335037970) > Q(".00000178853")
    print("Rate",RATE,"delta",delta,"nu",nu,"frequency",bound)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit("Use python3 -IBS check.py /path/to/certificate.zip")
    archive = Path(sys.argv[1])
    if sha256(archive.read_bytes()).hexdigest()!=SHA:
        raise SystemExit("Unexpected upstream archive")
    with TemporaryDirectory() as d, ZipFile(archive) as f:
        f.extractall(d)
        replay(Path(d).resolve())
