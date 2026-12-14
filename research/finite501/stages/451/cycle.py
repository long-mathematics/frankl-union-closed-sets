def scan():
    rows=[31]
    best=set()
    count=0
    def dfs(i,x,y):
        nonlocal count
        if i<0:
            count+=1;best.add((x,y));return
        dfs(i-1,x,y)
        if all(i|s==i or i|s in rows for s in (7,13,25,19,*rows)):
            rows.append(i)
            dfs(i-1,x+2*(i&1)-1,y+2*(i>>1).bit_count()-4)
            rows.pop()
    dfs(30,1,4)
    assert count==316452 and min(x+y for x,y in best)>=0
    print("Cycle obstruction, stable nonempty trace families",count)
