# Finite search with two residual pairs

This addendum extends the finite verification of Theorem 1(1) of the manuscript [Sparse union-closed families](../../../sparse/frankl_sparse.pdf). It uses the prefix entropy inequality, integer output losses, fixed-partner projection test and greedy coordinate rule proved there. The additional input is the **two residual pairs** conclusion in Section 3 of the general note [Entropy and coordinate deletion for union-closed families](../../deletion/frankl_general.pdf). We describe every change in the necessary conditions and the pruning in [finite_plus.cpp](finite_plus.cpp).

## Scope and notation

Choose a counterexample minimizing first the number $m$ of members and then the number $n$ of distinct nonzero columns. First discard zero columns and identify equal columns, preserving distinct rows and their union closure. Its size is odd, $m=2t+1$, and the maximum frequency is $t$. Removing the union and the $n$ maximal members $M_i$ avoiding their respective elements leaves a residual family $E$ of $N=m-n-1$ rows. Every column has at most $k=t-n$ ones in $E$. Put $q=N-k=t$. The residual family need not be union-closed. For every bit $i$ it contains at least two distinct pairs of rows differing only at $i$.

At depth $a$ let $P_i$ count the residual rows whose first $a$ bits have mask $i$. Let $F_i$ count the corresponding rows in the full family and write $Z_c=\sum_{i\lor j=c}P_iP_j$. The selected coordinates are maximal columns. The only corrections to $F_i=P_i$ are $n+1-a$ extra rows at the all-ones mask and one at each mask missing a single bit. Define the uncorrected budget

$$
B_a=\sum_c Z_c\log F_c-\Phi q\sum_i P_i\log P_i,
\qquad \Phi=\frac{1+\sqrt5}{2}.
$$

All logarithms are natural. A positive $Z_c$ with $F_c=0$ is impossible. The suffix gain below is subtracted from this budget when testing a profile. The original diagonal and zero-cell losses remain in force. The separate projection test is unchanged.

## Sharper lower bound on the suffix gain

As in the manuscript, starting with all coordinates, repeatedly delete one of the remaining suffix bits with the fewest edges among the *distinct projected residual rows*. Read the deletions backwards for the entropy calculation. Just before deletion suppose $s$ suffix bits are retained and there are $N-j$ distinct rows. The chosen bit has $d$ edges, so after deletion $j$ increases to $j+d$. The original residual pairs still give edges in the chosen direction, though multiple pairs can project to the same edge.

### An edge cap from all prefix cells

Put $V(0)=V(1)=0$ and for $u\ge2$ let

$$
V(u)=\max_{1\le r\le u/2}\bigl(V(r)+V(u-r)+r\bigr).
$$

Any $u$ distinct cube vertices span at most $V(u)$ edges. Split on a nonconstant bit and observe that at most the size of the smaller side can cross the split. This proves the claim by induction. Define

$$
D(0)=0,\qquad
D(p)=\max_{1\le u\le p}\bigl(V(u)-u\bigr)\quad(p>0).
$$

If a nonempty prefix cell held $p$ residual rows originally and now has $u$ distinct rows, its suffix edges number at most $u+D(p)$. The same bound works inside a **parent** cell when the next prefix bit has not yet been assigned. That bit is retained in the projected rows, and counting its edges too only increases the upper bound. Thus, using the known counts $R_i$ of either the current profile or its parent, put $C=\sum_iD(R_i)$. Averaging over suffix directions gives

$$
1\le d\le\min\left(k,\left\lfloor\frac{N-j}{2}\right\rfloor,
\left\lfloor\frac{N-j+C}{s}\right\rfloor\right).
$$

When $s=2$, also require $N-j\le L_2=\sum_i\min(R_i,4)$, replacing $4$ by $8$ when using the parent. For $s=1$ the test uses $N-j\le2^{a+1}$.

### Two edges with the same projection

A split class with $u$ absent and $v$ present original rows contributes

$$
H(u,v)=(u+v)\log(u+v)-u\log u-v\log v
$$

to the sum of bit entropies over rows. Let $b'$ be the total absent count in the $d$ split classes. As proved in the manuscript, their contribution to the suffix gain is at least

