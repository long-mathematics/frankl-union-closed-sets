"""Integer contradiction in the conditional fifteen-point relaxation."""
import gzip,json,sys
from pathlib import Path
import hashlib
from math import comb
from itertools import chain
folder=Path(__file__).resolve().parent
here=folder.parent/"middle"
manifest=(here/"SHA256SUMS").read_bytes()
if hashlib.sha256(manifest).hexdigest()!="faf6fd08b805d77c66e8a0a592b5c000064815691aaeeb752fdc35d8eb17bf60":
    raise ValueError("wrong version of middle")
for line in manifest.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((here/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(here))
src=folder.parent/"predecessors"
prior=(src/"SHA256SUMS").read_bytes()
if hashlib.sha256(prior).hexdigest()!="e5a2b232897b94491bfa4fec8347c5174a21cb1af7202f091ed0e49293f019e7":
    raise ValueError("wrong version of predecessors")
for line in prior.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((src/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(src))
sys.path.insert(0,str(folder))
old=folder.parent/"harmonic"
for name,digest in (("harmonic.py","d71d1295aecf4732e1668edf71cc0b51cb1d635857fcd01ec2769b8ee22a1663"),("cube.py","18dce30d6e825d65cbf363ec0c248fc881ee2376a287cf14099bdb921a870ed7")):
    if hashlib.sha256((old/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(old))
previous=folder.parent/"transport"
files=(previous/"SHA256SUMS").read_bytes()
if hashlib.sha256(files).hexdigest()!="90eee1237511e568c36709b0e1a1e45d828a1ed5eeef5185572c873d14419b28":
    raise ValueError("wrong version of transport")
for line in files.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((previous/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(previous))
sections=folder.parent/"fibres6"
source=(sections/"SHA256SUMS").read_bytes()
if hashlib.sha256(source).hexdigest()!="84ef71c7ce2a3e33e6306faca2ce41d36ce99c6a4b1a335c5cf98c5350cafac3":
    raise ValueError("wrong version of fibres6")
for line in source.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((sections/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(sections))
rankdir=folder.parent/"rankbounds"
pin=(rankdir/"SHA256SUMS").read_bytes()
if hashlib.sha256(pin).hexdigest()!="98b68fd308b64f4aa944c2dcd86eeb97cb410b7114c18132f13d2dc728f342bb":
    raise ValueError("wrong version of rankbounds")
for line in pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((rankdir/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(rankdir))
anchors=folder.parent/"anchored"
anchor_pin=(anchors/"SHA256SUMS").read_bytes()
if hashlib.sha256(anchor_pin).hexdigest()!="99221bec36259bc3f6213d3263fea4495591b2a54f39f898a3829547cf39b1f8":
    raise ValueError("wrong version of anchored")
for line in anchor_pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((anchors/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(anchors))
sixranks=folder.parent/"sixranks"
pin=(sixranks/"SHA256SUMS").read_bytes()
if hashlib.sha256(pin).hexdigest()!="bbfeaee12b1d483701d19c3cc80c82a48adff2cb7e577eb7564741a26d82a790":
    raise ValueError("wrong version of sixranks")
for line in pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((sixranks/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(sixranks))
pairdir=folder.parent/"fourpairs"
pin=(pairdir/"SHA256SUMS").read_bytes()
if hashlib.sha256(pin).hexdigest()!="7314e16af59ed720296d6597d3ee142d9ca1c19ae5db5f755b3608af52e9e1fc":
    raise ValueError("wrong version of fourpairs")
for line in pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((pairdir/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(pairdir))
pairsections=folder.parent/"pairsections"
pin=(pairsections/"SHA256SUMS").read_bytes()
if hashlib.sha256(pin).hexdigest()!="25ccf206324c2f35887e6b1472bacfea420f66b32673d4f820ac2921c012e39b":
    raise ValueError("wrong version of pairsections")
for line in pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((pairsections/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(pairsections))
gramdir=folder.parent/"pairgrams"
pin=(gramdir/"SHA256SUMS").read_bytes()
if hashlib.sha256(pin).hexdigest()!="50d6ead247d79b761539a8a67643aa78a8bc4cfd71961a9db23c182c17ee9f5c":
    raise ValueError("wrong version of pairgrams")
for line in pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((gramdir/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(gramdir))
markdir=folder.parent/"markedexterior"
pin=(markdir/"SHA256SUMS").read_bytes()
if hashlib.sha256(pin).hexdigest()!="06b579bf38106cc4632f8464cad8c62f3f965d0252885061381b321d853b8ab0":
    raise ValueError("wrong version of markedexterior")
for line in pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((markdir/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(markdir))
labeldir=folder.parent/"labelled"
pin=(labeldir/"SHA256SUMS").read_bytes()
if hashlib.sha256(pin).hexdigest()!="b8749505339b35f97aabfcf9147c6b656f888ad9d518a14d364b52dff2e8e4e5":
    raise ValueError("wrong version of labelled")
for line in pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((labeldir/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(labeldir))
splitdir=folder.parent/"split"
pin=(splitdir/"SHA256SUMS").read_bytes()
if hashlib.sha256(pin).hexdigest()!="62f7bc8b6fd067499c51f343062fffec5fe5e80f614e794a1d96c51b8b7069c0":
    raise ValueError("wrong version of split")
for line in pin.decode().splitlines():
    digest,name=line.split()
    if hashlib.sha256((splitdir/name).read_bytes()).hexdigest()!=digest:
        raise ValueError(name)
sys.path.insert(0,str(splitdir))
from residual19 import residual
from centered import centerforms
from remainder import remainder
from labelled import fullforms
from incidence import incforms
from triangles import tri_rows
from markmom import marked,marked_sections
from fourgram import forms
from eventgram import additional_grams
from flag4 import flag4
from conditional import rows as detailed
from fullsix import additional
from shifted import selected
from lowerhull import rank_rows,sharp
from profiles import check_profiles
from twotri import section_rows
from layer import layer
from maximum import maximum
from transport import transport
from harmonic import harmonics
from cube import cubes
from flagged import newrows,hulls
from shapes import shape_rows
from traces import check_traces
from check import system,blocks
from carry import carry,edge, integral, joincuts, axes,bands,swaps,chosen,fibers
from slacks import crossed
from hostcuts import hostcuts
from unioncuts import direct,unioncuts
from inside import tagged,cond,interior
from compact import compact
from rankcross import insidecuts
from collections import Counter
def check_envelopes():
    # Count integers below n by partition at each 1-bit of n.
    def tail(n,threshold):
        count=ones=0
        for i in reversed(range(n.bit_length())):
            if (n>>i)&1:
                count+=sum(comb(i,r) for r in range(i+1) if ones+r>threshold)
                ones+=1
        return count
    tested=0
    for a in range(6,15):
        for b in range(1,a-1):
            lines=sharp(a,b)
            assert lines and all(dx>0 for dx,dy,c in lines)
            for x in range(1,2**a):
                n=x if x<2**(a-1) else x+1
                k=(n-1).bit_length()
                y=comb(k,b)+tail(n,k-b)-1
                assert all(dx*y<=dy*x+c for dx,dy,c in lines)
                tested+=1
    print("Checked envelope at",tested,"threshold and size pairs")

def check_six(path):
    data=Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest()=="cd133f0e4cd52b5348ac1205da23a1a57e77e3fcce8e6c5c5113c2a0f4e39ee5"
    rays=json.loads((sixranks/"facet6.json").read_text())
    assert len(rays)==87
    assert all(len(w)==6 and all(type(v) is int for v in w) for w in rays)
    rows=data.splitlines()
    assert len(rows)==11981
    for line in rows:
        row=tuple(map(int,line.split()))
        assert len(row)==6 and row[-1]==1
        assert all(0<=x<=comb(6,j) for j,x in enumerate(row,1))
        assert all(sum(x*v for x,v in zip(row,w))<=0 for w in rays)
    print("Checked",len(rays),"inequalities on",len(rows),"six-point rank profiles")

def verify():
    center19=json.loads((folder/"center19.json").read_text())
    label19=json.loads((folder/"label19.json").read_text())
    tri19=json.loads((folder/"tri19.json").read_text())
    assert (len(center19),len(label19),len(tri19))==(45,474,452)
    print("Further centered, labelled and triangle rows",len(center19),len(label19),len(tri19))
    center18=json.loads((splitdir/"center18.json").read_text())
    label18=json.loads((splitdir/"label18.json").read_text())
    tri18=json.loads((splitdir/"tri18.json").read_text())
    assert (len(center18),len(label18),len(tri18))==(89,480,33)
    print("New centered, labelled and triangle rows",len(center18),len(label18),len(tri18))
    directions=json.loads((labeldir/"label16.json").read_text())
    assert len(directions)==1063
    print("Labelled directions",len(directions))
    incidence=json.loads((labeldir/"inc17.json").read_text())
    triangles=json.loads((labeldir/"tri17.json").read_text())
    assert len(incidence)==60 and len(triangles)==1453
    print("Incidence directions",len(incidence),"triangle inequalities",len(triangles))
    ranks=json.loads((markdir/"fg15.json").read_text())
    events=json.loads((markdir/"ev15.json").read_text())
    assert len(ranks)==66 and len(events)==1258
    assert all(all(type(i)==int for i in b) and 5<=sum(b)<=14 for b,_ in events)
    print("Additional rank and event directions",len(ranks),len(events))
    ids=json.loads((pairsections/"tags.json").read_text())
    assert len(ids)==7570
    for a,mask,u,absent,index in ids:
        assert all(type(x) is int for x in [*a,mask,*u,absent,index])
        assert len(a)==4 and len(u)==8 and index>=0
    print("Conditional sections",len(ids))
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
    for yes in (False,True):
        print("Exactly three disjoint triples",yes)
        with gzip.open(folder/('yes.json.gz' if yes else 'no.json.gz'),'rt')as f:
            lo,hi,unit,lam,ds=json.load(f)
        assert all(type(t)==int for t in (lo,hi,unit))
        assert (lo,hi,unit)==(835,941,10**40)
        assert len(lam)==(768463 if yes else 721369) and len(ds)==7874
        assert all(type(w)==int and w>=0 for w in lam)
        for filename,n in (("edges.json",6),("carry.json",8)):
            for key in json.loads((here/filename).read_text()):
                assert len(key)==n and all(type(i)==int for i in key)
        z=Counter()
        rows=chain(system(3,lo,hi,"bri"),axes(3),bands(3,lo,hi),swaps(3),joincuts(3,json.loads((here/"upperforms.json").read_text())),(w for _,w in fibers(3,chosen("upperfaces.json"))),integral(3,lo,hi),(edge(3,*k)for k in json.loads((here/"edges.json").read_text())),(carry(3,*k)for k in json.loads((here/"carry.json").read_text())),crossed(lo,hi),[{(3,):455,():-3}],hostcuts(),direct(),(row for _,row in unioncuts()),tagged(),cond(),insidecuts(),newrows(),shape_rows(lo,hi),joincuts(3,json.loads((sixranks/"links.json").read_text())),harmonics(json.loads((sixranks/"rays.json").read_text())),cubes(),layer(),maximum(),transport(lo),section_rows(inequalities),rank_rows(),selected(tags),additional(extra))
        if yes:
            rows=chain(rows,flag4(lo,hi),detailed(ids),forms(ranks),additional_grams(events),marked(lo,hi),marked_sections(inequalities),fullforms(directions),incforms(incidence),tri_rows(triangles),
                       centerforms(center18),remainder(lo,hi),fullforms(label18),tri_rows(tri18),
                       centerforms(center19),fullforms(label19),tri_rows(tri19),[{():1,(380,3,0,0,0,0):-1}])
        else:
            rows=chain(rows,residual(lo,hi))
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
        z[()]-=(2-120 if yes else 2)*unit
        z[(380,3,0,0,0,0)]-=(120 if yes else -300)*unit
        for a in range(3,15):
            z[(a,)]-=comb(15,a)*unit
        constant=z.pop(())
        cost=sum(-v for v in z.values() if v<0)
        print('Integer vectors',sum(map(len,ds)))
        print('Constant after subtracting objective',constant)
        print('Maximum loss on unit intervals',cost)
        print('Upper numerator',cost-constant,'denominator',unit)
        threshold=2*((cost-constant+unit)//(2*unit))+1
        print('Margin below',threshold,'in numerator units',threshold*unit+constant-cost)
        assert cost-constant < threshold*unit
        assert threshold<=941
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    verify()
