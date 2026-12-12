"""Upper bounds on the total size of canonical omission witnesses."""
from functools import cache

limit = 245
# No restrictions on the number of variables in the upper section.
unrestricted = [0, 0]
for m in range(2,limit+1):
    unrestricted.append(max(unrestricted[m-r]+unrestricted[r]+r
                            for r in range(1,m//2+1)))


@cache
def bound(n, m, d):
    if m > 2**n or m < n+1:
        return None
    if not n:
        return 0
    best = None
    for r in range(max(1,d),m//2+1):
        lower = bound(n-1, m-r, (r+1)//2)
        if lower is None:
            continue
        rest = lower+unrestricted[r]
        if rest < (n-1)*r:
            continue
        if best is None or best < rest+r:
            best = rest+r
    return best


print("size   arbitrary   all 15   five per point   required wins")
for m in range(203,limit+1,2):
    total = bound(15,m,5)
    print(f"{m:3}    {unrestricted[m]:5}     {bound(15,m,1):5}       "
          f"{total:5}            {15*((m+1)//2)-total:5}")
