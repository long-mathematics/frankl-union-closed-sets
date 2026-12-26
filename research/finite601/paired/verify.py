"""Replay one interval using integer multipliers. Requires the two profile lists."""
import sys
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
import inherited
from replay import *
sixranks=folder
from paired import improve

def verify(directory=root,upper_limit=929,target=839,extra_rows=(),count=684648,lower_limit=601):
    check_six(sys.argv[2])
    extra=json.loads((sixranks/"extra.json").read_text())
    assert len(extra)==9830 and len(set(map(tuple,extra)))==9830
    assert all(all(type(i) is int for i in tag) for tag in extra)
    print("Extra rows",len(extra))
    tags=json.loads((anchors/"shift.json").read_text())
    assert len(tags)==2660 and len(set(map(tuple,tags)))==2660
    assert all(all(type(i) is int for i in tag) for tag in tags)
    print("Anchored rows",len(tags))
    check_envelopes()
    inequalities=check_profiles(sys.argv[1])
    check_traces(hulls())
    with gzip.open(directory/"prices.json.gz","rt") as f:
        lo,hi,unit,lam,ds=json.load(f)
    assert all(type(t)==int for t in (lo,hi,unit))
    assert (lo,hi,unit)==(lower_limit,upper_limit,10**40)
    assert len(lam)==count and len(ds)==7874
    assert all(type(w)==int and w>=0 for w in lam)
    for filename,n in (("edges.json",6),("carry.json",8)):
        for key in json.loads((here/filename).read_text()):
            assert len(key)==n and all(type(i)==int for i in key)
    z=Counter()
    rows=chain(system(3,lo,hi,"bri"),axes(3),bands(3,lo,hi),swaps(3),joincuts(3,json.loads((here/"upperforms.json").read_text())),(w for _,w in fibers(3,chosen("upperfaces.json"))),integral(3,lo,hi),(edge(3,*k)for k in json.loads((here/"edges.json").read_text())),(carry(3,*k)for k in json.loads((here/"carry.json").read_text())),crossed(lo,hi),[{(3,):455,():-3}],hostcuts(),direct(),(row for _,row in unioncuts()),tagged(),cond(),insidecuts(),newrows(),shape_rows(lo,hi),joincuts(3,json.loads((sixranks/"links.json").read_text())),harmonics(json.loads((sixranks/"rays.json").read_text())),cubes(),layer(),maximum(),transport(lo),section_rows(inequalities),rank_rows(),selected(tags),additional(extra))
    rows=chain(rows,improve(lo,hi),extra_rows)
    for w,row in zip(lam,rows,strict=True):
        for k,v in row.items():
            assert type(v)==int
            z[k]+=w*v
    for (U,G,_),D in zip(chain(blocks(3,"pre"),compact()),ds,strict=True):
        assert all(len(d)==len(U) and all(type(x)==int for x in d) for d in D)
        for i,line in enumerate(G):
            for j,r in enumerate(line):
                w=sum(d[i]*d[j] for d in D)
                for k,v in r.items():
                    assert type(v)==int
                    z[k]-=w*v

    print('Odd sizes',lo,'to',hi,'linear rows',len(lam),'Gram blocks',len(ds))
    z[()]-=2*unit
    for a in range(3,15):
        z[(a,)]-=comb(15,a)*unit
    constant=z.pop(())
    upper=sum(-v for v in z.values() if v<0)-constant
    print("Upper numerator",upper,"denominator",unit)
    ceiling=2*((upper-unit)//(2*unit))+1
    if target<lo:
        assert upper<lo*unit
        print("Contradiction throughout the interval")
    else:
        print("Odd ceiling",ceiling)
    assert ceiling<=target<hi

if __name__=="__main__":
    verify()
