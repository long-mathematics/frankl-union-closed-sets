"""Verify the fifteen-column continuation. Run the earlier two verifiers first."""
import sys
import json
import gzip
from pathlib import Path
if not __debug__:
    raise RuntimeError("Assertions required")
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE),str(HERE.parent/'finite159'),str(HERE.parent/'finite161')]
from exact import DEN,replay
from model import problem
from cap import cap_model
from seven import seven,frontier
from eight import enhanced
from bundle import boost,SHAPES
from exp import general_correction,S,k as kvar
from two import prefix
from fibres import fibres

def cases():
    for m in range(161,198,2):
        yield m,-1,'big',30
        if m<=173:
            yield m,-1,'all',30
        elif m<=177:
            for branch in ('cmp','anti'):
                yield m,-1,branch,30
        else:
            for T in range(6):
                for branch in ('cmp','anti'):
                    if T==5 and branch=='cmp':
                        continue
                    if (m,T)==(197,1):
                        if branch=='cmp':
                            yield m,T,'many',46
                            yield m,T,'one-low',46
                            yield m,T,'one-high',46
                        else:
                            yield m,T,'anti-low',30
                            yield m,T,'anti-high',30
                        continue
                    if (m,T,branch)==(195,1,'cmp'):
                        yield m,T,'one',46
                        yield m,T,'many',46
                        continue
                    price=46 if (m,T,branch)==(193,1,'cmp') else 30
                    yield m,T,branch,price

def parameters(m,T,branch,price):
    branch=branch.split('-')[0]
    if branch in ('one','many'):
        branch='cmp'
    return (15,m,T,'all' if branch=='big' else branch,1,price,390)

def output(m,T,branch,price):
    return HERE/'certs'/f'{m}-{branch}-{T if T>=0 else "any"}.gz'

def build(m,T,branch,price):
    n=15
    D=m//2
    L=m-n-2
    k=D-n
    if branch=='big':
        r,A,g,l,rhs=cap_model(n,m,2,'cap',1,price,D,max_star=5)
        big=[(S(11),-1)]
        if D>=86:
            big.insert(0,(S(10),-1))
        r.add(big,'large',bb=-1)
        gain=min(prefix(n,m,1,a,b,a) for b in range(21,k+1) for a in range(2,b-19+1))
        rhs-=100*(gain+general_correction(n,L,k,2,2,price,bonus=1,distance=3,carry=True)
                  -general_correction(n,L,k,2,0,price))
        depth=10
    else:
        r,A,g,l,rhs=problem(*parameters(m,T,branch,price))
        depth=12
    enhanced(r)
    seven(r,5 if T<0 else T)
    shapes=[z for z in SHAPES if z[0]<=depth]
    assert len(shapes)<=20
    boost(r,n,L,shapes)
    if 1<=T<=5:
        fibres(r,n,T,A)
    branch,_,kind=branch.partition('-')
    if branch in ('one','many'):
        # A compressed shape with i two-point and j three-point stars
        # has i+2j leaves. Comparable shapes have at least one.
        row=[(v,-1) for v,_ in r.masks if (v[1]+2*v[2]==1)==(branch=='one')]
        r.add(row,'shape',bb=-1)
        if branch=='many':
            old=min(prefix(n,m,1,a,b,a) for a in range(2,k-3) for b in range(a+4,k+1))
            def leaf_pair(upper,d):
                return min(prefix(n,m,1,a,b,i) for b in range(2,upper+1)
                           for a in range(2,b+1) for i in range(a+1) if a+b-2*i>=d)
            if m==195:
                gain=leaf_pair(k-4,2)
                assert (old,gain)==(929,1180)
            else:
                gain=min(leaf_pair(k-9,2),leaf_pair(k-4,3))
                assert (old,gain)==(941,1442)
            rhs-=100*(gain-old)
    if kind:
        from trien import possible
        assert (m,T)==(197,1) and branch in ('one','anti')
        def corr(p):
            return general_correction(n,L,k,2,p,price,bonus=1)
        P=1130 if branch=='one' else 680
        H=P+corr(2)-corr(3)
        if kind=='high':
            if branch=='one':
                old=min(prefix(n,m,1,a,b,a) for a in range(2,k-3) for b in range(a+4,k+1))
                rhs-=100*(P-old)
            else:
                rhs-=100*(P+corr(2)-corr(0))
        else:
            assert kind=='low'
            pp=possible(n,P,H,m=m,c=1,dmin=32)
            for a in range(-8,9):
                for b in range(1,7):
                    bound=max(a*x+b*y for x,y,z in pp)
                    r.add([(kvar(3,j,j+3),a) for j in range(3,13)]+
                          [(kvar(3,j,j),b) for j in A],'triex',a,b,bb=bound)
    return r,A,g,l,rhs

def main():
    assert len(frontier())==1522
    results=[]
    for job in cases():
        f=output(*job)
        with gzip.open(f,'rt') as src:
            saved,data=json.load(src)
        case=parameters(*job)
        assert saved==list(case)
        gap=replay(case,data,build(*job))
        assert gap>0,(f.name,gap)
        print('PASS',f.name,gap,flush=True)
        results.append((gap,f.name))
    assert {output(*job) for job in cases()}==set((HERE/'certs').glob('*.gz'))
    print('Least numerator and file',*min(results))
    print(len(results),'certificates passed. Common denominator',DEN)
    print('PASS. Through 198 members on at most 15 columns under the stated inputs.')

if __name__=='__main__':
    main()
