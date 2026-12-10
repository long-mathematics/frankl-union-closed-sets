# Partial check on 18 points and 145 members

**For a normalized triple-free minimum counterexample with 145 members on 18 points, this check excludes 185 of the 340 eligible compressed column orders. The other 155 remain open in this archive.** Exact weighted packing excludes 167. Three conic inputs exclude 17 more, covering all remaining orders with seven, eight or nine nontrivial stars. Seven further inputs exclude the antichain order, in which all 18 stars are singletons. The conic part uses floating-point infeasibility reports from COPT 8.0.7 or MOSEK 12.0.1. [Integer packing](../../sixteen151/structure/packing.md) · [Records and digests](runs.json.gz) · [Coverage checker](check.py)

Every maximal omission contains at least 73 members, since each point occurs at most 72 times. A seven-point omission could contain at most 65 in the triple-free case. Thus only star partitions with every part of size at most ten need to be considered. All four-sets are among the 125 residual rows left after removing the empty set and the 19 marked rows. [Shared model and rank-product inequalities](../../universal143/next-zero18/README.md)

| Nontrivial stars | Orders surviving packing | Further orders excluded here |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 1–6 | 155 | 0 |
| 7 | 12 | 12 |
| 8 | 4 | 4 |
| 9 | 1 | 1 |

In the antichain order let $q$ be the integer number of four-sets. The closed branches are $0$–$15$, $16$, $17$, $18$, $19$–$22$, $23$–$28$, and $29$–$125$. MOSEK reports primal infeasibility for $q=18$ and $19$–$22$; COPT supplies the other five decisive reports. The same fixed-order relaxation with $16\le q\le18$ has an optimal status from MOSEK, illustrating the effect of fixing the integer count in the rank-pair product inequalities. At the order with two two-point stars and 14 singletons, COPT reports optimal even with $q=18$ fixed. These two archived controls concern feasibility of the conic relaxations. [Exporter](../../universal143/next-zero18/model.py)

Run `python3 -B check.py` to verify the counts, statuses and coverage. With MOSEK Fusion installed, `python -B check.py --rebuild` regenerates the ten exclusion inputs and the two feasible controls and checks all SHA-256 digests.
