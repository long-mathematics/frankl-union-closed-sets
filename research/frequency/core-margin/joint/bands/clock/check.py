"""Updated entropy intervals and additive clock comparison, Python 3.10+."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from verify_joint_grid import B, GAMMA, S, SCALE, SHA, W, sheet

RATE = Q(".00004515")
CUT = Q(".581266")


def corner_rate(core, ar, name, idx, lo, hi, line):
    data = ar.strips[name.split('-')[0]][name.split('-')[1]]
    weight = 1-GAMMA/core.q(data["gamma"])
    assert weight in (0,W)
    row = data["rows"][idx]
    if name.startswith("M-"):
        t = core.q(row["cm"])
        assert t in (Q(".735"),Q(".725"),Q(".6725"))
        records = core.json.loads((core.DATA/"M.cm").read_text())
        profile, = [p for r in records if core.q(r["t"]) == t for p in r["profiles"]]
        m, l, c = (core.q(profile[key]) for key in ("M", "L", "C"))
        assert min(l, c) >= 0

        def price(x):
            return m+l*core.u(x)-c*core.cm_check.psi(x,t)
    else:
        assert name == "R1-b05"
        shift = Q(row["shift"], 10**6)
        top = max(v for _,v in row["prices"])

        def price(x):
            return max(m+v*core.u(x)+(top-v)*shift*(x-S)
                       for m,v in row["prices"])/10**6

    marked, f = sheet(ar.raw[name+".txt"], idx)
    if weight:
        plain, g = sheet(ar.raw["plain-s07.txt"], 0)
        core.plain(ar.raw["plain-s07.txt"])
    else:
        core.plain(ar.raw[name+".txt"])
        plain, g = [], f
    X = sorted(set(marked+plain))
    n = len(X)
    coeff = [Q(int(v), SCALE) for v in line.split()]
    assert (X[0], X[-1]) == (0,1) and Q(".5") in X
    assert len(coeff) == 3*n and min(coeff) >= 0
    h = list(map(core.entropy_floor, X))
    tax = [GAMMA*price(x) for x in X]
    b = 3*B-1+GAMMA*Q(".1316")
    G, A, C = coeff[:n], coeff[n:2*n], coeff[2*n:]
    assert max(A) <= b
    terms = [[b*h[j]-tax[j]-G[i]*(x-S)-A[i]*(h[j]-lo)-C[i]*(hi-h[j])
              for j,x in enumerate(X)] for i in range(n)]
    worst, count = None, 0
    for u,v in combinations_with_replacement(range(n-1),2):
        a,d,r,s = [(1-weight)*p+weight*q for p,q in zip(f(X[u],X[v]),g(X[u],X[v]))]
        for i,j in product((u,u+1),(v,v+1)):
            x,y = X[i],X[j]
            z = (a*x+r*(1-x))*y+(d*x+s*(1-x))*(1-y)+(terms[i][j]+terms[j][i])/2
            worst = z if worst is None else min(worst,z)
            count += 1
    print(name, idx, count, "corners, rate x 10^11 floored", worst*SCALE//hi, flush=True)
    return worst-RATE*hi


def collect(core, root, indices):
    """Recover the original scores, including the unmarked mixture."""
    original = core.verify
    tables = core.Archive()
    _, plain, _ = core.plain_section(tables,root)
    models = core.models()
    result = {}

    def observe(path, *args, **kwargs):
        rows = original(path,*args,**kwargs)
        key = "R"+str(idx) if idx else "M"
        meta = tables.strips[key][path.stem.removeprefix(key+"-")]
        weight = 1-GAMMA/core.q(meta["gamma"])
        assert weight in (0,W)
        for lo,hi,score,_ in rows:
            if weight:
                score = (1-weight)*score+weight*core.smallest(plain,lo,min(hi,Q(".675")))
            result[idx].append((lo,hi,score))
        return rows

    core.verify = observe
    try:
        for idx in indices:
            result[idx] = []
            core.section(tables,idx,root,plain,models)
            result[idx].sort()
            assert len(result[idx]) == [77,31,30,30,35,27,31,27][idx]
            yield idx, result[idx]
    finally:
        core.verify = original


def core_check(core, root):
    ar = core.Archive()
    first, second, third = (HERE/"coefficients.txt").read_text().splitlines()
    assert corner_rate(core,ar,"M-b042",2,Q(".575"),Q(".5775"),first) > 0
    late = [corner_rate(core,ar,"R1-b05",0,Q(".58"),CUT,second),
            corner_rate(core,ar,"R1-b05",1,CUT,Q(".585"),third)]
    # Previously verified minima, in units of 10^-11, through .575
    # and from .5775 to .58, including all five posterior groups.
    assert min(4516119,7968052,4581646,8669988,13355454,21034859) >= SCALE*RATE
    minima = []
    for idx, rows in collect(core,root,range(1,8)):
        surplus = list(late) if idx == 1 else []
        for lo,hi,score in rows:
            if idx == 1 and lo < Q(".585"):
                assert hi <= Q(".585")
                continue
            surplus.append(score-RATE*hi)
        minima.append(min(surplus))
        print("R",idx,"additive surplus x 10^11 floored",min(surplus)*SCALE//1,flush=True)
    a,b,c,d,e,f,g = minima
    gain = (16*a+min(b,c)+min(d,e)+2*min(f,g))/20
    print("Mean surplus x 10^11 floored", gain*SCALE//1,flush=True)
    assert gain >= 0


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use python3 -IBS check.py /path/to/certificate.zip")
    archive = Path(sys.argv[1])
    if sha256(archive.read_bytes()).hexdigest() != SHA:
        raise SystemExit("Unexpected upstream archive")
    with TemporaryDirectory() as d, ZipFile(archive) as source:
        source.extractall(d)
        sys.path.insert(0, str(Path(d)/"certificate"))
        import core
        core_check(core,Path(d))
