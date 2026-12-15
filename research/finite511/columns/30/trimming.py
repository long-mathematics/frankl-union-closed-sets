"""Exhaust the choices in the maximum-degree deletion lemma on four points."""
def closed(f):
    return all(a|b in f for a in f for b in f)

def columns(f):
    return [frozenset(a for a in f if a&i) for i in (1,2,4,8)]

def test():
    count=cases=0
    for m in range(1,1<<16):
        f={i for i in range(16) if m>>i&1}
        if not closed(f):
            continue
        count+=1
        c=columns(f)
        if not all(c) or len(set(c))!=4:
            continue
        for Z in c:
            if len(Z)<max(map(len,c)):
                continue
            for B in f-Z-{0}:
                for x in (1,2,4,8):
                    if not B&x:
                        continue
                    candidates=[a for a in Z if not a&x]
                    assert candidates
                    for A in candidates:
                        if any(d!=A and d&A==d for d in Z):
                            continue
                        g=f-{A}
                        assert closed(g) and all(columns(g)) and len(set(columns(g)))==4
                        cases+=1
    assert count==4959 and cases>0
    print('Union-closed families',count,'maximum-degree deletion choices',cases)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    test()
