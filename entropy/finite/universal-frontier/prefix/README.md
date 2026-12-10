# Prefix exclusions at 137 through 149 members

Choose a counterexample with the least possible number of members $m$, then with the fewest distinct nonzero incidence columns $n$. These are necessary conditions on that minimum. Every row of the table covers all dimensions strictly above the listed upper bound. A dimension at or below the bound still requires other arguments. [Normalization and entropy inequalities](../../extended/finite_plus.md) · [Original verifier](../../rank-entropy/large/replay.md)

| Members $m$ | Upper bound on $n$ from the prefix verification | Upper bound on $n$ from scalar entropy alone |
| ---: | ---: | ---: |
| 137 | 18 | 32 |
| 139 | 19 | 32 |
| 141 | 20 | 33 |
| 143 | 20 | 33 |
| 145 | 20 | 33 |
| 147 | 20 | 34 |
| 149 | 21 | 34 |

Write $m=2t+1$. After deleting the union and the largest member avoiding each point, there are $N=m-n-1$ distinct residual members with frequencies at most $k=t-n$. Thus $n>t$ is impossible, and at $n=t$ all residual members would be empty although $N=t>1$. The size-137 replay and the records for the six higher sizes cover the remaining upper intervals without sharding. Each of the five count pairs gives the number of profiles tried and accepted at that depth. The program prints counts only when it reaches a depth-three test. [Size 137](../size137/README.md) · [Six-size replay log](prefix.log)

At $m=149$, the attempt at $n=21$ reached its 65-second limit on one core. The receipt at that size starts at $n=22$. The upper bounds above use completed runs only.

A simpler independent check uses $N\log m\ge\Phi t\log N$, with $\Phi=(1+\sqrt5)/2$. Because $55^2<55\cdot34+34^2$, we have $55/34<\Phi$. Any $n\le t$ with $N^{55t}>m^{34N}$ is therefore impossible. The checker prints the upper bound this weaker test gives at each size using integer powers alone. [Scalar inequality and its derivation](../../rank-entropy/large/replay.md#the-small-sizes)

## Implementation bounds

The patch retains the five prefix tests and changes the parameter and lookup-table limits. With $19\le n\le74$ and odd $137\le m\le149$, $N\le129$ and $q=N-k=t\le74$. Each cell refines one of the first two cells, of sizes $q,k$, so has at most 74 members. Thus input pair products are at most $74^2=5476$ against a table maximum of 14400. A full-family cell contains at most $m=149$ members. Capacities use indices 0 through 149 and the diagonal table covers input sizes 0 through 74. Its minimizer counts are at most $2\cdot74-1=147$, by the odd-bin capacity argument in the original verifier. The prefix zeta transform and its square are bounded by $N^2=16641$, within signed 32-bit range. [Upstream array and arithmetic analysis](../../rank-entropy/large/replay.md#the-finite-verification) · [Patch](prefix149.patch)

The two-bit capacity $L_2\le N\le129$ uses a 150-entry axis. The edge estimate $V(u)\le u\log_2(u)/2$ gives $-129\le C<3N\le387$ for $u\le74$, within the cache offsets $[-256,511]$. The dynamic-program index $j+d\le2q\le148$ fits the 256-entry work array. The largest logarithm argument in the ordinary loss precomputation remains 14401. The diagonal correction in setup uses $2N-1\le257$. The fixed-point dynamic-program product with 381966 now multiplies in signed 128-bit arithmetic before dividing. Its input factor is bounded by $q$ times a sum of at most $2q$ binary entropy units plus one split-class entropy of at most $(q+2)\log2$, all at scale $10^9$. The logarithm series and zero-cell comparison already use signed 128-bit products. At most sixteen parent masks contribute at a split, so the same bound of 136 unordered pair costs with $10^{16}$ sentinels applies to the partial budgets. The high-dimensional slices $23\le n\le74$ at all six new sizes also completed under the undefined-behavior sanitizer.

## Reproduction

Run from this directory with Python 3. A full replay also uses `patch` and a C++17 compiler supporting signed 128-bit integers. Set `CXX` to select a compiler. The checker validates the source hash and contiguous unsharded coverage, and reports the prefix and scalar thresholds. Full replay builds the patched program in a temporary directory and compares the six new sizes byte for byte. The size-137 replay command is in its own directory. [Checker](check.py) · [Size-137 replay](../size137/README.md#prefix-replay)

```sh
python3 check.py
python3 check.py --replay
python3 check.py --replay --sanitize
```
