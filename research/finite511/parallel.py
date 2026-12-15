"""Partition the parameter tree and recheck every terminal box."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import cell,edge,json,HERE
from regions import regions
from itertools import product
from concurrent.futures import ProcessPoolExecutor
def walk(box,node,scale=1):
    if node=='skip':
        p,q,h,k,w,y=box
        assert w>q or y*1000<p*p
        yield None
    elif node[0]=='fine':
        assert scale in (1,2)
        for bits,item in zip(product([0,1],repeat=3),node[1:],strict=True):
            sub=[x for (a,b),bit in zip(zip(box[::2],box[1::2]),bits) for x in ((a+b,2*b)if bit else (2*a,a+b))]
            yield from walk(sub,item,scale*2)
    elif len(node)==3:
        assert scale==1
        i,hi,lo=node
        assert i in (0,1,2)
        a,b=box.copy(),box.copy()
        a[2*i+1]=b[2*i]=(box[2*i]+box[2*i+1])//2
        yield from walk(a,lo)
        yield from walk(b,hi)
    else:yield box,node,scale
def test(data):
    box,node,scale,regs=data
    k=cell(box,node,regs,scale=scale)
    if k<0:print('failed',box,scale,flush=True)
    return k
def run(n):
    runone(n,'sizes.json',regions)
def runone(n,file,regs):
    edge.test()
    leaves=list(walk([0,500,70,1000,0,500],json.loads((HERE/file).read_text())))
    todo=[(*e,regs) for e in leaves if e]
    with ProcessPoolExecutor(n)as pool:ans=list(pool.map(test,todo,chunksize=1))
    print('Power prices',sum(any(node[1][27:]) for box,node,scale,r in todo))
    print('Half-grid boxes',sum(scale==2 for box,node,scale,r in todo))
    print('Quarter-grid boxes',sum(scale==4 for box,node,scale,r in todo))
    assert min(ans)>=0
    print('Sizes',regs,'accepted',len(ans),'ordinary, triangle, one last, two last, empty alone, third test, central test, feedback',*(ans.count(i) for i in range(8)),'empty',leaves.count(None),flush=True)
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 1)
