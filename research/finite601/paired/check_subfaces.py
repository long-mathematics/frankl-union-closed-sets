"""All rank cuts on trace faces of sizes three, four and five."""
import json
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")
base=Path(__file__).resolve().parents[2]/"finite551"
sys.path.insert(0,str(base/"predecessors"))
from traces import vectors

def check():
    cuts=json.loads((base/"middle/facets.json").read_text())
    assert set(cuts)=={"3","4","5"}
    by_support={d:[v+(1,) for v in vectors(d)]for d in range(1,6)}
    by_support[0]=[()]
    for k in (3,4,5):
        profiles={v+(0,)*(k-d) for d in range(k+1) for v in by_support[d]}
        for row in cuts[str(k)]:
            assert len(row)==k+2 and all(type(z)==int for z in row)
            assert row[0]==0 and row[-1]<=0
            for v in profiles:
                assert row[-1]+sum(x*y for x,y in zip(v,row[1:-1],strict=True))<=0,(k,row,v)
        print("Face size",k,"profiles",len(profiles),"cuts",len(cuts[str(k)]))

if __name__=="__main__":check()
