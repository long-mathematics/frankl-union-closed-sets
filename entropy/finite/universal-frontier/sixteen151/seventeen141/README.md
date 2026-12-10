# At least 143 members on at most seventeen points

**The 17-point, 141-member case is computer verified across all 293 compressed column orders.** The universal lower bound of 141 excludes smaller sizes, and the sixteen-point bound of 151 excludes 141 members on smaller grounds. An even counterexample at 142 members would still be a counterexample at 141 after deleting an inclusion-minimal member. This gives a lower bound of **143 members on at most seventeen points**. [Sixteen-point result and fixed-size reduction](../README.md) · [Universal frontier](../../README.md)

| Number of triples | Verification at 17 points and 141 members |
| --- | --- |
| 0 | Forty-one orders have an omission mark on at most seven points. With no triples, at most 65 distinct family members fit inside it, whereas at least 71 omit the chosen point. The weighted packing inequality rules out another 130 orders. The full marked-orbit models with the 74 local four-set inequalities exclude the remaining 122. MOSEK 12.0.1 and COPT 8.0.7 both returned explicit infeasibility on 79 inputs. MOSEK alone did so on 42, and COPT alone on one. [Integer packing screen](../structure/packing.md) · [Orbit model](zero.py) · [Solver records](zero.json.gz) |
| 1 | Let $B$ be the maximal member disjoint from the triple $T$. The eight sets $B\cup S$ for $S\subseteq T$ belong to the family. The seven values $8\le\lvert B\rvert\le14$ exhaust the possibilities, independently of the column order. [Cube argument, exact checks and numerical inputs](../one-triple/disjoint-cube/README.md) |
| 2, 3, 4, 5 | A new 488-multiplier certificate excludes two triples. The remaining counts are excluded by exact integer checks, including two transfers from 139 members. Six disjoint triples would need eighteen points. [Proof and checker](multiple/README.md) |

The normalization uses the smaller-ground projection property. Here every projection formed by deleting a column and every subfamily used in that argument has at most sixteen points and at most 141 members. They satisfy Frankl’s conjecture by the sixteen-point result. [Normalization and entropy](../../../rank-entropy/rank.tex)

Run `python3 -B check.py` here to recompute the exact packing exclusions, verify the recorded floating-point infeasibility statuses and replay the triple certificates. Use `python -B check.py --rebuild` with MOSEK Fusion to regenerate the conic inputs and check their SHA-256s. All numerical optimizations used one solver thread. [Combined checker](check.py)
