"""Supplement to ../margins.py. Uses the same pinned, reviewed SZ v1 archive."""
from bisect import bisect_right
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

SHA = 'd63b7a6ecab39c20d0a2e7b691bac3b1b0ffc04c6edf47bb51590fe44dc2116c'
S, B, GAMMA = Q('.5958'), Q('.765'), Q('.124')
R = Q('.00002770')
SCALE = 10**11
W = 1-GAMMA/Q('.13626373627')


def audit_remainder(core, tmp):
    """Repeat all M rows, taking the minimum outside the two replaced rows."""
    archive = core.Archive()
    _, plain, _ = core.plain_section(archive, tmp)
    original = core.verify
    rates = []

    def observe(path, *args, **kwargs):
        rows = original(path, *args, **kwargs)
        meta = archive.strips['M'][path.stem[2:]]
        w = 1-GAMMA/core.q(meta['gamma'])
        assert w in (0, W)
        for lo, hi, score, _ in rows:
            if hi <= Q('.575'):
                if w:
                    score = (1-w)*score+w*core.smallest(plain, lo, hi)
                rates.append(score/hi)
        return rows

    core.verify = observe
    try:
        core.section(archive, 0, tmp, plain, core.models())
    finally:
        core.verify = original
    assert len(rates) == 75 and min(rates) >= R
    print('Other M strips:', len(rates), 'minimum rate x 10^11 floored:', min(rates)*SCALE//1)


def sheet(lines, row):
    """Index original L plus the original offset for this row."""
    n, count, k = map(int, lines[0].split())
    assert 0 <= row < k and count == n*(n-1)//2
    assert list(map(int, lines[1].split())) == [B*SCALE, S*SCALE]
    grid = [Q(int(x), SCALE) for x in lines[2].split()]
    assert len(grid) == n and grid == sorted(set(grid))
    off = list(map(int, lines[3+3*count+6*row+5].split()))
    assert len(off) == count
    matrix = {}
    for a, ij in enumerate(combinations_with_replacement(range(n-1), 2)):
        matrix[ij] = [Q(int(x)+off[a], SCALE) for x in lines[3+3*a].split()]
        assert len(matrix[ij]) == 4

    def value(x, y):
        return matrix[bisect_right(grid, x)-1, bisect_right(grid, y)-1]

    return grid, value


def check_joint(core):
    archive = core.Archive()
    data = archive.strips['M']['b05']
    assert core.q(data['gamma']) == Q('.13626373627')
    assert [tuple(core.q(row[k]) for k in ('lo', 'hi', 'cm')) for row in data['rows']] == [
        (Q('.575'), Q('.5775'), Q('.67')), (Q('.5775'), Q('.58'), Q('.67'))]
    # The full profile check is in core.section. Only its coefficients enter here.
    source = core.json.loads((core.DATA/'M.cm').read_text())
    profile, = [p for v in source if core.q(v['t']) == Q('.67') for p in v['profiles']]
    m, l, c = (core.q(profile[k]) for k in ('M', 'L', 'C'))
    assert min(l,c) >= 0
    plain = archive.raw['plain-s07.txt']
    core.plain(plain)
    knots, bare = sheet(plain, 0)
    b = 3*B-1+GAMMA*Q('.1316')
    ends = list(map(Q, ['.575', '.57625', '.576875', '.5775', '.57875', '.58']))
    rows = Path(__file__).with_name('multipliers.txt').read_text().splitlines()
    assert len(rows) == len(ends)-1
    for a, (lo, hi) in enumerate(zip(ends, ends[1:])):
        grid, mark = sheet(archive.raw['M-b05.txt'], int(lo >= Q('.5775')))
        X = sorted(set(knots+grid))
        n = len(X)
        assert n == 108 and X[0] == 0 and X[-1] == 1 and Q('.5') in X
        H = [core.entropy_floor(x) for x in X]
        T = [GAMMA*(m+l*core.u(x)-c*core.cm_check.psi(x,Q('.67'))) for x in X]
        vals = [Q(int(v), SCALE) for v in rows[a].split()]
        assert len(vals) == 3*n and min(vals) >= 0
        g,A,C = vals[:n], vals[n:2*n], vals[2*n:]
        assert max(A) <= b

        def term(i, j):
            return b*H[j]-T[j]-g[i]*(X[j]-S)-A[i]*(H[j]-lo)-C[i]*(hi-H[j])

        terms = [[term(i,j) for j in range(n)] for i in range(n)]
        worst = None
        count = 0
        for u,v in combinations_with_replacement(range(n-1), 2):
            L = [(1-W)*p+W*q for p,q in zip(mark(X[u],X[v]),bare(X[u],X[v]))]
            for i,j in product((u,u+1),(v,v+1)):
                x,y = X[i],X[j]
                val = (terms[i][j]+terms[j][i])/2
                val += L[0]*x*y+L[1]*x*(1-y)+L[2]*(1-x)*y+L[3]*(1-x)*(1-y)
                worst = val if worst is None else min(worst,val)
                count += 1
        assert count == 23112 and worst >= R*hi
        print(lo, hi, count, 'corners, rate x 10^11 floored:', worst*SCALE//hi, flush=True)


def constants(core):
    import verify_duo
    N = Q('1.515')
    z = Q('1.415')*Q('.0000018')
    reserve = Q('.00003')
    C = 2*N*S-B-1+GAMMA*Q('.1316')-reserve
    C -= 2*GAMMA*(Q('.315')+100*z/Q('.723'))/(2*Q('.69314'))
    assert core.LN2[0] >= Q('.69314') and C > 24*N*z and C*Q('.000001') > N*z*z
    verify_duo.small(S,N,Q('.1'),C,z)
    rho,K = Q('.000002'), Q('1.389')
    alpha = (R-rho)/(2*S-1+Q('.03562'))
    assert 0 < alpha < Q('.000332')
    rate = rho+alpha*(2*S-1)
    assert rate == R-Q('.03562')*alpha
    assert min(reserve,Q('.00002842'))-Q('.035976')*alpha >= rate
    delta = rate/(K+alpha)
    nu = 1-Q('.5')/(K+alpha)
    bound = (1-S)/(1-delta)
    assert bound > Q('.40420688787') and nu > Q('.64')
    old = Q(2126275533073,5260386890946)
    assert bound-old > Q('.00000172632')
    print('Small end passed at', reserve)
    print('alpha',alpha,'delta',delta,'nu',nu,'bound',bound)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Use python3 -IBS verify_joint_grid.py /path/to/certificate.zip')
    path = Path(sys.argv[1])
    if sha256(path.read_bytes()).hexdigest() != SHA:
        raise SystemExit('Unexpected upstream archive')
    with TemporaryDirectory() as d, ZipFile(path) as archive:
        tmp = Path(d).resolve()
        archive.extractall(tmp)
        sys.path.insert(0,str(tmp/'certificate'))
        import core
        constants(core)
        check_joint(core)
        audit_remainder(core, tmp)
