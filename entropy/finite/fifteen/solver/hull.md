# Complete local trace profiles on fifteen points

A strict fifteen-point counterexample cannot have exactly the six triples forming three disjoint pairs of type P2. In each P2 pair the two triples meet in one point. The three pairs together cover all fifteen points. An exact certificate combines just two strict point-frequency inequalities and 76 inequalities for trace families on five points. Neither a smaller-ground theorem nor a local Frankl-completeness bound is required for this case. This closes the last six-triple layer that was feasible in the earlier Gurobi screen. The other layers retain the verification status of their own checks. [Triple patterns](../triples/README.md) · [Earlier solver screen](README.md)

The table gives the results for this layer and the five-triple layers that survived the earlier screen. P1 means one triple, D2 means two triples meeting in two points, and P2 means two triples meeting in one point. Distinct named components have disjoint supports. Every layer specifies the entire set of three-element members.

| Layer index | Components | Result |
| ---: | --- | --- |
| 19 | D2 D2 P1 | Exact contradiction using 18 global and 277 fibre inequalities. The integer margin is 9,822. |
| 23 | D2 P1 P2 | Exact contradiction using 21 global and 512 fibre inequalities. The integer margin is 73,252. |
| 25 | D2 P1 P1 P1 | Gurobi found feasible orbit means and local profile mixtures. |
| 27 | P1 P2 P2 | Exact contradiction using 11 global and 246 fibre inequalities. The integer margin is 40,794. |
| 28 | P1 P1 P1 P2 | Gurobi found feasible orbit means and local profile mixtures. |
| 29 | P1 P1 P1 P1 P1 | Gurobi found feasible orbit means and local profile mixtures. |
| 43 | P2 P2 P2 | Exact contradiction using 2 global and 76 fibre inequalities. The integer margin is 152,383. |

Combining these exact exclusions with the other numerical layer exclusions leaves only three five-triple patterns in the screen. Either all five triples are disjoint, or exactly one pair intersects and the other three are disjoint from everything else. In particular, two distinct intersecting pairs would force at most four triples, conditional on the other numerical exclusions. A feasible relaxation establishes no counterexample.

## Four-triple screening

All eight original four-triple models received a second test with up to 15 pricing rounds and a 30-second single-core solve budget per layer after model construction. Complete component profiles were available for indices 10, 12, 13, 15, 16 and 17. For index 11 (P1 D3) and index 14 (P1 P3), the driver used the maximal supported proper P1, D2 or P2 subcomponents. It enumerated the component patterns of at most five points. Inside a larger component, a local orbit may meet several global orbits, so the mean local count is the sum of the corresponding individual orbit means.

Gurobi obtained zero artificial deviation at indices 10, 11, 12, 13, 15, 16 and 17. CPLEX 22.2.0.0 independently reoptimized the seven exported restricted masters and returned objective zero throughout. At index 14 the omitted-profile pricing correction left a positive lower bound of 0.0495960 after eight rounds. Rounding the local dual vectors and recomputing every local support bound as an integer gave a 1,008-variable, 19,055-row outer LP. CPLEX reported it infeasible in 0.68 seconds and COPT 8.0.7 in 5.12 seconds, both on one core. This is a numerical exclusion. An attempt to obtain a standalone integer witness using only the smaller projected catalogues and the reconstructed global rarity, size, avoidance, rank-cap and forced-union rows returned a feasible relaxation. The separate integer checker verifies only the four layers in the table above.

The following command exports the LP for the second solver.

```bash
OPENBLAS_NUM_THREADS=1 python3 -B hull_gurobi.py 14 --seconds 30 --iterations 15 --export-cuts layer14.mps.gz
```

For feasible layers the option `--export-master` writes the restricted LP. Its objective is the sum of nonnegative deviations. An objective of zero meets all the original orbit constraints and all the matched local profiles.

## How a local profile constrains the full family

Adjoin the empty set to a hypothetical counterexample. A singleton or two-element member would force a frequent point by the usual injection, so the named triples are the smallest nonempty members. The top and every union of named triples are compulsory.

