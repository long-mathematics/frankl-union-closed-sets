"""Fill exactly the gaps at 159 members in the earlier finite proof."""
import sys
import gzip
import json
from pathlib import Path
if not __debug__:
    raise RuntimeError('Keep assertions enabled')
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'finite159')]
from exact import DEN, replay
from model import problem
from two import prefix
from exp import k, general_correction
from trien import possible
from seven import seven, frontier

def cases():
    for n,last in [(18,3),(19,2),(20,1)]:
        for T in range(last+1):
            for branch in ('cmp','strong','weak'):
                if T==3 and branch!='cmp':
                    continue  # Antichain already covered in finite159
                c,price,cut = 3,32,{18:410,19:405,20:399}[n]
                if (n,T)==(19,0) and branch!='cmp':
                    c,price,cut = 2,31,410
                case=(n,159,T,branch,c,price,cut)
                if T and branch!='weak':
                    yield case,'high'
                    yield case,'low'
                else:
                    yield case,'base'

def path(case,kind):
    return HERE/'certs'/('-'.join(map(str,case))+'-'+kind+'.gz')

def build(case,kind):
    n,m,T,branch,c,price,cut=case
    r,A,groups,lin,rhs=problem(*case)
    seven(r,T)
    L=m-n-2
    t=m//2-n
    def corr(p,carry=False):
        return general_correction(n,L,t,2,p,price,bonus=c,distance=3 if T else 4,carry=carry)
    if (n,T,branch)==(19,0,'strong'):
        assert (corr(2),corr(2,True))==(1459,1474)
        rhs-=100*(corr(2,True)-corr(2))
    if kind!='base':
        assert T and c==3 and branch in ('strong','cmp')
        P={18:845,19:810,20:775}[n] if branch=='cmp' else 520
        H=P+corr(2)-corr(3)
        if kind=='high':
            old=cut if branch=='strong' else min(prefix(n,m,c,a,b,a)
                for a in range(2,t-3) for b in range(a+4,t+1))
            rhs-=100*(P-old)
        else:
            assert kind=='low'
            pp=possible(n,P,H)
            for a in range(-5,3):
                for b in range(1,6):
                    bound=max(a*x+b*y for x,y,z in pp)
                    r.add([(k(3,j,j+3),a) for j in range(3,n-2)]+
                          [(k(3,j,j),b) for j in A],'triex',a,b,bb=bound*T)
    return r,A,groups,lin,rhs

def main():
    assert len(frontier())==1522
    print('Seven-point profiles',len(frontier()),flush=True)
    margins=[]
    for case,kind in cases():
        filename=path(case,kind)
        with gzip.open(filename,'rt') as stream:
            saved,data=json.load(stream)
        assert saved==list(case)
        gap=replay(case,data,build(case,kind))
        assert type(gap)==int and gap>0,(filename,gap)
        print('PASS',filename.name,gap,flush=True)
        margins.append((gap,filename.name))
    assert set((HERE/'certs').glob('*.gz'))=={path(*job) for job in cases()}
    print('Least numerator and file',*min(margins))
    print(len(margins),'certificates passed. Common denominator',DEN)
    print('PASS. Together with finite159, all sizes through 160 under the stated inputs.')

if __name__=='__main__':
    main()
