# Full Gram and Shannon constraints at 151 members

In the normalized fifteen-point minimum-four case at 151 members, **24 through 31 four-sets remain possible by the rank-count test alone**. The count was previously restricted to 23 through 32. An exact certificate excludes each endpoint. Three more certificates exclude the full interval 24–31 for the star partitions $(3,2,1^{10})$, $(2,2,1^{11})$ and $(2,1^{13})$. All five certificates replay with integer arithmetic. The underlying rank bounds use the fourteen-point theorem. [Earlier four-set bounds](../anchor-cases/) · [Rank normalization and inequalities](../../rank-entropy/frankl_rank_entropy.pdf) · [Certificate checker](conic_check.py)

| Hypothesis in addition to 151 members and minimum size four | Positive integer multipliers |
| --- | ---: |
| Exactly 23 four-sets | 277 |
| Exactly 32 four-sets | 301 |
| 24–31 four-sets and marked counts $S_{12}=1,\ S_{13}=1,\ S_{14}=13,\ S_{15}=1$ | 314 |
| 24–31 four-sets and marked counts $S_{13}=2,\ S_{14}=13,\ S_{15}=1$ | 289 |
| 24–31 four-sets and marked counts $S_{13}=1,\ S_{14}=14,\ S_{15}=1$ | 306 |

The marked counts not listed in a row of the table are zero. A star of size $s$ contributes one maximal avoiding set of rank $15-s$ and $s-1$ of rank 14. The full set supplies the sixteenth marked row. These counts give the three listed profiles, numbered 162, 169 and 170 in the ordering used in the star search. The five certificates establish the indicated exclusions independently of floating-point solver statuses. Establishing full size-151 coverage also requires the other normalized cases. [Fifteen-point results](../)

## The shared conic model

Put $L=151-17=134$. The rank model counts residual and marked members by $F_a,S_a$. For an ordered residual pair with ranks $a,b$ and union rank $u$, $Y_{abu}$ counts its occurrences, with $Y_{abu}=Y_{bau}$; $W_{abu}$ uses a marked second member. In addition to the fixed-size model, we used the checked four- and five-anchor fibre rows, the 55-small-member floor, the star bound, and the 47 distinct integer-moment directions archived with the integer-rank calculations. Fixing $F_a=f$ gives $\sum_uY_{abu}=fF_b$ and $\sum_uW_{abu}=fS_b$; fixing $S_b=s$ gives $\sum_uW_{abu}=sF_a$. In this branch $S_4=0$ by the omission-capacity inequality, so an exact four-set count fixes $F_4$. [Anchor inequalities](../anchor-cases/check.py) · [Integer moments](../integer-ranks/check.py)

For each $\ell=0,\ldots,7$, impose the full positive semidefinite constraint

$$
 G_\ell(a,b)=\sum_u \operatorname{gram}(15,a,b,u,\ell)Y_{abu},\qquad G_\ell\succeq0.
$$

Here the Gram kernel and rank range are exactly those in the rank certificate checker. The export replaces each block by $D^{-1}G_\ell D^{-1}/L$, where $D_{aa}$ is the square root of its positive kernel coefficient at $(a,a,a)$. Removing ranks forced to be zero leaves block dimensions $10,10,10,9,8,6,4,2$ in the unsplit model. These operations preserve positive semidefiniteness. [Gram kernel](../../rank-entropy/verify.py)

Write $Y_u=\sum_{a,b}Y_{abu}$, counting both orientations, and $N_u=F_u+S_u$ with missing residual ranks assigned zero. Optimizing the rank-weight inequality over all positive weights gives

$$
 \sum_u Y_u\log(Y_u/N_u)\le
 \operatorname{entropy\_rhs}(15,L)/\operatorname{LOG}+L^2 .
$$

The exporter uses the twelve nontrivial rank groups and closed exponential cones with coordinates $(N_u/L,\ Y_u/L^2,\ -t_u)$. It bounds $\sum_u t_u$ by the displayed right-hand side divided by $L^2$, minus $\log L$. This implements the limiting convention at zero counts and uses the existing outward-rounded right-hand side. The unsplit input had 597 scalar count variables and 4,076 ordinary linear constraints after simplifying fixed zeros and repeated rows. The semidefinite variables and entropy epigraphs are additional. [Entropy derivation, equations (2) and (3)](../../rank-entropy/rank.tex) · [Conic exporter](conic_build.py)

## Numerical comparison and exact replay

MOSEK 12.0.1 and COPT 8.0.7 read the same CBF bytes for each solve, in sequence on logical CPU 1 with one solver thread and a 60-second solver limit. At fixed four-set counts both reported infeasibility at 23 and 32. COPT reported a feasible optimum at every integer count 24–31. MOSEK reported a feasible optimum at 24–29 and unknown at 30 and 31. For the unsplit range 23–32, COPT reported feasibility and MOSEK stalled. All feasibility statements concern continuous counts in this relaxation.

We also tested all 20 marked-rank profiles retained by the preliminary marked-incidence LP. On the aggregate 24–31 interval COPT reported infeasibility on 13 profiles, feasibility on five and a numerical stop on two. MOSEK reported a primal-infeasibility certificate on eight, feasibility on five, unknown on six and an ill-posedness certificate on one. Seven follow-up inputs included fractional residual counts per star-order orbit, their exact capacities, their marked-pair counts, and the inequalities obtained by joining a residual member to a marked member. Of those seven models, one (profile 159) had no conclusive answer from either solver. Numerical stalls and ill-posedness statuses contribute no exclusions. The machine-readable record includes all 44 paired runs, including four objective probes on residual rank 13, the CBF digests, statuses and timings. [Run record and integer multipliers](conic-runs.json) · [Orbit constraints](conic_orbits.py)

For the five exact exclusions, we diagonalized the numerical MOSEK dual PSD matrices and rounded their directions to integer vectors in the original Gram coordinates. Each such vector yields a valid scalar inequality. The exponential-cone dual gave a positive rational set of rank weights for the existing outward-rounded logarithmic inequalities. We added these inequalities to the archived directions and asked Gurobi for a Farkas ray. The final checker verifies only the resulting positive integer combination. It bounds any residual negative coefficients using the known nonnegative block masses $L^2,16L,16,L$ and requires a strictly positive integer contradiction. Run it from this directory using the standard Python library.

~~~sh
python3 -B conic_check.py
~~~

To reproduce a paired numerical test, run the first and second commands in an environment with MOSEK Fusion, and the third with COPT's Python API. The elapsed times and solver status on difficult inputs can depend on the solver versions and floating-point environment.

~~~sh
taskset -c 1 python -B conic_build.py q23.cbf 23 23
taskset -c 1 python -B conic_solve.py mosek q23.cbf
taskset -c 1 python -B conic_solve.py copt q23.cbf
~~~
