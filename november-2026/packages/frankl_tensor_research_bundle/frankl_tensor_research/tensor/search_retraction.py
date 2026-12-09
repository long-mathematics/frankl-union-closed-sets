#!/usr/bin/env python3
"""Deterministic exploratory counterexample search; not a finite exclusion."""
import json
from pathlib import Path
import random
import time

R=random.Random(20261125)
deadline=time.monotonic()+60
checked=0
families=0
found=None
while time.monotonic()<deadline and found is None:
    n=R.randrange(5,11)
    F={0}
    for _ in range(R.randrange(3,20)):
        p=R.choice([.15,.25,.35,.5,.65,.8])
        A=sum(1<<i for i in range(n) if R.random()<p)
        F |= {B|A for B in F}
    F=sorted(F)
    families+=1
    M=len(F)
    for x in range(n):
        d=sum(A>>x&1 for A in F)
        if not 0<2*d<M:
            continue
        G=[A for A in F if not A>>x&1]
        pi=[]
        for B in F:
            C=0
            for A in G:
                if A&B==A:
                    C|=A
            pi.append(C)
        checked+=1
        support=0
        for A in G:
            support|=A
        degrees=[sum(C>>j&1 for C in pi) for j in range(n)]
        if support and 2*max(degrees)<M:
            assert all(A|B in F for A in F for B in F)
            found={'n':n,'F':F,'x':x,'M':M,'d':d,'G':G,
                   'multiplicities':[pi.count(C) for C in G],
                   'retracted_degrees':degrees,
                   'original_degrees':[sum(A>>j&1 for A in F) for j in range(n)]}
report={'seed':20261125,'families_checked':families,'rare_retractions_checked':checked,
        'counterexample_to_rare_retraction_abundance':found,
        'scope':'exploratory generated families only; no exclusion or general theorem'}
Path(__file__).with_name('retraction_search.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
