# Grouping star partitions by their marked rank counts

At 16 points and 139 members, Gurobi ruled out all 227 normalized star partitions with one triple in 41 LP calls and with three triples in seven calls. With zero triples the same test left six partitions. With two triples it left five. For comparison, at 16 points and 149 members with no triples, 184 of 227 partitions survived. This tree tests feasibility of projected counts only. A surviving partition still has to satisfy the marked-orbit and closure constraints. [Flat marked-orbit model](README.md)

## Node inequalities

A normalized column order is a partition of the points into stars. A star of size $s$ contributes one marked omission of rank $n-s$ and $s-1$ omissions of rank $n-1$. The full set is also marked. This determines each marked rank count $S_b$ from the partition. Let $F_a$ count residual members of rank $a$ and $W_{abu}$ count ordered pairs of a residual member of rank $a$ and a marked member of rank $b$ whose union has rank $u$. [Normalization and equation (1)](../../rank-entropy/rank.tex)

For a group of partitions compute $l_b$ and $h_b$, the minimum and maximum $S_b$ in the group. Counting pairs gives the exact relation $\sum_u W_{abu}=F_a S_b$. The group therefore satisfies

$$
 l_b\le S_b\le h_b,\qquad l_bF_a\le \sum_u W_{abu}\le h_bF_a .
$$

For $b<n-1$ the corresponding omitted blocks are disjoint nontrivial stars, so $\sum_{b=3}^{n-2}(n-b)S_b\le n$. Multiplication by $F_a$ gives another valid linear row $\sum_{b=3}^{n-2}(n-b)\sum_u W_{abu}\le nF_a$.

The program reuses a single Gurobi LP and changes the marked bounds and coefficients as it visits nodes. Infeasibility excludes every descendant. At a feasible internal node it chooses a marked count $S_b$ and splits at an integer threshold. A timeout or unresolved numerical status preserves all indices at that node. The initial model includes the fixed-size rank rows and the archived Gram and entropy directions for that dimension. The runner is scoped to odd sizes 135–155 and 15–18 points, where those inputs and the disjoint-triple reductions are used. [Tree runner](tree.py) · [Rank inputs](../../rank-extension/check.py)

## Residual degree bounds by star size

The optional flag `--star-degrees` adds two aggregate inequalities for every $b=n-s$ with $s\ge2$. Set $k=(m-1)/2-n$. If a residual row meets a given star in $j>0$ points, it contains the center and exactly $j-1$ leaves there. Its union with the corresponding marked omission has rank $u=b+j$. Summing the residual frequency bound $k$ for each center of size-$s$ stars and $k-4$ for each leaf gives

$$
 \sum_{a,u>b} W_{abu}\le kS_b,\qquad
 \sum_{a,u>b}(u-b-1)W_{abu}\le (s-1)(k-4)S_b .
$$

These inequalities hold before a star shape is fixed. The flag was used in the 139-member tree runs on 17 and 18 points. The 16-point runs and the 137-member comparisons use the basic node inequalities.

## Inventory and reproduction

Each recorded node has a path and the number of partitions reaching it. An internal node gives its marked count and split threshold. Status 2 is an optimal zero-objective LP and status 3 is an infeasible LP. The independent coverage checker reconstructs each partition and each split, then checks the leaf indices reported by the run. This verifies the case inventory. The saved infeasibility statuses are numerical Gurobi verdicts. [Node records and surviving indices](tree-runs.json.gz) · [Coverage checker](tree_replay.py)

~~~sh
python3 -B tree_replay.py
taskset -c 1 python -B tree.py 16 139 0 1 2 3 --out tree16.jsonl
taskset -c 1 python -B tree.py 17 139 0 1 2 3 4 --star-degrees --out tree17.jsonl
taskset -c 1 python -B tree.py 18 139 0 1 2 3 --star-degrees --out tree18.jsonl
~~~

Gurobi 14.0.0 ran on one logical CPU with one solver thread for these comparisons. The 137-member runs on 17 and 18 points retained respectively nine and five shapes at zero triples, and two and three shapes at one triple. Every one of those shapes was already rejected in the full marked-orbit runs. [137-member results](../size137/README.md)

| Size 139 | Partitions left with zero triples | One | Two | Three | Four |
| --- | ---: | ---: | ---: | ---: | ---: |
| 16 points | 6 | 0 | 5 | 0 | Initial rank LP infeasible |
| 17 points | 82 | 80 | 58 | 23 | 0 |
| 18 points | 118 | 135 | 122 | 60 | Initial rank LP infeasible |

The 16-point survivor indices at zero triples are 215, 216, 223, 224, 225 and 226. At two triples they are 211, 212, 213, 220 and 221. The exact lists for every other entry are in the node record. At 17 points and four triples the root LP alone ruled out all 293 orders in 0.753 seconds. The count-to-order test leaves open many zero-triple cases on 17 and 18 points. [Initial rank LP statuses](../rank-screen.tsv)

## Comparison with a flat traversal

Using the same row set and one solver thread, fixing every partition separately at $(n,m,J)=(16,139,3)$ took 44.574 seconds for 227 LPs. The tree took 0.879 seconds for seven LPs, a 50.7-fold elapsed-time speedup. Both traversals excluded every partition. Times include building the model and traversing the selected partitions.

At $(17,137,0)$ the tree used 95 LPs and 7.509 seconds. Its flat counterpart used 293 LPs and 57.974 seconds, a 7.72-fold elapsed-time speedup with the same nine survivors. At $(16,149,0)$ both traversals retained 184 shapes. There the tree used 439 LPs and 16.063 seconds, compared with 227 LPs and 6.074 seconds flat. The extra internal tests cost 2.64 times the flat runtime on that branch.
