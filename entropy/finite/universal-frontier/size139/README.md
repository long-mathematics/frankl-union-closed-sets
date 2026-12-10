# The 139-member cases on 17 and 18 points

**The computation excludes 139 members on both 17 and 18 points for a normalized smallest counterexample.** Two or more triples are excluded by exact integer inequalities. Zero and one triple are excluded by recorded numerical infeasibility verdicts. The results concern the derivation for a smallest counterexample in the rank manuscript. [Normalization](../../rank-entropy/rank.tex) · [Zero triples on 17 points](../marked/mixed.md) · [Zero triples on 18 points](../marked/mixed18/README.md)

| Points | Triples | Star partitions | After the marked-rank tree | After the orbit LP | After the conic tests |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 0 | 293 | 82 | 12 | 0 |
| 17 | 1 | 293 | 80 | 8 | 0 |
| 18 | 0 | 381 | 118 | 20 | 0 |
| 18 | 1 | 381 | 135 | 18 | 0 |

For two or more triples, the five new price lists reuse the disjoint-triple completion inequalities from the 137-member calculation. Two also use the inequality $\sum_{b=3}^{n-2}(n-b)S_b\le n$. Each marked row counted on the left misses an entire nontrivial star, and those stars are disjoint. The five exact checks cover two through four triples at 17 points and two through three at 18 points. The four higher triple counts were already covered by exact rank certificates. This avoids solving separate orbit LPs for the 263 shapes that survived the marked-rank tree across the five new cases. [Completion inequalities](../size137/README.md) · [Initial rank certificates](../rank-certificates.json.gz) · [New price lists and orbit LP verdicts](runs.json.gz)

## The one-triple conic calculation

The joint residual and marked Gram matrices exclude all eight remaining 17-point orders and 15 of the 18 orders on 18 points. Across these 26 inputs, MOSEK 12.0.1 reported primal infeasibility on 20 and unknown status on six. COPT 8.0.7 reported infeasibility on 17 and numerical difficulty on nine. MOSEK reported stalled termination on all 26. Each exclusion uses its explicit infeasibility status or COPT's infeasible status. The 18-point files use a nonnegative scalar for each one-dimensional positive semidefinite block. The paired solver records contain the input hash and both full statuses for every order. [Model](../marked/mixed.md) · [Input hashes and solver records](triple-cones.json.gz)

A member of a compressed counterexample must meet at least three star components. If it meets one component with center $c$, adjoining the member injects the rows missing $c$ into those containing it. If it meets two components with centers $c,d$, every row missing both centers is disjoint from the member. Adjoining the member injects those rows into the rows containing both. Thus $f_c+f_d\ge m$. In particular the unique triple $T$ must consist of three centers.

For each of the last three orders, fix $T$ up to the permutations that preserve the stars. There are four placements in each order. Refine each residual orbit by the subgroup preserving $T$ and impose that $T$ is the sole three-set. Adjoining $T$ to any row gives another row. For each residual rank $a$, the count of sets $A$ with $|A\cup T|=u$ equals $Y_{a,3,u}$. These conditions, together with the marked-row incidences and degree bounds in the refined orbits, exclude all placements of order 369 and three of the four placements in each of orders 375 and 376. [Orbit calculation](anchor_orbits.py) · [Conic model](anchor_cones.py)

For the remaining placement in each of these two orders, split the number $F_4$ of residual four-sets into the intervals 0–15, 16–20, 21–25, 26–30 and 31–119. The family has 119 residual rows. In a bin $l\le F_4\le h$ the identity $\sum_u Y_{a,4,u}=F_aF_4$ gives lower and upper bounds $lF_a$ and $hF_a$ for the sum. All ten bins returned a numerical infeasibility verdict. The archive includes both unsuccessful parent runs and the final branches. All 22 anchored inputs were regenerated from the checked-in exporter and matched the input SHA-256 in the solver records. [Branch records](anchor-runs.json.gz)

## Reproduction

Run the following from this directory with standard Python to check the positive integer multipliers, partition coverage, orbit placements, bin coverage and saved verdicts.

```sh
python3 -B check.py
python3 -B check_cones.py
```

The marked-rank and orbit LPs run under Gurobi. The tree prints the list of indices to pass to the orbit runner. The second command illustrates two indices. [Tree model](../marked/tree.py) · [Orbit model](../marked/profiles.py)

```sh
python -B ../marked/tree.py 17 139 0 --star-degrees
python -B ../marked/profiles.py 17 139 0 --seconds 30 --index 194 197
```

To reconstruct one of the final CBF inputs, the following command selects order 375, its three-singleton triple, and the 21–25 four-set bin. Export with MOSEK Fusion installed, then run the solver in its own Python environment. Both solvers use one thread. [Solver driver](../../fifteen/solver/conic_solve.py)

```sh
python -B anchor_cones.py leaf.cbf 229376 2 2 2 2 2 1 1 1 1 1 1 1 1 --four-bounds 21 25
python -B ../../fifteen/solver/conic_solve.py copt leaf.cbf --seconds 20
```
