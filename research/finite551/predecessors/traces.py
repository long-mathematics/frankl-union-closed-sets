def vectors(n):
 v=(1<<n)-1;lst=[i for i in range(v,0,-1)]
 r=[0]*n
 def rec(i,U):
    if i==len(lst):
        ans.add(tuple(r[1:]))
        return
    a=lst[i]
    rec(i+1,U)
    if all((a|b) in U or (a|b)==a for b in U):
        r[a.bit_count()]+=1
        rec(i+1,U|{a})
        r[a.bit_count()]-=1
 ans=set();rec(1,{v})
 return sorted(ans)

def check_traces(hulls):
    for a in range(3,6):
        V=vectors(a)
        tests=hulls[a]
        for f in tests:
            assert len(f)==a and all(type(c)==int for c in f)
            assert all(sum(x*y for x,y in zip(f,v+(1,),strict=True))<=0 for v in V)
        print('Trace size',a,'profiles',len(V),'tests',len(tests))
