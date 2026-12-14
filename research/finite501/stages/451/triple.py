"""Verify the local obstruction to three triples with a common pair."""
def scan():
    rows=[31]
    count=0
    best=set()
    def dfs(i,x,y):
        nonlocal count
        if i<0:
            count+=1;best.add(3*x+2*y)
            return
        dfs(i-1,x,y)
        if all(i|s==i or i|s in rows for s in (7,11,19,*rows)):
            rows.append(i)
            dfs(i-1,x+2*(i&3).bit_count()-2,y+2*(i>>2).bit_count()-3)
            rows.pop()
    dfs(30,2,3)
    assert count==530822 and min(best)==0
    print("Shared pair obstruction, stable nonempty trace families",count)
if __name__=='__main__':scan()
