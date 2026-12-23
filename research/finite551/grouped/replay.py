"""Verify the four-high-bit part of one box for 579 to 599, inclusive."""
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
    B=improved(q,k,18)
    print("Required after empty credit, scaled by 599 and 1e16",need*end)
    print("Four baseline gains on this scale",4*B*end)
    assert 155*(3819*2000-1074**2)>50*20*10**6
    # Bound L(s,j)+.078/F(s) on every thousandth.
    peak=0
    for i in range(1000):
        a=i*step
        b=a+step
        v=15570*step+up(462*b,10)-61*a*a//S
        v+=roof(78*step,eu(up(178*b,100)+up(327*b*b,100*S)))
        peak=max(peak,v)
    print("Peak allowance on scale 1e16",peak)
    assert 722*(peak+50*step)<=1000*579*31*step
    assert 9*1000<=50*2*90
    extra=transfer.check()
    # Closed intervals of width .0001 cover the low conditional entropy.
    def test(t,price,reserve):
        F=edge.f(t*step)
        for i in range(1,181):
            x=i*step//10
            loss=up(722*18*step,1000)+up(x*S,F)
            val=max((381*594*step-(381-c)*loss-l*x)//1000
                    for c,l in [(0,0)]+six.strong.lines)
            if val>=price*step:continue
            assert (val-reserve*step)*(i-1)*step*end>=10*S*1050*step, (t,i,val)
    test(667,188,31)
    assert 9*(188-153)>=310
    assert N%200==0
    # For the heavy pair, use the full baseline as the direct target.
    assert six.slope(406,18,1000,1,B)>=158
    tests=[(d,(0,1000),2) for d in (153,158)]
    fees,by_bin=six.edges.table(box,arr,terms,N,f,pad,c2,tests,5,True)
    assert fees[0][0]>=1050*step and B*end>=1050*step
    print("Light pair edge minimum",fees[0][0])
    assert ((need-4*B)*end-2*1050*step)*transfer.S<=extra*S
    # Heavy pair. Bound each other mark by a line in its weight.
    r=arr[7]
    direct=[c2-pad-f[j]+r*(N-j)//N for j in range(N+1)]
    def affine(slope):
        return min(direct[j]+slope*(N-j)//N for j in range(N+1))
    intercept=affine(1700*step)
    assert intercept>0
    assert 667**2*405>179*10**6
    den=N//200
    pay=[min(z,B*end+min(direct[N-(i+1)*den:N-i*den+1])) for i,z in enumerate(by_bin[1])]
    margin=min(pay[i]+pay[j]+13*intercept-1700*step*(200-i-j)//200+(4*B-need)*end
               for i in range(200) for j in range(200-i+1) if j<200 and (i+j+2)*5>=667)
    print("Heavy pair margin",margin)
    assert margin>=0
    return 44

box,node=json.loads((extra/"cell.json").read_text())
assert node[0]==90 and 88 in tables.used()
check.suffix=high_case
assert check.cell(box,node,[(15,579,599)],meshes=(4000,))==44
print("Passed the four-high-bit branch on the stated box")
