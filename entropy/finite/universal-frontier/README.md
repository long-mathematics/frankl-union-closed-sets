# Universal counterexample size

**Every counterexample has at least 139 distinct members** using the reproduced fourteen-point theorem and the computer calculations below. On fifteen distinct nonzero incidence columns the corresponding bound is **153**. The universal bound of 151 remains open.

## Why the 137-member search suffices for 139

Choose a counterexample with as few members $m$ as possible, then as few distinct nonzero incidence columns $n$ as possible. The normalization theorem gives an odd $m$. Earlier calculations give $m\ge137$ and exclude $m=137$ on $n\le16$. The complete prefix run excludes $19\le n\le68$ at 137, and $m\ge2n+1$ bounds every possible $n$ at that size. Only $n=17,18$ remain. All triples are disjoint at 137. The following three checks cover every number of triples. [Earlier exclusions](../rank-extension/README.md) · [Prefix, input bounds, and certificates](size137/README.md)

| Ground points | Cases with at least two triples | Cases with zero or one triple |
| ---: | --- | --- |
| 17 | Exact integer contradictions at 2, 3, 4, 5 triples | Gurobi reported infeasible for 293 compressed column orders at each of 0 and 1 triples. |
| 18 | Exact integer contradictions at 2, 3, 4, 5, 6 triples | Gurobi reported infeasible for 381 compressed column orders at each of 0 and 1 triples. |

The numerical part comprises 1,348 orders across these four branches. Each row of the coverage file records which LP sufficed. CPLEX independently re-solved one 17-point LP that required the full closure constraints. [Models, partition coverage and receipts](marked/README.md) · [Independent CPLEX and orbit checks](marked/audit/README.md)

## What universal 151 would require

After 139, it is enough to exclude normalized minima at each remaining odd size through 149. Every smaller ground through fifteen is covered. The prefix calculation supplies the upper endpoint of each ground-size interval. [High-dimensional verification](prefix/README.md) · [Fifteen-point calculation](../fifteen/README.md)

| Possible number of members | Ground sizes requiring further case analysis |
| ---: | --- |
| 139 | 16–19 |
| 141, 143, 145, 147 | 16–20 at each size |
| 149 | 16–21 |

These are at most 30 pairs of ground size and member count. Each pair contains multiple structural cases. In the first one-thread Gurobi pass over 127 prescribed-triple rank LPs through eighteen points for sizes 137–149, 25 were infeasible and have exact positive-multiplier certificates. The other 102 admitted fractional rank counts. The later 137-member computation covers the entire first size. [All initial LP outcomes](rank-screen.tsv) · [Exact certificates](rank-certificates.json.gz) · [Checker](check.py)

At $n=16,m=149$ with no triples, the flat marked-profile model with closure and degree restrictions still has feasible solutions for an antichain, for one two-point star with isolated points, and for two two-point stars with isolated points. These LPs can be reproduced with `python -B marked/profiles.py 16 149 0 --index 226 225 224`. They identify a remaining mathematical constraint to strengthen. The runs do not support a completion-time estimate for the full 151 bound.
