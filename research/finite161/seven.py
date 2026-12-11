from exp import *
@cache
def frontier():
    out=defaultdict(list)
    for v in sorted([tuple(map(int,l.split())) for l in load_table()],key=lambda row:(sum(row),row)):
        w=out[v[:4]]
        if not any(all(a<=b for a,b in zip(x,v)) for x in w):w.append(v)
    return [v for l in out.values() for v in l]
def seven(r,T):
    z=[v for v in frontier() if v[0]<=T]
    items=[(3,7),(3,4),(4,7),(4,4),(5,7),(6,7),(4,5),(4,6),(5,5),(5,6),(6,6),(3,5),(3,6)]
    r.eq([(('seven',i),1) for i,v in enumerate(z)]+[(F(7),-1)],'p7')
    for j,(a,b) in enumerate(items):
        (r.eq if j<=3 else r.add)([(('seven',i),v[j]) for i,v in enumerate(z)]+[(k(a,b,7),-1)],'p7',a,b)

def load_table():
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'seven'
        subprocess.run(['g++','-O3','-std=c++17',str(Path(__file__).with_suffix('.cpp')),
                        '-o',str(exe)],check=True)
        return subprocess.check_output([exe],text=True).splitlines()
