"""Verify the high-entropy part of one box for 579 to 599, inclusive."""
import hashlib
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
prev=here.parent/"six"
manifest=(prev/"SHA256SUMS").read_bytes()
assert hashlib.sha256(manifest).hexdigest()=="fe1555d06f5a263c8a057568f37836dbbc5044018efe6c3f2470547061034112"
for line in manifest.decode().splitlines():
    digest,name=line.split()
    assert hashlib.sha256((prev/name).read_bytes()).hexdigest()==digest
sys.path[:0]=[str(here),str(prev)]
sys.argv=[sys.argv[0],str(here.parent/"frontier"),"1"]
import transfer
import six
six.M=599
from six import check, tables, edge, step, S, improved, mul, roof, up, el, eu

def high_case(start,box,arr,terms,N,f,pad,c2,need,end,marks):
    assert (start,end,marks)==(579,599,15)
    assert box==[405,406,221,222,178,179]
    p,q,h,k,w,y=box
    unit=S//10**8
    assert arr[:3]==[v*unit for v in (-503412113,1270442600,630000000)]
    assert [(i,v)for v,(i,_,_) in zip(arr[8:],terms,strict=True)if v]==[
        (-14,229702030*unit),(-16,141274425*unit)]
    z=up(S**3,start*(h*step)**2)
    A=el(arr[0]+sum(arr[8:]))
    credit=max(mul(S-eu(-j*100*step),A)-roof(j*100*step,z) for j in range(31))
    need-=credit//end
    B=improved(q,k,28)
    print("Required after empty credit, scaled by 599 and 1e16",need*end)
    print("Six baseline gains on this scale",6*B*end)
    assert 155*(3819*2000-1074**2)>50*20*10**6
    assert edge.f(334*step)>=309*step
    middle=min(381*b*(594*step-up(b*S,309))//10**6 for b in (28,155))
    print("Five baselines and one middle gain",(5*B+middle)*end)
    assert 5*B+middle>=need
    extra=transfer.check()
    assert (need-6*B)*end*transfer.S <= extra*S
    return 42

box,node=json.loads((here/"cell.json").read_text())
assert node[0]==90 and 88 in tables.used()
check.suffix=high_case
assert check.cell(box,node,[(15,579,599)],meshes=(4000,))==42
print("Passed the stated high-entropy branch only")
