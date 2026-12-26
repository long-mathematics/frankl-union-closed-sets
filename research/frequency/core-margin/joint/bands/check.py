"""Posterior bands and clock averaging. Run after the parent replays."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from hashlib import sha256
from itertools import combinations_with_replacement, product

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from verify_joint_grid import B, GAMMA, S, SCALE, SHA, W, sheet

P, HALF, T = 1-S, Q('.5'), Q('.67')
LAMBDA, THETA, ALPHA = Q('.3102026'), Q('.42'), Q('.255')
RATE = Q('.00004085')
CUT = Q('.57544')


def prices(values):
    a,b,c,d = values
    assert (b-a)*(T-HALF) >= (c-b)*HALF
    assert (c-b)*(1-T) <= (d-c)*(T-HALF)

    def price(x):
        if x <= HALF:
            return a+(b-a)*x/HALF
        if x <= T:
            return b+(c-b)*(x-HALF)/(T-HALF)
        return c+(d-c)*(x-T)/(1-T)
    return price


def masks(core):
    s0,th,al,rows = core.cm_check.common(core.DATA/'dm42a255.json',
                                         ('.5968','.42','.37','.255'))
    assert th == THETA and al == ALPHA and len(rows) == 30
    nodes = [v[0] for v in rows[0][-1]]
    assert all([v[0] for v in r[-1]] == nodes for r in rows)
    source = core.json.loads((core.DATA/'M.cm').read_text())
    record, = [v for v in source if core.q(v['t']) == T]
    pairs = [(i,j) for i,x in enumerate(nodes) if x<T
                   for j,y in enumerate(nodes) if y>T]
    assert len(record['planes']) == len(pairs)
    mix = [(i,j,(T-nodes[i])/(nodes[j]-nodes[i]),*map(core.q,plane))
           for (i,j),plane in zip(pairs,record['planes'])]
    groups = [rows[:23]]
    lo,hi,_,_,grid = rows[23]
    assert (lo,hi) == (Q('.30'),Q('.315'))
    for j in range(3):
        l = lo+j*Q('.005')
        h = l+Q('.005')
        z = P/(P+(l+h)/2)
        groups.append([(l,h,core.log(z).lo,core.log(1-z).lo,grid)])
    l,_,a,b,g = rows[-1]
    groups.append(rows[24:-1]+[(l,P,a,b,g)])
    end = Q(0)
    for group in groups:
        for l,h,*_ in group:
            assert end == l < h
            end = h
    assert end == P
    return s0,groups,mix


def posterior(core,s0,group,mix,price,coeff):
    # A single plane must serve at both endpoints of each band.
    assert len(coeff) == 4*len(group)
    used = 0
    for index,(lo,hi,A,C,grid) in enumerate(group):
        n,w,N,V = coeff[4*index:4*index+4]
        assert n >= N and min(w,V) >= 0
        corners = []
        for b,nu,v in [(lo,n,w),(hi,N,V)]:
            r = 2*S-Q('.06')-THETA-LAMBDA-ALPHA*(S-b)
            assert r >= 0
            cost = LAMBDA*(P*A+b*C)
            direct,base = [],[]
            for y,u,h,k,d,l in grid:
                a = cost-r*h-nu*(u-b)-v*(y-S)
                base.append(a)
                direct.append(a+k+d*(S-s0)-l*b)
                assert direct[-1]+price(y) >= 0
            corners.append((b,direct,base))
        for i,j,t,k,d,l in mix:
            def avg(v):
                return v[i]+t*(v[j]-v[i])
            if all(price(T)+avg(v)>=0 for _,v,_ in corners):
                continue
            assert all(price(T)+avg(v)+k+d*S-l*b>=0 for b,_,v in corners)
            core.cm_check.pairplane(grid[i][0],grid[j][0],T,THETA,ALPHA,k,d,l)
            used += 1
    return used


def ordinary(core,archive,idx,price,coeff,late=False,interval=None):
    knots,bare = sheet(archive.raw['plain-s07.txt'],0)
    core.plain(archive.raw['plain-s07.txt'])
    knots2,mark = sheet(archive.raw['R1-b05.txt' if late else 'M-b05.txt'],idx)
    grid = sorted(set(knots+knots2))
    n = len(grid)
    assert (n,len(coeff)) == (108,324) and HALF in grid and grid[0]==0 and grid[-1]==1
    lo,hi = [(CUT,Q('.5775')),(Q('.5775'),Q('.58'))][idx]
    if late:
        lo,hi = Q('.58'),Q('.5825')
    if interval is not None:
        lo,hi = interval
    g,A,C = coeff[:n],coeff[n:2*n],coeff[2*n:]
    b = 3*B-1+GAMMA*Q('.1316')
    assert min(coeff)>=0 and max(A)<=b
    h = [core.entropy_floor(x) for x in grid]
    cost = [GAMMA*price(x) for x in grid]
    term = [[b*h[j]-cost[j]-g[i]*(x-S)-A[i]*(h[j]-lo)-C[i]*(hi-h[j])
             for j,x in enumerate(grid)] for i in range(n)]
    worst = None
    count = 0
    for u,v in combinations_with_replacement(range(n-1),2):
        x,y = grid[u],grid[v]
        a,d,f,k = [(1-W)*l+W*r for l,r in zip(mark(x,y),bare(x,y))]
        for i,j in product((u,u+1),(v,v+1)):
            x,y = grid[i],grid[j]
            z = (a*x+f*(1-x))*y+(d*x+k*(1-x))*(1-y)+(term[i][j]+term[j][i])/2
            worst = z if worst is None else min(worst,z)
            count += 1
    assert count == 23112 and worst >= (Q('.00003146') if late else RATE)*hi, (worst/hi,idx)
    return worst/hi


def bridge(core, tmp):
    archive = core.Archive()
    plain = sorted((core.q(r['lo']),core.q(r['hi']),core.q(r['base']),core.q(r['tilt']))
                   for d in archive.strips['plain'].values() for r in d['rows'])
    data = archive.strips['M']['b042']
    assert core.q(data['gamma']) == Q('.13626373627')
    assert len(data['rows']) == 3 and all('cm' in r for r in data['rows'])
    raw = archive.raw['M-b042.txt']
    assert int(raw[-6].split()[1]) == Q('.575')*SCALE
    knots = [core.q(int(t)) for t in raw[2].split()]
    coeff = [core.q(int(t)) for t in raw[-2].split()]
    assert len(knots)==len(coeff)==58
    for x,c in zip(knots,coeff):
        assert c<=Q('.032')*(1-x)+Q('.075')*core.entropy_floor(x)
    maximum = Q('.032')*(1-S)+Q('.075')*CUT
    records = core.json.loads((core.DATA/'M.cm').read_text())
    profiles = {core.q(r['t']):tuple(core.q(v[k]) for k in ('M','L','C'))
                for r in records for v in r['profiles']}
    cfg = dict(core.CFG,gamma=core.q(data['gamma']))
    extra,price = core.charge_tables(data,0,cfg,[],profiles)
    sheet_path = tmp/'M-b042.txt'
    sheet_path.write_text('\n'.join(raw)+'\n')
    _,hi,score,_ = core.verify(sheet_path,B,S,extra=extra,penalty=price)[-1]
    assert hi == Q('.575')
    z = (1-W)*(score-maximum*(CUT-hi))+W*core.smallest(plain,hi,CUT)
    assert z >= RATE*CUT
    print('Extension rate x 10^11 floored',z*SCALE//CUT)


def late_table(core, tmp):
    archive = core.Archive()
    prices0 = sorted((core.q(r['lo']),core.q(r['hi']),core.q(r['base']),core.q(r['tilt']))
                     for d in archive.strips['plain'].values() for r in d['rows'])
    original = core.verify
    others = []

    def observe(path,*args,**kwargs):
        rows = original(path,*args,**kwargs)
        data = archive.strips['R1'][path.stem[3:]]
        w = 1-GAMMA/core.q(data['gamma'])
        assert w in (0,W)
        for l,h,z,_ in rows:
            if l >= Q('.5825'):
                if w:
                    z = (1-w)*z+w*core.smallest(prices0,l,min(h,Q('.675')))
                others.append(z/h)
        return rows

    core.verify = observe
    try:
        core.section(archive,1,tmp,prices0,core.models())
    finally:
        core.verify = original
    assert len(others)==30 and min(others)>Q('.00003146')
    print('Remaining late rates x 10^11 minimum floored',min(others)*SCALE//1)
    data = archive.strips['R1']['b05']
    assert core.q(data['gamma']) == Q('.13626373627')
    row = data['rows'][0]
    assert (core.q(row['lo']),core.q(row['hi'])) == (Q('.58'),Q('.5825'))
    a = Q(row['shift'],10**6)
    top = max(v for _,v in row['prices'])

    def price(x):
        return max(m+v*core.u(x)+(top-v)*a*(x-S) for m,v in row['prices'])/10**6

    coeff = [Q(int(v),SCALE) for v in (HERE/'late.txt').read_text().split()]
    rate = ordinary(core,core.Archive(),0,price,coeff,late=True)
    print('First late rate x 10^11 floored',rate*SCALE//1)


def scalar(core):
    import verify_duo
    # Earlier table rates are floored in units of 10^-13.
    rates = [Q(v,10**13) for v in (284208736,1560983479,1483135049,
                                   840615685,812912827,420594182,1465280351)]
    late = Q('.00003146')
    early = list(map(Q,('.00014831','.00004205','.00008129')))
    assert min(rates[1:3]) >= early[0]
    assert min(rates[5:7]) >= early[1] and min(rates[3:5]) >= early[2]
    avg = (16*late+early[0]+2*early[1]+early[2])/20
    clock = Q('.00004085')
    assert min(early)>avg>=clock>late
    print('Clock mean',avg)
    N,z,reserve = Q('1.515'),Q('1.415')*Q('.0000018'),Q('.00005')
    C = 2*N*S-B-1+GAMMA*Q('.1316')-reserve
    C -= 2*GAMMA*(Q('.315')+100*z/Q('.723'))/(2*Q('.69314'))
    assert core.LN2[0]>=Q('.69314') and C>24*N*z and C*Q('.000001')>N*z*z
    verify_duo.small(S,N,Q('.1'),C,z)
    rho,K = Q('.000002'),Q('1.389')
    alpha = (clock-rho)/(2*S-1+Q('.035976'))
    assert 0<alpha<Q('.000332')
    rate = rho+alpha*(2*S-1)
    assert rate == clock-Q('.035976')*alpha
    assert min(RATE,reserve)>=clock
    delta = rate/(K+alpha)
    nu = 1-Q('.5')/(K+alpha)
    bound = P/(1-delta)
    assert bound>Q('.40421009919') and nu>Q('.64')
    assert bound-Q(15947421997,39453612680)>Q('.00000321131')
    print('Small end passed at',reserve)
    print('alpha',alpha,'delta',delta,'nu',nu,'bound',bound)


def verify(core):
    archive = core.Archive()
    s0,groups,mix = masks(core)
    rows = (HERE/'witness.txt').read_text().splitlines()
    assert len(rows) == 10
    for i,line in enumerate(rows):
        idx,j = divmod(i,5)
        values = [Q(int(t),SCALE) for t in line.split()]
        price = prices(values[:4])
        group = groups[j]
        if (idx,j)==(0,1):
            (lo,hi,_,_,grid), = group
            z = P/(P+lo)
            group = [(lo,hi,core.log(z).lo,core.log(1-z).lo,grid)]
        used = posterior(core,s0,group,mix,price,values[4:-324])
        rate = ordinary(core,archive,idx,price,values[-324:])
        print('strip',idx,'group',j,'mixed uses',used,'rate x 10^11 floored',rate*SCALE//1,flush=True)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit('Use python3 -IBS check.py /path/to/certificate.zip')
    path = Path(sys.argv[1])
    if sha256(path.read_bytes()).hexdigest()!=SHA:
        raise SystemExit('Unexpected upstream archive')
    with TemporaryDirectory() as d, ZipFile(path) as source:
        source.extractall(d)
        sys.path.insert(0,str(Path(d)/'certificate'))
        import core
        scalar(core)
        bridge(core,Path(d))
        verify(core)
        late_table(core,Path(d))
