# Finite exclusion for nineteen or more columns

Choose a counterexample to Frankl’s conjecture minimizing first the number $m$ of members and then the number $n$ of distinct nonzero columns. If $m\le133$, this minimum must have $n\le18$. The order of minimization matters. In particular the search uses the two residual edges in each direction guaranteed under this hypothesis.

## The small sizes

By minimality $m=2t+1$ is odd, the maximum frequency is $t$, and $t\ge n$. Remove the union and the largest member avoiding each point. The remaining $N=2t-n$ distinct sets have all frequencies at most $t-n$. For $X,Y$ independent and uniform on these remaining sets, the [scalar inequality of Chase and Lovett, Corollary 3.2](https://arxiv.org/abs/2211.11689), applied along the entropy chain rule, gives
```math
\log m\ge H(X\cup Y)\ge\Phi\frac{t}{N}\log N,
 \qquad \Phi=\frac{1+\sqrt5}{2}.
```
The upper bound uses union closure in the original family. For the lower bound, condition the next union bit on both input histories. Its conditional absence probability is the product of the two conditional absence probabilities. The scalar inequality and independence give at least $\Phi(t/N)$ times the corresponding conditional input entropy. Summing over bits gives the displayed estimate. If $n\ge19$ and $m\le49$, then $N\ge t\ge19$ and $n/t\ge19/24$, so $t/N\ge24/29$. Since $\Phi>29/18$ and $19^4>49^3$, the right side exceeds $\tfrac43\log19>\log49$, a contradiction.

## The finite verification

It remains to check the odd sizes $51\le m\le133$ and $19\le n\le67$. The inequality $n\le t$ already cuts this off at $n=66$. The extra endpoint is harmless. For $k=t-n<0$ the parameters are impossible. For $k=0$ every residual set would be empty despite $N\ge n$.

The search follows [finite_plus.cpp](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f199f669c8d468990ef7835bf4b3bc7f95ff317f/entropy/finite/extended/finite_plus.cpp) and its [proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f199f669c8d468990ef7835bf4b3bc7f95ff317f/entropy/finite/extended/finite_plus.md). Only the input and table bounds change in [finite135.cpp](finite135.cpp). The [earlier verification guide](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f199f669c8d468990ef7835bf4b3bc7f95ff317f/entropy/finite/README.md) links the [sparse-family replay](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f199f669c8d468990ef7835bf4b3bc7f95ff317f/sparse/README.md) and the [87-run audit](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f199f669c8d468990ef7835bf4b3bc7f95ff317f/entropy/finite/extended/check_finite.py). Those computations cover other dimensions and identify their external ground-set inputs. The single run below covers all the parameters needed here.

The extended program allows $n\le67$ and odd $m\le135$. Each prefix cell contains at most $q=(m-1)/2\le67$ residual sets because it refines one of the two initial cells. Thus pair products never exceed $4489$, output capacities are at most $135$, and only input sizes through $67$ are needed in the diagonal table. Each diagonal minimizer count is at most $133$. Indeed the first $s$ bins have caps $1,3,\ldots,2s-1$ totaling $s^2$. Before the target total is reached, one of these bins has at least two units of remaining capacity. Raising the minimum eligible count by two therefore never exceeds $2s-1$.

Throughout the supported parameter range $N\le121$, so $L_2\le121$. The edge bound $V(u)\le u\log_2(u)/2$ and the prefix bound $u\le67$ imply $-121\le C<3\cdot121<512$. The largest split has sixteen parent masks, so even $136$ infeasibility sentinels of $10^{16}$ fit in a signed 64-bit integer. For the dynamic-program product before division, the entropy contribution from one split class is at most $134\log2$ and $2d\log2\le134\log2$. Even their sum times $67\cdot10^9\cdot381966$ is below $4.8\cdot10^{18}$. The logarithm series and zero-cell comparison use signed 128-bit integers.

## Reproduction

Run in Bash from the directory containing the verifier. A C++17 compiler supporting signed 128-bit integers is required. The architecture flag is optional.

```bash
set -e
g++ -O3 -march=native -std=c++17 finite135.cpp -o f135
./f135 19 67 51 133 5 > fresh.log
diff -u replay.log fresh.log
```

The program must exit successfully and print `PASS 19 67 51 133 5 0 1`. The [recorded output](replay.log) has separate counts only for parameter pairs that reached depth three. Each pair of numbers is the number of profiles tested and the number accepted at that depth. A final `0/0` means the pruning excluded every fifth split before completion.

The optional command `python3 audit135.py` checks the source and output hashes, parameters and count totals. The command `python3 audit135.py --replay` builds a fresh executable and checks its output against the log.
