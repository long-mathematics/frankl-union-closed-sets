# Universal counterexample size

**Every counterexample has at least 141 distinct members** using the reproduced fourteen-point theorem and the computer calculations below. The bound is **143** with at most sixteen distinct nonzero incidence columns and **153** with fifteen. The universal bound of 151 remains open.

## Why the 137-member search suffices for 139

Choose a counterexample with as few members $m$ as possible, then as few distinct nonzero incidence columns $n$ as possible. The normalization theorem gives an odd $m$. Earlier calculations give $m\ge137$ and exclude $m=137$ on $n\le16$. The complete prefix run excludes $19\le n\le68$ at 137, and $m\ge2n+1$ bounds every possible $n$ at that size. Only $n=17,18$ remain. All triples are disjoint at 137. The following three checks cover every number of triples. [Earlier exclusions](../rank-extension/README.md) · [Prefix, input bounds, and certificates](size137/README.md)

| Ground points | Cases with at least two triples | Cases with zero or one triple |
| ---: | --- | --- |
| 17 | Exact integer contradictions at 2, 3, 4, 5 triples | Gurobi reported infeasible for 293 compressed column orders at each of 0 and 1 triples. |
| 18 | Exact integer contradictions at 2, 3, 4, 5, 6 triples | Gurobi reported infeasible for 381 compressed column orders at each of 0 and 1 triples. |

The numerical part comprises 1,348 orders across these four branches. Each row of the coverage file records which LP sufficed. CPLEX independently re-solved one 17-point LP that required the full closure constraints. [Models, partition coverage and receipts](marked/README.md) · [Independent CPLEX and orbit checks](marked/audit/README.md)

## Excluding 139 members

On nineteen points, the arithmetical rank check covers four through six triples, and two further disjoint-triple certificates cover two and three. The grouped order and conic calculation eliminates zero and one triple. Its 21 successful group models cover all 544 surviving orders across the two triple counts. The prefix verification excludes every ground from twenty upward. [Group proof, solver statuses and coverage](grouped-cones/README.md) · [Nineteen-point rank screen](higher-ranks/README.md) · [Two and three triples](higher-ranks/disjoint139/README.md) · [Prefix verification](prefix/README.md)

At size 139 on sixteen points, the last star order fell to an exact certificate after splitting at a maximum-frequency point. On seventeen and eighteen points, Gurobi reduced the zero- and one-triple cases to 58 orders, and joint marked/residual Gram and entropy constraints eliminated them. On the final two branches, fixing the unique triple and splitting by the number of four-sets gave complete numerical coverage. The necessary conditions apply also to a minimum chosen within at most eighteen points. [Sixteen points](sixteen/README.md) · [Seventeen and eighteen points](size139/README.md) · [One-core grouping benchmarks](marked/tree.md)

## What universal 151 would require

After 139, it is enough to exclude normalized minima at each remaining odd size through 149. Grounds through fifteen are already covered. The prefix calculation supplies the upper endpoint of each ground-size interval. [High-dimensional verification](prefix/README.md) · [Fifteen-point calculation](../fifteen/README.md)

| Possible number of members | Ground sizes requiring further case analysis |
| ---: | --- |
| 141 | 17–20 |
| 143, 145, 147 | 16–20 at each size |
| 149 | 16–21 |

At 141 members on sixteen points, 31 conic groups and three exact rank certificates cover every possible number of triples. [Sixteen-point coverage at 141](grouped-cones/sixteen141/README.md)

These are at most 25 pairs of ground size and member count. Each pair contains multiple structural cases. In the first one-thread Gurobi pass over 127 prescribed-triple rank LPs through eighteen points for sizes 137–149, 25 were infeasible and have exact positive-multiplier certificates. The other 102 admitted fractional rank counts. The later 137-member computation covers the entire first size. A separate screen of the remaining grounds from 19 through 21 gives 32 additional exact exclusions across 85 LPs. [Higher-dimensional results](higher-ranks/README.md) · [All initial LP outcomes](rank-screen.tsv) · [Exact certificates](rank-certificates.json.gz) · [Checker](check.py)

At sixteen points, 149 members and zero triples, COPT excludes the all-coatom order even with the four-set count unrestricted. With two two-point stars and twelve isolated points, COPT and MOSEK both report feasible aggregate counts even after fixing exactly 24 four-sets and imposing the corresponding rank-pair identities. Even after fixing one four-set that contains an entire two-point star and two isolated points, both solvers find feasible aggregate counts. Three other four-set orbit types have been excluded and their populations set to zero in this test. Resolving that example requires an additional property of actual families or a finer branch. These outcomes give no reliable completion time for universal 151. [Feasibility at 24 four-sets](marked/stress149/README.md) · [Other tested orders](marked/mixed.md#testing-the-149-member-target)
