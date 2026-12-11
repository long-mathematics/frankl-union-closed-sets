"""Direct integer check of the reflection identity, with no Fourier transform."""
from random import Random


def shifts(mask, n):
    v = [0]*n
    anti = 0
    for x in range(1<<n):
        if mask & (1<<x):
            anti |= 1 << (((1<<n)-1)^x)
            for j in range(n):
                v[j] |= 1 << (x^(1<<j))
    return anti,v


def verify(n, masks):
    N = 1<<n
    all_rows = (1<<N)-1
    positive = [sum(1<<x for x in range(N) if x & (1<<j)) for j in range(n)]
    count = 0
    for A in masks:
        anti, moved = shifts(A,n)
        # Complementing every axis commutes with each single-axis flip.
        antipodal_moves = shifts(anti,n)[1]
        edges = sum((A&t).bit_count() for t in moved)//2
        for j,half in enumerate(positive):
            reflected = (A & half) | (anti & (all_rows^half))
            other = (anti & half) | (A & (all_rows^half))
            twice_reflected_edges = 0
            for i in range(n):
                flipped_half = (all_rows ^ half) if i==j else half
                a,b=moved[i],antipodal_moves[i]
                twice_reflected_edges += (reflected & ((a&flipped_half)|(b&(all_rows^flipped_half)))).bit_count()
                twice_reflected_edges += (other & ((b&flipped_half)|(a&(all_rows^flipped_half)))).bit_count()
            a,b=moved[j],antipodal_moves[j]
            dot=(A&a).bit_count()+(anti&b).bit_count()-(A&b).bit_count()-(anti&a).bit_count()
            assert 4*edges-twice_reflected_edges==dot
        count+=1
    print(f"n={n}, directly checked {count} sets in every direction")


if __name__=="__main__":
    for n in (3,4):
        verify(n,range(1<<(1<<n)))
    rng=Random(76391)
    for n in (6,7,8):
        verify(n,(rng.getrandbits(1<<n) for _ in range(256)))
    E=[0]
    for k in range(64):
        E.append(E[-1]+k.bit_count())
    checks=0
    for k in range(33):
        for d in range(k%2,k+1,2):
            W=E[k+d]+E[k-d]-2*E[k]+max(0,k+d-32)
            assert W<=2*d and (k+d>32 or W<=d)
            checks+=1
    print(f"Verified reflected-profile bound on all {checks} admissible size/imbalance pairs in dimension six.")
