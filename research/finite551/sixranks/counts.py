"""Count each coefficient by taking the anchor first."""
from collections import Counter
from itertools import combinations
from functools import cache
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from replay import folder, additional, hulls, json
rays=json.loads((folder/"facet6.json").read_text())

@cache
def count(n,k):
    return sum(1 for _ in combinations(range(n),k))

def direct(tag):
    family,a,*tail=tag
    f,b,dx,dy,c=tail[-5:]
    n=a-f
    out=Counter()
    for h in range(f+1,a+1):
        if n==6 and b==6:
            coef=rays[dx][h-f-1]
        elif b==0:
            coef=hulls()[n][dx][h-f-1]
        else:
            coef=dx*int(h<=f+b)-dy-c*int(h==a)
        coef*=count(a,f)*count(n,h-f)
        if family==321:
            j,t=tail[:2]
            if h+j<3:continue
            if h==a and j in (0,15-a):
                for d in range(16-a):
                    out[310,a,d,t]+=coef
            else:
                out[321,a,h+j,h,t]+=coef
        else:
            assert family==320
            d,i,t=tail[:3]
            r=15-a
            if h+i+t<3:continue
            if h<a:
                out[320,a,d,i,t,h]+=coef*count(d,t)*count(r-d,i)
            elif not i:
                out[301,(15,),a,1,d]+=coef*count(d,t)
            elif i==2 and not t:
                out[306,(15,),a,d]+=coef*count(r,2)
            else:
                out[308,(15,),a,i,t,d]+=coef*count(r,i+t)
    return tuple(sorted((k,v)for k,v in out.items() if v))

tags=json.loads((folder/"extra.json").read_text())
expected=Counter(map(direct,tags))
actual=Counter(tuple(sorted((k,v) for k,v in row.items() if v)) for row in additional(tags))
assert actual==expected
print("Matched",sum(actual.values()),"coefficient rows")
