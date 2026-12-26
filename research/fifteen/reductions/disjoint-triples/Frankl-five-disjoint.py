"""Integer certificate for a partition of fifteen points into five triple members."""
from math import comb
from collections import Counter
from itertools import permutations, combinations_with_replacement as multisets

if not __debug__:raise RuntimeError('Enable assertions')
scale=1000000000
W={
    'degree': 27687969925,
    '0111': [-1609342105263, 1609342105263, -1609342105263, -1609342105263],
    '0013': [494436090226, 359199248120, -359199248120, -853635338346],
    '0022': [796090398808, 182083711583, -182083711583, -978174110391],
    '1111': [0, 666575187970, -666575187970, -666575187970],
    '1112': [15074764599589, 2504300751880, -2504300751880, -17579065351468],
    '0112': [6914038875491, 0, 0, -6914038875491],
    '0023': [256127819549, 0, 0, -256127819549],
    '1113': [1428766917293, 336383458647, -336383458647, -1765150375940],
    '0113': [705840225564, 0, 0, -705840225564],
    '0222': [0, 95483229964, -95483229964, -95483229964],
    '1122': [6831068093695, 273026776619, -273026776619, -7104094870314],
    '0122': [4370096080413, 0, 0, -4370096080413],
    '0223': [1597819479575, 1781317422300, -1781317422300, -3379136901875],
    '1123': [7384094718321, 4201567104023, -4201567104023, -11585661822344],
    '0123': [4441903081603, 0, 0, -4441903081603],
    '022': [276804338034, 195630955268, 407224974880, 255067565226, -240123436471, -117401337445, -195630955268, -155214216417, -418093361283, -418093361283],
    '0133': [794027255639, 0, 0, -794027255639],
    '1223': [0, 3477100130970, -3477100130970, -3477100130970],
    '1222': [86419744262, 0, 0, -86419744262],
    '122': [918370652438, 945256051419, 972141450400, -26885398981, -459185326219, -819079674994, -432299927237, -512956124181, -918370652438, -1890512102838],
    '222': [240996119331, 570742541838, 240996119331, 31747756488, -31747756488, -276191729323, -196620967742, -450244482173, -691240601504, -329746422508],
    '0333': [105334586466, 105334586466, -105334586466, 105334586466],
    '1233': [1917751475058, 0, 0, -1917751475058],
    '023': [348045112782, 0, 0, 0, 0, 0, 0, 0, 0, -348045112782],
    '223': [0, 0, 0, 801822808028, 0, 0, 400911404014, 0, -801822808028, -801822808028],
    '012': [-457002292681, 457002292681, 342751719511, -57125286585, -285626432926, 228501146341, -457002292681, 0, -457002292681, -342751719511],
    '113': [438479323308, 438479323308, 0, -438479323308, 0, 0, -438479323308, 0, 0, -438479323308],
    '123': [0, 588520141483, 152579295940, -174376338217, -196173380494, 239767465049, -588520141483, 217970422772, -588520141483, -588520141483],
    '133': [135735902256, 135735902256, 0, 0, 67867951128, -135735902256, -67867951128, -135735902256, -67867951128, 135735902256],
    'extensions': [18402255639, 18402255639, -9201127820, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -18402255639, 0, -9201127820, 0, 0],
    '2233': [105079447611, 0, 0, -105079447611],
    '233': [0, 85607142857, 85607142857, 21401785714, -64205357143, 42803571429, -85607142857, -42803571429, -85607142857, 85607142857],
}
keys=list(multisets(range(4),5))

def fixed(k):return (1 not in k and 2 not in k) or k.count(3)==4

def forbidden(k):return not fixed(k) and sum(k)<4

def shape(i,t):return tuple(sorted(((i>>j)&7).bit_count() for j in range(0,3*t,3)))

