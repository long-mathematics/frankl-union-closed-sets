"""Verify the low and middle entropy part of one box for 579 to 599, inclusive."""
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
extra=here.parent/"empty-input"
pin=(extra/"SHA256SUMS").read_bytes()
assert hashlib.sha256(pin).hexdigest()=="439dd3f6e52ab8251c8e0fd47eb91f850bdee669b3ff9a02f74c4f34056dcebb"
for line in pin.decode().splitlines():
    digest,name=line.split()
    assert hashlib.sha256((extra/name).read_bytes()).hexdigest()==digest
sys.path.insert(0,str(extra))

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
    print("Required gain on scale 1e16",need*end)
    # No empty-history assumption. Each line is concave in b.
    middle=10*S
    for i in range(18,400):
        mid=max(min(x*(c*594*step-l*x)//(1000*S) for x in (i*step,(i+1)*step))
                for c,l in six.strong.lines)
        middle=min(middle,mid*end)
    print("Minimum middle gain",middle)
    assert 8*middle>=need*end

    # Only the asserted upper limit on the number of directions changes.
    src=(prev/'edges.py').read_text()
    assert src.count('1<=ways<=6')==1
    scope=dict(six.edges.__dict__)
    exec(compile(src.replace('1<=ways<=6','1<=ways<=7'),'seven_edges','exec'),scope)
    lims=list(range(0,302,4))+[350,400,500,1000]
    # Use the loss and discount for each possible maximum number of charges.
    for r in (3,7):
        tests=[(d,(0,1000),r) for d in range(108,225,2)]
        _,parts=scope["table"](box,arr,terms,N,f,pad,c2,tests,2,True)
        dp=[0]*(len(lims)-1)
        for i in range(r):
            pay=[]
            for l,u in zip(lims,lims[1:]):
                def passed(target):
                    d=six.slope(q,18,min((i+1)*u,1000),i,up(target*step,end))
                    if d<108:return False
                    idx=min(len(tests)-1,(d-108)//2)
                    assert tests[idx][0]<=d
                    return min(parts[idx][l//2:u//2])>=target*step
                lo=0
                hi=1600
                while lo<hi:
                    target=(lo+hi+1)//2
                    if passed(target):lo=target
                    else:hi=target-1
                assert lo>0 and passed(lo)
                pay.append(lo*step)
            dp=[min(dp[:j+1])+v for j,v in enumerate(pay)]
            if i>=3 or r==3:
                n=up(max(0,need*end-min(dp)),middle)
                print("Low selections",i+1,"gain",min(dp),"middle bits needed",n)
                assert n<=(7,6,4,3,2,1,0)[i]
    return 46

box,node=json.loads((extra/"cell.json").read_text())
assert node[0]==90 and 88 in tables.used()
check.suffix=low_case
assert check.cell(box,node,[(15,579,599)],meshes=(4000,))==46
