# The fifteen-point problem

A counterexample would be a finite union-closed family with nonempty union in which every point occurs in strictly fewer than half the members. Identify points with identical nonzero incidence columns before measuring set sizes. This operation preserves the number of members, all point frequencies and union closure. Frankl’s conjecture has been checked through fourteen points. The fifteen-point case remains open. [Fourteen-point replay and mathematical audit](../fourteen/README.md)

| Necessary condition on fifteen points | Scope and evidence |
| --- | --- |
| **At least 153 members** | Minimizing the size gives an odd counterexample. Exact integer rank-count certificates eliminate every branch at 147 and 149, and all-sizes reductions plus marked profiles and conic inequalities eliminate 151. [Solver-based coverage](../universal-frontier/marked/README.md) · [Certificates and normalization](integer-ranks/README.md) |
| At least **30 members of sizes 3 to 5** and **55 of sizes 3 to 6** | Both use the fourteen-point theorem. A separating family needs at least 21 through size five even without that theorem. Thus a smallest nonempty member has size 3, 4 or 5. [Rank paper](../rank-entropy/README.md) · [Through size six](ranks-through-six/README.md) |
| At most **138 four-sets** at minimum size four, or **991 five-sets** at minimum size five | The two upper bounds use local Frankl-completeness and integer moments. [Moment certificates](moments/README.md) |
| At minimum size five, **249 to 5,816 members**, including **53 to 991 five-sets** | Exact arithmetic gives a lower bound of 247. Gurobi excludes 247 by combining integer rank products with the exact count splits. The upper bound is 5,815 after odd-size normalization. [Anchored counts and Gurobi runs](anchor-cases/README.md) · [Interval bounds](minimum-five-intervals/README.md) |
| At least **32 nonempty members disjoint from each triple** and at least **eight exterior points** in their union | With the empty set present, at least 33 disjoint nonempty members are needed at odd sizes from 243 and even sizes from 234. The underlying fibre inequality applies in arbitrary dimension. [Baseline and checked SAT refutations](avoidance/README.md) · [Stronger bounds](triple-cuts/README.md) |
| **At most five triples** and **29 of 49 complete triple layers excluded** | The classification lists all 49 up to relabelling. The first LP screen eliminated 24 layers. Complete local trace profiles eliminated four more by exact integer certificates, including the last six-triple layer. Three optimizers excluded one further four-triple layer numerically. Only three five-triple configurations remain. [Original classification](triples/README.md) · [Solver screen](solver/README.md) · [Local profile certificates](solver/hull.md) |

## How size 151 was excluded

At 151 members the triples of a normalized minimum would be disjoint. Exact certificates exclude two through five triples, and Gurobi excludes all five maximal-avoidance sizes in the one-triple case. The minimum-five bound eliminates that case too. At minimum size four the anchored model first restricted the count to 23–32 four-sets. Exact certificates from COPT and MOSEK-assisted work eliminate both endpoints. The 172 possible compressed column orders at zero triples reduce to three in the ordered-incidence LP. All three are infeasible across 24–31 four-sets. This eliminates 151 and leaves 153 as the first open odd size in the fifteen-point size search. [Integer rank and avoidance cases](integer-ranks/README.md) · [Marked-order coverage](../universal-frontier/marked/README.md) · [Conic certificates](solver/conic.md)

Methods from the small-family papers yield further restrictions on conditional point frequencies in larger families. [Sharp small-cell bounds adapted from Peng and Correia](small-families/README.md) · [Twice-omitting subfamilies](omission-fibres/README.md)

The exact exclusions extend further in some branches. Two triples are excluded through size 155, three or four through 171, and five disjoint triples through 229, at the odd sizes covered by the normalization. These are restrictions at the specified sizes. The universal member bound is now 141. [Fixed-size case inventory](integer-ranks/README.md) · [Cross-dimension bounds](../README.md)

## Whole-family searches

The direct binary and SAT formulations impose union closure on actual sets. Gurobi, CPLEX and COPT reached their limits on the full fifteen-point MIP. Kissat also reached its limit on the full SAT model. The shared-input timings compare solvers on one logical CPU. They do not give a reliable completion time for the whole search. [Models, checks and timings](solver/README.md)