$$
(2-\Phi)(q-b')_+\sum_{\rm split}H(u,v).
$$

For $d\ge2$, $d\le b'\le j+d$. Indeed the excess of original rows over projected classes after the deletion is $j+d$, and every split class has at least one present row. By monotonicity in $v$ and concavity in $u$,

$$
\sum_{\rm split}H(u,v)\ge 2(d-1)\log 2+H(b'-d+1,1).
$$

For $d=1$, both original residual edges project to the unique edge. The two absent endpoints are distinct, as are the two present endpoints. Thus $u,v\ge2$ and $j\ge2$. Since $u+v-1\le j+1$ we obtain

$$
2\le b'\le j,\qquad H(u,v)\ge H(b',2).
$$

For either case minimize the resulting product at the two endpoints of the interval for $b'$, truncating the upper endpoint at $q$. This is valid because the entropy factor is increasing and concave, so its product with $q-b'$ is concave up to $q$ and the bound vanishes thereafter.

The routine `more` takes the minimum over allowed $d$ of this charge plus the bound for $(s-1,j+d)$. It starts at $(n-a,0)$, returns zero once $j\ge q$, and for $s=0$ requires $N-j\le2^a$ if $j<q$. The only profile parameters in the recurrence are $a,C,L_2$. Hence the same table can be used for all profiles sharing these values at fixed $m,n$.

## Pruning a split

Let $x_i$ be the number of ones of the new bit in cell $i$. We have $0\le x_i\le P_i$ and $\sum_i x_i\le k$. For an unordered pair of input masks write $K_{ij}$ for the cost of the refinement in the manuscript, including both orders when $i\ne j$. These costs include integer output losses. They are nonnegative, and their sum plus the child's suffix gain cannot exceed $B_a$. The child's suffix bound is first computed using the known parent counts. Write $B$ for the remaining budget.

At $a=3,4$ use $\lambda=12$. At the earlier levels use $\lambda=0$. Every feasible choice satisfies

$$
\sum_{i\le j} K_{ij}+\lambda\sum_i x_i\le B+\lambda k.
$$

Thus $12$ is simply a pruning parameter. Its validity uses only nonnegativity. The following two relaxations use lower bounds on the left side.

* **Reserve a cost for each output mask.** For distinct positive masks $i,j$ of nonempty input cells put $c=i\lor j$. Once $x_c=t'$ is given, the two target capacities are fixed. Compute $A_{ij}(t')$ as the minimum cost for that pair over all $x_i,x_j$ in their individual ranges, keeping $x_c=t'$ if $c$ is an input. It is always safe to substitute zero. Charge the sum of these minima at $c$ when assigning $x_c$. A target with $P_c=0$ has $x_c=0$ fixed from the start. Once both inputs have been assigned, charge only the difference between the actual cost and the reserved amount. The difference is nonnegative. The order of decreasing popcount ensures the target is assigned by then.
* **Relax independently at depth four.** The preliminary test `quick` replaces each such pair cost by $\min_{t'}A_{ij}(t')$. For fixed $x_0$ add $K_{00}$ and sum, over nonempty positive cells $i$, the minimum of $K_{ii}+K_{0i}+\lambda x_i$ over the individual range of $x_i$. Include $\lambda x_0$. If this exceeds $B+\lambda k$ for every allowed $x_0$ the entire profile can be skipped.

The recursive split uses the first relaxation, adding the amount reserved at $i$ to the individual minimum for $i$ while that cell is unassigned. The two relaxations are separate tests. No pair is charged twice. As in the earlier code, the child profile receives its own independent test when completely specified.

### Arithmetic and caching

The logarithm enclosures, scale $10^9$ and rounding directions are as in the manuscript. For a pair of distinct masks the program takes the maximum of zero and the rounded lower bound. It computes each remaining charge by subtracting the stored minimum from that **same** rounded cost, so nonnegativity of the difference holds for the integer computation too.

In `adv`, after swapping the inputs if necessary, the cache key consists of $P_i,P_j$, the target capacities $f,g$ and whether $c=i$. If $c=i$, then $t'$ is determined. It is $g$ when $f+g=P_i$, $g-1$ when $f+g=P_i+1$, and $P_i+1-f$ in the all-ones case. The all-ones excess is always greater than one in the search range. If any of the four integer keys is at least $28$ the routine uses zero. At depth four, the preliminary test is skipped for cells of size at least $22$. Its caches distinguish ordinary, single-missing-bit and all-ones targets and are reset between parameter pairs.

