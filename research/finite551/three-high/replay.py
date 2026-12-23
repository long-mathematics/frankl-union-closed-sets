"""Verify the three-high-bit part of one box for 579 to 599, inclusive."""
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
import transfer3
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
    B=improved(q,k,18)
    print("Required after empty credit, scaled by 599 and 1e16",need*end)
    print("Three baselines",3*B*end)
    assert 155*(3819*2000-1074**2)>50*20*10**6
    # tests for weights x <= u and three selections in increasing order
    bounds=[(120,170),(160,165),(200,155),(225,148),(250,138),(300,130),(1000,130)]
    limit=800
    prev=0
    tests=[]
    for u,price in bounds:
        F=edge.f(min(3*u,limit)*step)
        for i in range(1,181):
            x=i*step//10
            loss=up(722*36*step,1000)+up(x*S,F)
            val=max((381*594*step-(381-c)*loss-l*x)//1000 for c,l in [(0,0)]+six.strong.lines)
            if 9*val>=(9*price+320)*step:continue
            assert (val-32*step)*(i-1)*step*end>=10*S*1050*step, (u,price,i,val)
        tests.append((price,(prev,u),3))
        prev=u
    assert six.slope(406,18,1000,2,B)>=150
    tests.append((150,(0,1000),3))
    fees,by_bin=six.edges.table(box,arr,terms,N,f,pad,c2,tests,5,True)
    assert N%200==0
    min_edge=min(a for a,b,c in fees[:-1])
    print("Small total weight edge minimum",min_edge)
    assert min_edge>=1050*step and B*end>=1050*step
    extra_gain=transfer3.check()
    margin=(3*B*end+3*1050*step-need*end)*transfer3.S+extra_gain*S
    assert margin>0
    print("Small total weight margin in units of 1e-16",margin//transfer3.S)
    r=arr[7]
    direct=[c2-pad-f[j]+r*(N-j)//N for j in range(N+1)]
    den=N//200
    pay=[min(z,B*end+min(direct[N-(i+1)*den:N-i*den+1]))for i,z in enumerate(by_bin[-1])]
    v=2500*step
    base=min(direct[j]+v*(N-j)//N for j in range(N+1))
    assert base>0
    costs=[pay[i]+v*i//200 for i in range(200)]
    # Minimum over bins at each sum of lower endpoints.
    dp=[0]
    for z in range(1,4):
        dp=[min(dp[j]+costs[a-j]for j in range(max(a-199,0),min(len(dp),a+1)))
            for a in range(min(201,len(dp)+199))]
        margin=min(dp[limit//5-z:])+(15-z)*base-v+((6-z)*B-need)*end
        print("Large total weight margin for",z,"selected bits",margin)
        assert margin>0
    return 45

box,node=json.loads((extra/"cell.json").read_text())
assert node[0]==90 and 88 in tables.used()
check.suffix=high_case
assert check.cell(box,node,[(15,579,599)],meshes=(4000,))==45
