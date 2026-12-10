# Multiple triples at 141 members on 18–20 points

A normalized minimum counterexample with **141 members on 18, 19 or 20 points could have at most one triple**. The triples are pairwise disjoint at this size, so there are at most six on any of these grounds. The fifteen cases with two through six triples have exact integer contradiction certificates covering every column order. The zero- and one-triple cases have separate requirements. [Triple disjointness](../../../fourteen/context/frankl_restrictions.md) · [Normalization and smaller-projection hypothesis](../../../rank-entropy/rank.tex)

| Points | New certificates | Price lists transferred from earlier sizes | Earlier certificates at 141 |
| ---: | --- | --- | --- |
| 18 | 2 triples (557 prices) | 3 triples from 139, 4 from 137 | 5 and 6 triples |
| 19 | 2 triples (598 prices) | 3 triples from 139 | 4, 5 and 6 triples |
| 20 | 2 triples (642 prices), 3 triples (332 prices) | — | 4, 5 and 6 triples |

For the four new cases, classify each row by the number of specified triples it meets in zero, one, two or three points and its number of points outside their union. Completing any collection of these triples gives another member. The anchored trace inequalities also count the singleton, doubleton and complete traces on one distinguished triple, conditioned on the profile of the others. These are the same dimension-parameterized inequalities as in the earlier 16-point certificates. Gurobi 14.0.0 with one thread selected the four new lists of integer multipliers. [Completion and trace inequalities](../../sixteen149/multiple/README.md) · [New certificates](certificates.json.gz)

The three transferred lists are rebuilt at 141 members with the corresponding ground, residual degree caps and entropy bound. The checker bounds their priced sums by the actual rank and marked-partner counts. For the other eight branches it replays the initial fixed-rank certificates directly. All contradictions use positive integer multipliers and outward-rounded entropy inequalities. [Transfer argument](../../sixteen151/structure/transfer.md) · [19-point source](../../higher-ranks/disjoint139/README.md) · [18-point rank archive](../../rank-certificates.json.gz) · [19–20-point rank archive](../../higher-ranks/certificates.json.gz)

Run `python3 -B check.py` from this directory to verify the full table using the Python standard library. [Checker](check.py)
