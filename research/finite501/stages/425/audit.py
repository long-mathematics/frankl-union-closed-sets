"""Small independent checks. None of these experiments is needed for the proof."""
from decimal import Decimal,localcontext
from itertools import permutations
from edge import SV, S

def audit():
    with localcontext() as c:
        c.prec=70
        for j,v in enumerate(SV):
            t=Decimal(j)/1000
            exact=(1+t-(1+t**Decimal('1.25'))**Decimal('.8'))/2
            assert 0<=exact*S-v<4,(j,v,exact)
    print('Checked 1001 norm prices with decimal arithmetic')
    bits=[1,2,4,8]
    sets=range(16)
    families=pairs=meets=0
    for code in range(1,1<<16):
        rows={x for x in sets if code>>x&1}
        if any((a|b) not in rows for a in rows for b in rows):continue
        families+=1
        D={}
        edges={i:{x for x in rows if x&i==0 and x|i in rows} for i in bits}
        for i,j in permutations(bits,2):
            # Delete j from every row, then identify ambiguous lower endpoints in i.
            projected={x&~j for x in rows}
            lower={x for x in rows if not x&i and (x&~j)|i in projected}
            diagonal={x for x in rows if x&(i|j)==0 and
                      {z for z in rows if z&~(i|j)==x}=={x,x|i|j}}
            assert diagonal<=lower<=diagonal|edges[i]|edges[j]
            D[i,j]=diagonal
            pairs+=1
        for i,k in permutations(bits,2):
            images=[]
            for j in bits:
                if j in (i,k):continue
                for x in D[i,j]&D[i,k]:
                    assert x|i|j in edges[k]
                    images.append(x|i|j)
                    meets+=1
            assert len(images)==len(set(images))
    print('Four-bit audit. Nonempty closed families',families,'ordered pairs',pairs,'forced edges',meets)
if __name__=='__main__':audit()
