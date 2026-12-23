from flagged import hulls
from lowerhull import sharp
from limits import cap,comb,plus
from bands import Yentry

def sections():
    for a in range(5,15):
        r=15-a
        for t in range(cap(a-1,a)+1):
            H=plus(*[(1,{(310,a,d,t):1})for d in range(r+1)])
            for j in range(r+1):
                def trace(h):
                    b=h+j
                    if b<3:return {}
                    if b==15 or a==b==h:return plus((comb(a,h),H))
                    return {(321,a,b,h,t):comb(a,h)}
                yield (321,a,j,t),[trace(h)for h in range(a+1)]
        for d in range(r+1):
            for i in range(r-d+1):
                for t in range(d+1):
                    if i==1 and not t:continue
                    yield (320,a,d,i,t),[Yentry(3,a,d,i,t,h) for h in range(a+1)]

def generate():
    for tag,C in sections():
        a=tag[1]
        for f in range(int(tag[0]==321),a-2):
            n=a-f
            if n<=5:
                for idx,line in enumerate(hulls()[n]):
                    if max(line)>0:
                        yield (*tag,f,0,idx,0,0), [v*comb(f+h,f)for h,v in enumerate(line,1)], C[f+1:]
                continue
            for b in range(1,n-1):
                for dx,dy,c in sharp(n,b):
                    if dy==0 or dy==dx:continue
                    vals=[(dx*(h<=b)-dy)*comb(f+h,f) for h in range(1,n+1)]
                    vals[-1]-=c*comb(a,f)
                    yield (*tag,f,b,dx,dy,c), vals, C[f+1:]

def selected(tags):
    tags={tuple(t) for t in tags}
    for tag,vals,C in generate():
        if tag in tags:yield plus(*zip(vals,C,strict=True))
