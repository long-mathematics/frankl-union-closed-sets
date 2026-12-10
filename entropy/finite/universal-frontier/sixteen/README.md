# At least 141 members on at most sixteen points

Suppose a counterexample on at most sixteen distinct nonzero incidence columns has the least number of members, and among those has the smallest ground size. Normalization makes the member count odd. The preceding universal result gives at least 139 members and the fifteen-point result gives 153. It therefore suffices to exclude 139 members on sixteen points. Every two triples are disjoint at this size, and there can be at most five. [Normalization](../../README.md) · [Triple overlap bound](../../fourteen/context/frankl_restrictions.md)

| Number of triples | Exclusion at 139 members |
| --- | --- |
| 4 or 5 | Two integer rank certificates exclude every star partition. |
| 1 or 3 | Gurobi excludes all 227 star partitions, in 41 or 7 grouped LP calls respectively. |
| 2 | Five partitions survive the group bounds. Each is infeasible once the exact marked-orbit incidences are imposed. |
| 0 | Six partitions survive the group bounds. Five are infeasible in the marked-orbit LP with closure and degree bounds. The last partition contains sixteen singleton stars and thus all sixteen coatoms. Splitting at a most frequent point yields an integer contradiction. |

In the last case, the split records the size of a residual set and whether it contains a chosen point of maximum frequency. Positive semidefiniteness of the resulting Gram matrices keeps the pair counts for the two classes consistent on the other fifteen points. A weighted sum of 815 inequalities gives a strict contradiction. [Pointed certificate and checker](../critical-point/check.py) · [Group LPs and benchmark](../marked/tree.md) · [Orbit solver](../marked/profiles.py)

Run `python3 -B check.py` here. It checks the rank contradictions, traverses the saved group outcomes, matches every remaining partition to a recorded Gurobi verdict, and replays the pointed certificate with integer arithmetic. For fresh Gurobi solves, use the tree and orbit commands with the inputs recorded here. The group and orbit infeasibility verdicts are numerical. [Order-specific results](orders.json) · [Coverage checker](check.py)
