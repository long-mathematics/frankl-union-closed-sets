"""Partition the parameter tree and recheck every terminal box."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import cell,edge,json,HERE
from regions import regions,ladder,columns
from concurrent.futures import ProcessPoolExecutor
def walk(box,node):
    if node=='skip':
        p,q,h,k,w,y=box
        assert w>q or y*1000<p*p
        yield None
    elif len(node)==3:
        i,hi,lo=node
        assert i in (0,1,2)
        a,b=box.copy(),box.copy()
        a[2*i+1]=b[2*i]=(box[2*i]+box[2*i+1])//2
        yield from walk(a,lo)
        yield from walk(b,hi)
    else:yield box,node
def test(data):
    box,node,regs=data
    k=cell(box,node,regs)
    assert k>=0,box
    return k
def run(n):
    edge.test()
    for file,regs in [("sizes.json",regions),("ladder.json",ladder),("columns.json",columns)]:runone(n,file,regs)
def runone(n,file,regs):
    leaves=list(walk([0,500,70,1000,0,500],json.loads((HERE/file).read_text())))
    todo=[(*e,regs) for e in leaves if e]
    with ProcessPoolExecutor(n)as pool:ans=list(pool.map(test,todo))
    if file=="columns.json":assert max(ans)<=1
    print('Sizes',regs,'accepted',len(ans),'ordinary, triangle, one last, two last',*(ans.count(i) for i in range(4)),'empty',leaves.count(None),flush=True)
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 1)