def coeff(v,w):
    if len(v)==1:return w[v[0]]
    a,b=v
    return w[b*(b+1)//2+a]

def test(tag,w):
    # Only undecided positive-price traces need to be selected. Close after each inclusion.
    e=tuple(map(int,tag))
    assert all(0<=v<=3 for v in e)
    t=5-len(e)
    assert t in [1,2] and len(w)==(4 if t==1 else 10)
    N=1<<(3*t)
    G=(0,7) if t==1 else (0,7,56,63)
    h=[shape(i,t) for i in range(N)]
    price=[coeff(v,w) for v in h]
    forced={i for i in range(N) if fixed(e+h[i])}
    bad={i for i in range(N) if forbidden(e+h[i])}
    targets=[x for x in range(N)if price[x]>0 and x not in bad|forced]
    # Canonicalize just the first orbit of positive masks. An arbitrary
    # relabeling of the t triples preserves all costs and membership rules.
    counts=Counter(h[x] for x in targets)
    targets.sort(key=lambda x:(abs(counts[h[x]]-9),h[x],-x))
    first=counts[h[targets[0]]] if targets else 0
    maps=[]
    if first:
        for p in permutations(range(3*t)):
            if t==2 and len({p[j]//3 for j in range(3)})!=1:continue
            def image(x):return sum(1<<p[j] for j in range(3*t) if x>>j&1)
            maps.append(tuple(targets.index(image(x)) for x in targets[:first]))
        assert all(sorted(p)==list(range(first)) for p in maps)
    def canonical(A):
        hits=[j for j in range(first) if targets[j] in A]
        mask=sum(1<<j for j in hits)
        return all(mask>=sum(1<<p[j] for j in hits)for p in maps)
    flags=[{x|g for g in G}for x in range(N)]
    top=sum(price[i]for i in forced)
    best=top
    calls=0
    assert not bad&forced
    assert all(x|y in forced for x in forced for y in forced|set(G))
    def rec(j,A,B,score):
        nonlocal best,calls
        calls+=1
        best=max(best,score)
        if j==len(targets):return
        if score+sum(price[x] for x in targets[j:] if x not in A)<=best:return
        if j==first and not canonical(A):return
        x=targets[j]
        if x not in A:
            more=(flags[x]|{x|i for i in A})-A
            if not more&B:rec(j+1,A|more,B,score+sum(price[i]for i in more))
            rec(j+1,A,B|{x},score)
        else:rec(j+1,A,B,score)
    rec(0,forced,bad,top)
    print(tag,len(targets),best,calls,flush=True)
    return best,Counter({k:sum(price[i]for i in range(N) if tuple(sorted(e+h[i]))==k)for k in keys})

def ext(w):
    # For one fixed full triple, union all observed extensions on each of the other four.
    assert len(w)==35
    support=[k for k in keys if 3 in k]
    assert all(v<=0 or k.count(3)==1 and k.count(0)>=3 for k,v in zip(support,w))
    V=dict(zip(support,w))
    best=None
    possible=[(i,j)for i in range(4)for j in range(comb(i,2),4)]
    for pat in multisets(possible,4):
        z=Counter({(3,):1})
        for i,j in pat:
            y=Counter()
            for a,t in z.items():
                for x,c in enumerate((1,i,j,1)):
                    y[tuple(sorted(a+(x,)))]+=t*c
            z=y
        score=sum(V[k]*c for k,c in z.items())
        if best is None or best<score:best=score
    print('Extension maximum',best)
    return best,V

def prove():
    assert scale>0 and type(scale)==int
    assert W['degree']>=0 and type(W['degree'])==int
    M=Counter(shape(i,5)for i in range(1<<15))
    # Multiply through by 15
    z={k:M[k]*(15*scale+(2*sum(k)-15)*W['degree']) for k in keys}
    lower=15*W['degree']
    for tag,w in W.items():
        if tag=='degree':continue
        assert all(type(x)==int for x in w)
        if tag=='extensions':
            best,V=ext(w)
            lower-=15*best
            for k,v in V.items():z[k]+=3*M[k]*k.count(3)*v
        else:
            best,V=test(tag,w)
            lower-=15*best
            for k,v in V.items():z[k]+=15*v
    lower+=sum(v if fixed(k) else 0 if forbidden(k) else min(0,v)for k,v in z.items())
    print('size times',15*scale,'is at least',lower)
    assert lower>566*15*scale
if __name__=='__main__':prove()