Uniformly relabel the family by permutations preserving the named layer. These include the automorphisms within a component, permutations of identical components, and permutations of unused points. Let $p_g$ be the resulting membership probability of a set in orbit $g$. Every $p_g$ lies in $[0,1]$, with exact endpoints for compulsory and forbidden members. The underlying family may have trivial symmetry.

Fix one component with support $C$ and an exterior index $E\subseteq U\setminus C$. The traces $\{S\subseteq C:E\cup S\in\mathcal F\}$ form a union-closed family. They are stable under unions with each named triple in $C$. Whenever the fibre is occupied its full trace $C$ occurs, because $C$ is a union of named triples. The profile records the number of traces in each orbit of the component automorphisms. The checker splits the Boolean cube by one coordinate to enumerate every union-closed family, then filters for these conditions. It finds the following counts before applying additional requirements at a given $E$.

| Component | Occupied labelled families | Distinct profiles |
| --- | ---: | ---: |
| P1 | 90 | 24 |
| D2 | 2,216 | 450 |
| P2 | 808,154 | 15,913 |

For a local orbit $j$ of size $n_j$, all sets $E\cup S$ with $S$ in that orbit belong to one global orbit $g(E,j)$. The expected local count is $n_jp_{g(E,j)}$. For any integer vector $w$, summing the local counts with weights $w_j$ gives a valid upper inequality

$$
\sum_j w_j n_j p_{g(E,j)}
\;\le\;\max\left(0,\max_{v\in V_E} w\cdot v\right).
$$

Here $V_E$ lists the occupied profiles compatible with the compulsory and forbidden labelled members. The zero term includes the empty fibre. An occupied profile is checked even if it comes from a local family that might never occur in a complete fifteen-point construction. This keeps the inequality valid for every actual family.

## Exact checks

The global rarity row for a point $i$ comes from $2d_i-|\mathcal F|\le-1$, averaged over the same relabeling. Some five-triple certificates also use local rank caps. For a fixed $u$-set $B$, the count of rank-$k$ members inside it is bounded by $c_k(u)$. If $B$ is absent, the union of those members misses a point of $B$, giving the stronger cap $c_k(u-1)$. Hence the expected count is at most $c_k(u-1)+(c_k(u)-c_k(u-1))p_{[B]}$. The three five-triple certificates need just two published local bounds. A five-point set permits at most four four-sets in a counterexample by Morris. An eight-point set permits at most eleven by Pulaj and Wood. Counting over nine one-point deletions then gives at most $\lfloor9\cdot11/5\rfloor=19$ four-sets on nine points. All other caps in these three certificates concern facets, where two distinct facets force $B$ by union and the total possible count is $u$. [Morris, Theorem 1](https://arxiv.org/abs/math/0702348) · [Pulaj–Wood, Theorem 2.3](https://arxiv.org/abs/2301.01331)

The certificate contains positive integer multipliers for the global inequalities, signed integer test vectors for the fibres and their claimed support bounds. The replay recomputes those bounds by exact enumeration and rebuilds every global coefficient from labelled subsets. After addition, the minimum left side over the permitted unit intervals already exceeds the right side by the margin in the table.

Run the standard-library verification from this directory with Python 3.10 or later.

```bash
python3 -IB hull_check.py
```

The independent checker covers the full weighted contradiction for every certificate in the archive, including the global rows. It uses a different catalogue construction from the Gurobi discovery run, which grew closures one trace at a time. [Integer certificates](hull-certificates.json.gz) · [Exact checker](hull_check.py) · [Coordinate-split catalogue](../moments/check.py)

For the solver experiment, run `OPENBLAS_NUM_THREADS=1 python3 -B hull_gurobi.py 43` with Gurobi, its Python API and NumPy available. The driver exports the subcomponent model and adds a convex mixture of profiles for each distinct exterior fibre. It prices omitted profiles against the restricted LP dual. A zero sum of artificial deviations means the original constraints and all fibre-marginal equations can be met simultaneously in the numerical relaxation. Distinct fibre mixtures may still fail to come from any single union-closed family. [Gurobi driver](hull_gurobi.py)
