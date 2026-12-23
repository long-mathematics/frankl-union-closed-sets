"""Verify the one-low-bit test of one box for 579 to 599, inclusive."""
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
import mixed
import six
six.M=599
from six import check, tables, edge, step, S, improved, mul, roof, up, el, eu

def low_case(start,box,arr,terms,N,f,pad,c2,need,end,marks):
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
    print("Five baseline gains on this scale",5*B*end)
    assert 155*(3819*2000-1074**2)>50*20*10**6
    assert 381*(594*step-up(28*step*S,edge.f(200*step))) >= 200*S
    assert 9*(200-133)>=600
    assert 2*933**10<1000**10
    paid,=six.edges.table(box,arr,terms,N,f,pad,c2,[(133,(0,200),1)],5)
    print("Edge gain scaled by 1e16",paid[0])
    extra=mixed.check()
    assert ((need-5*B)*end-paid[0])*mixed.S <= extra*S
    return 43

box,node=json.loads((here.parent/"empty-input"/"cell.json").read_text())
assert node[0]==90 and 88 in tables.used()
check.suffix=low_case
assert check.cell(box,node,[(15,579,599)],meshes=(4000,))==43
print("Passed the stated one-low-bit branch only")