The program accepts $13\le n\le60$, odd $51\le m\le119$, and depth five. With $k>0$ all prefix counts are at most $q\le59$ and $N\le105$. In particular $-N\le C\le2N$, since $V(u)\le u\log_2(u)/2$ by induction in its recurrence. The largest partial assignment has sixteen old masks. At most $136$ unordered pair terms occur with the infeasibility sentinel $10^{16}$, so even their sum fits a signed 64-bit integer. Products in the logarithm series and the zero-cell comparison use signed 128-bit integers.

## Replay and interpretation

Run the [checker](check_finite.py) from this directory with Python 3.10 or later. By default it audits the [combined log](finite_plus.log), compiles [finite_plus.cpp](finite_plus.cpp) in a temporary directory and compares one short run against the archive. Set `CXX` to select a compiler supporting C++17 and signed 128-bit integers. The default is `g++`.

```bash
python3 check_finite.py
python3 check_finite.py --logs-only
python3 check_finite.py --replay -j 4
```

The second command uses only the Python standard library and runs no search. The third command repeats all 87 invocations with up to four workers. Each must exit successfully and reproduce the archived output line by line. A line beginning `UNRESOLVED` would describe a histogram surviving the tests. It would establish no counterexample.

Each `PASS` record ends one run and gives its seven arguments in order. They are the inclusive lower and upper values of $n$, the first and last odd $m$, depth five, the zero-based shard number and the number of shards. At $(n,m)=(13,99),(15,113),(15,115)$, the surviving depth-three profiles are partitioned by their zero-based serial numbers modulo two, four and 72 respectively. The logs for each such case appear in increasing shard order. Count the first three depths once per parameter pair and sum the disjoint counts from depth four onwards.

The 87 runs cover 287 distinct $(n,m)$ pairs, including the automatic exclusions. The program prints counts only for pairs reaching a depth-three test. All 30 such pairs together yield 800,642,561 completed depth-four profiles, of which 168,230,590 pass the depth-four tests. No fifth split reaches completion. The audit checks the run parameters, shard coverage, shared counts and totals against the archive. The audit assumes the earlier exclusions stated below. Only the full replay recomputes all the new searches.

Below are selected counts of complete profiles tested and accepted. A final $0/0$ means all fifth splits were pruned before completion.

| $n$ | $m$ | Depth 2 | Depth 3 | Depth 4 | Depth 5 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 13 | 95 | 65/54 | 18559/6350 | 4435356/568399 | 0/0 |
| 13 | 97 | 65/54 | 23848/8583 | 12121890/1626662 | 0/0 |
| 13 | 99 | 78/65 | 39169/15020 | 55510150/8219863 | 0/0 |
| 15 | 109 | 77/65 | 29667/9223 | 4939258/742620 | 0/0 |
| 15 | 111 | 91/77 | 53099/18275 | 55791776/10746459 | 0/0 |
| 15 | 113 | 92/77 | 66434/24058 | 131269666/27064218 | 0/0 |
| 15 | 115 | 107/92 | 102224/39603 | 495286108/110902101 | 0/0 |
| 16 | 117 | 91/77 | 51475/16558 | 29253433/6132745 | 0/0 |

For the baseline conclusion, use the twelve-element theorem and the earlier search through $m=93$. At $m=95$ the earlier search already covers $n\ge15$, independently of the fourteen-element theorem. The extra runs cover $n=13,14$ there, $13\le n\le48$ at $m=97$ and $13\le n\le49$ at $m=99$. Hence a counterexample has at least **101 members**.

With the additional [fourteen-element result reported by Koňařík and Teska](https://www.dml.cz/manakin/bitstream/handle/10338.dmlcz/152929/PokrokyMFA_70-2025-1_1.pdf), use the manuscript's earlier exclusion through $m=107$. The additional runs cover $15\le n\le56$ at each of $m=109,111,113$. The full set of runs at $m=115$ covers $15\le n\le57$. Hence under that input a counterexample has at least **117 members**. The last run rules out $16\le n\le58$ at $m=117$ under the same minimality assumptions. If a counterexample with $117$ members exists, the minimum number of distinct nonzero columns among such counterexamples is exactly $15$. The case $(15,117)$ remains undecided by these calculations.

In both conclusions we use $m\ge2n+1$ and oddness at the minimum. The code skips $k\le0$ since $k<0$ is impossible and $k=0$ would force all $N\ge n$ distinct residual rows to be empty. The external ground-set computations play the same roles as in the manuscript. This addendum does not independently verify them.
