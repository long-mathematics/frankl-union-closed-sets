"""Test the four possible obstructions to an empty five-set inside an absent six-set."""
def scan(gens,weights):
    assert len(weights)==5 and all(0<=w for w in weights)
    assert sum(weights)>0 and all(0<x<32 for x in gens)
    scores=[sum(w if x&(1<<i) else -w for i,w in enumerate(weights)) for x in range(32)]
    rows=[31]
    count=0
    minimum=100000
    def dfs(i,score):
        nonlocal count,minimum
        if i<0:
            count+=1
            minimum=min(minimum,score)
            return
        dfs(i-1,score)
        if all(i|s==i or i|s in rows for s in (*gens,*rows)):
            rows.append(i)
            dfs(i-1,score+scores[i])
            rows.pop()
    dfs(30,scores[31])
    assert count>0 and minimum==0
    print(gens,weights,count,minimum,flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    scan([7,25,30],[4,3,3,3,3])
    scan([7,11,30,29],[2,2,2,2,1])
    scan([7,30,29,27],[2,2,2,1,1])
    scan([30,29,27,23,15],[1,1,1,1,1])
