from fractions import Fraction as Q

def raw(n):
    N=1<<n
    E=0
    profile=[]
    for k in range(N+1):
        profile.append(2*(n*k-2*E))
        E+=k.bit_count()
    return profile

def run(n):
    N=1<<n
    profile=raw(n)
    triangle_count=region_count=0
    lowest=10*N
    for i in range((N+2)//3, 2*N//3+1):
        for j in range(N-i+1):
            assert 3*(profile[i]+profile[j]-4*i)+8*max(0,3*i-N-3*j)>=0
            triangle_count+=1
    for i in range((2*N+2)//3,N+1):
        for j in range(i//2+1):
            for l in range(max(j,(4*N+2)//3-i-j),i-j+1):
                excess=8*i-4*j+profile[i]+profile[j]+profile[l]-8*N
                assert excess>=0
                lowest=min(lowest,excess)
                region_count+=1
    print(n,triangle_count,region_count,Q(lowest,N))

def quantitative(n):
    N=1<<n
    profile=raw(n)
    candidates=0
    minimum=None
    for alpha in range(N+1):
        for rho in range(N//6+1):
            for gamma in range(alpha):
                for beta in range(max(0,gamma+rho-alpha+1,(4*N+2)//3-alpha-rho-gamma),
                                  min(N,alpha+rho-gamma-1,2*N-alpha-rho-gamma-1)+1):
                    total=alpha+beta+rho+gamma
                    if 2*(alpha-gamma+2*rho)>2*N-total:
                        continue
                    # B_tail >= 2 rho and B <= t, both after dividing by N.
                    # This lower bound for 4N(I+B-2) must be strictly positive.
                    margin=(8*alpha-4*min(beta,gamma)+4*rho+
                            sum(profile[v] for v in (alpha,beta,rho,gamma))-8*N)
                    assert margin>0
                    minimum=margin if minimum is None else min(minimum,margin)
                    candidates+=1
    print(f"four-section test n={n}: {candidates} candidates, min 4N(I+B-2) >= {minimum}")

if __name__=='__main__':
    for n in range(2,9):
        run(n)
    for n in range(3,7):
        quantitative(n)
