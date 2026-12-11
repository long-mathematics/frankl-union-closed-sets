"""Integer checks for the small-orbit and equal-influence comparisons."""

from fractions import Fraction as F


def check_threshold(beta, n):
    m = 1-2*beta
    diff = 1-3*m*m-F(2,n)
    assert diff > 0 and diff*diff > F(4*(n-2)**2,n*n*(n-1))
    print(f'At beta={beta}, 1-3m^2={1-3*m*m} exceeds H_{n}.')


def direct(n):
    count = 0
    size = 1 << n
    for mask in range(1 << size):
        f = [1 if (mask >> x) & 1 else -1 for x in range(size)]
        for i in range(n):
            pi = F(sum(f[x] != f[x^(1<<i)] for x in range(size)),size)
            def pair(j):
                return F(sum(v*(-1 if ((x>>i)^(x>>j)) & 1 else 1) for x,v in enumerate(f)),size)
            energy = sum(pair(j)**2 for j in range(n) if i != j)
            diff = energy - pi*pi
            if diff > 0:
                assert diff*diff <= F(2*(n-2),n-1)*pi**3*(1-pi)
            count += 1
    return count


if __name__ == '__main__':
    # p+sqrt(2p(1-p)) remains below 2/3 at p=2/13.
    p = F(2,13)
    assert (F(2,3)-p)**2 > 2*p*(1-p)
    print('The influential coordinate has orbit size at most 12.')
    check_threshold(F(21,64),13)
    check_threshold(F(19,60),15)
    print(f'Checked (2) in {direct(2)+direct(3)} labelled coordinate-function pairs.')
