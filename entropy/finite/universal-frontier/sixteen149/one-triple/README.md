# The 16-point, 149-member case with one triple

**All 227 normalized star orders are excluded for a smallest counterexample with 16 points, 149 members and exactly one triple.** Two elementary restrictions leave 89 orders. Exact integer substitutions contradict two of them. Numerical conic infeasibility excludes the other 87. The computation includes all possible four-set counts in every order. The last order has two independent routes to an explicit numerical verdict. [Model](model.py) · [Solver records](runs.json.gz) · [Coverage checker](check.py)

## Why the triple consists of three isolated points

Write $T$ for the triple. In a compressed counterexample each component of the column-inclusion order is a star. A row containing a leaf contains its center, and stability permits adjoining a missing leaf whenever its center is present. Every nonempty row meets at least three components. If a row meets only two components, adjoining it injects the rows missing both centers into the rows containing both centers, so the two center frequencies sum to at least the family size. The corresponding one-center injection is immediate. Hence the three points of $T$ are centers of distinct components. [Compression and marked rows](../../../rank-entropy/rank.tex) · [Three-component argument](../../size139/README.md)

Let $d_0$ count the rows disjoint from $T$, including the empty row. The established avoidance bound gives at least 29 nonempty disjoint rows, so $d_0\ge30$. If any center of $T$ has a leaf $y$, every disjoint row $D$ omits $y$. Union closure gives $D\cup T$, and stable compression gives $D\cup T\cup\{y\}$. These $2d_0$ rows are distinct, since deleting $T$ and $y$ recovers $D$. Let $z$ denote the number of rows containing $T$. The sum of its three point frequencies is at least $3z+149-d_0-z$ and at most $3\cdot74$. Substituting $z\ge2d_0$ would give $3d_0\le73$. Thus every point of $T$ is an isolated component. All possible triples on a fixed admissible order are equivalent under permutations of the isolated points. [Disjoint-row bound](../../../fourteen/context/frankl_restrictions.md) · [Avoidance refinements](../../../fifteen/avoidance/README.md)

Each marked omission row contains at least 75 family members counting itself, since at most 74 members can contain the omitted point. On seven points, with no singletons or pairs and at most one triple, at most $1+1+\binom74+\binom75+\binom76+\binom77=66$ members are available. Thus every omission mark has size at least eight. Its missing star has size at most eight. This excludes 41 orders. A further 97 orders contain fewer than three isolated points, leaving 89.

## What the model counts

For each surviving partition, take the last three isolated points for $T$. The model refines star-filter orbits by permutations preserving this triple, counts the exact intersections with $T$ and the ordinary marked rows, and imposes the forced unions and stable compressions on each orbit. Its mixed positive-semidefinite Gram matrices and exponential-cone entropy bound use the existing rank model. [Marked-orbit constraints](../../marked/README.md) · [Mixed Gram constraints](../../marked/mixed.md) · [Rank model](../../../rank-extension/README.md)

For each exterior base $D\subseteq[16]\setminus T$, the traces $A\cap T$ of members with $A\setminus T=D$ form a union-closed family on three points. Every occupied fiber contains the full trace. The empty base has just the empty and full traces, and all other fibers have minimum total rank four because $T$ is the unique triple. The model counts each trace type at every exterior rank $e$ with capacity $\binom{13}{e}$. The counts of rows of size $a$ meeting $T$ in $h=a-e$ points give the existing rank-pair variables with union rank $e+3$. Pairs of rows of ranks 3 through 7 within one fiber give lower bounds on residual pair counts because all marked ranks are at least eight. [Fiber inequalities](fibers.py)

The local model classifies the family members contained in a selected five- or six-point output. It permits either no triple or one specified triple up to relabeling. It enumerates all contained four- and five-sets subject to union closure and the established four-set caps. For each output it records the counts of proper members at ranks 3, 4, and 5 and of ordered pairs of proper members whose union equals that output, retaining the applicable ranks. Summing the profiles gives exact linear equalities for the aggregate rank variables. There are 16 profiles on five points and 1,006 on six. [Profile enumeration](output_profiles.py) · [Rank-dependent four-set caps](../../../rank-extension/check.py) · [Shared local inequalities](../local.py)

## Solver and replay results

The exact presolver removes nonnegative variables forced to zero by nonnegative sums bounded above by zero. At indices 47 and 67, the resulting system has an empty left side bounded above by a negative integer. The coverage checker reconstructs those contradictions using integer arithmetic.

MOSEK 12.0.1 returned primal-infeasibility solution and problem statuses on 85 orders. COPT 8.0.7 returned infeasible on orders 223 and 224. A second engine solved each of these 87 successful CBF inputs using its same SHA-256. COPT independently confirmed 70 of the MOSEK exclusions. The other 17 cross-checks returned numerical difficulty or unknown status. The original model on 224 returned unknown or numerical difficulty. MOSEK then returned explicit primal infeasibility on each of five intervals of the original four-set count, covering 0–20, 21–22, 23, 24–25 and 26–131. These five inputs suffice for the conclusion using the original constraints.

A separate, unbranched run also requires at least 32 nonempty members disjoint from $T$ and, for every exterior point, at least 14 of them omitting that point. For the first bound, the published refinements exclude 29 and smaller disjoint sizes. At sizes 30 or 31 the disjoint family, including the empty set, would have at least 31 members on at most 13 physical points, all nonempty members of size at least four. The frequency bound from 14 omissions would then give maximum frequency at most 17, contradicted by the independently verified 18-frequency result. [Avoidance proof](../../../fifteen/avoidance/README.md) · [Physical-support frequency result](../../../fifteen/omission-fibres/README.md)

For the same retry, each exterior orbit imposes two further inequalities on the numbers $N_h$ of members whose trace on $T$ has size $h$. In each occupied fiber, $k$ selected singleton traces require all $\binom{k}{2}$ of their pair unions. Since $0\le k\le3$, this implies $N_2\ge N_1-N_3$ and $N_2\ge2N_1-3N_3$ after summation over the exterior orbit. The second run on 224 returned COPT infeasible with the full 0–131 range of four-set counts. [Extra inequalities](avoidance.py)

Run the first two commands with standard Python. The first checks the full order inventory and saved verdicts. The second regenerates all local profiles. With MOSEK Fusion available, the third command additionally regenerates each of the 93 CBF inputs and compares its SHA-256 to the archived solver input. The final two commands reproduce the last exclusion in the exporter and COPT Python environments, respectively. Each numerical solve used one thread.

```sh
python3 -B check.py
python3 -B output_profiles.py
python -B check.py --rebuild
python -B model.py leaf.cbf 224 --avoidance
python -B ../../../fifteen/solver/conic_solve.py copt leaf.cbf --seconds 8
```
