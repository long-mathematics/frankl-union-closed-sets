from shifted import sections,generate
from limits import comb,plus
from pathlib import Path
import json
def fresh():
    rays=json.loads(Path(__file__).with_name("facet6.json").read_text())
    for tag,C in sections():
        f=tag[1]-6
        if f<0:continue
        for idx,line in enumerate(rays):
            if max(line)>0:
                yield (*tag,f,6,idx,0,0),[w*comb(h+f,f) for h,w in enumerate(line,1)],C[f+1:]
def additional(tags):
    from itertools import chain
    tags=set(map(tuple,tags))
    for tag,vals,C in chain(generate(),fresh()):
        if tag in tags:yield plus(*zip(vals,C,strict=True))
