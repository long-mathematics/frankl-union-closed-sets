# Nineteen points at 139 members

A normalized minimum with 139 members on nineteen points cannot have zero or one triple. These are the last two possible triple counts at this size. Combined with the other dimensions and the odd-size normalization, the universal counterexample bound becomes **141 members**. [All dimensions](../README.md) · [Two or three triples](../higher-ranks/disjoint139/README.md) · [Four through six triples](../higher-ranks/README.md)

| Triples | Admissible star orders | After grouped Gurobi LPs | Successful conic groups | Remaining |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 486 | 286 | 11 | 0 |
| 1 | 486 | 258 | 10 | 0 |

The Gurobi tree uses the per-star degree bounds and the fact that every nonempty member meets at least three component centers. A residual member of rank $a$ contains at most $a-3$ leaves. For an omitted nontrivial star, $u-b-1$ counts the selected leaves when the residual member meets the star and its union with the corresponding rank-$b$ mark has size $u>b$. Summing gives the linear row used in the tree. A triple consists of three centers, and disjoint triples occupy disjoint centers. Every admissible shape has at least four centers, since its nonempty maximal member avoiding any one center misses that entire star. [Three-center injection](../size139/README.md) · [Rank tree](../marked/tree.py)

## Sharing a conic model across star orders

For each candidate order $i$ let $C_{ib}$ be its number of marked sets of rank $b$. Introduce a nonnegative weight $w_i$ and nonnegative conditional rank counts $h_{ia}$. In a real family one weight is one and all others vanish. The actual order has $h_{ia}=F_a$. Relaxing the weights preserves every such assignment. With $L=m-n-2$ the linear equations include

$$
\sum_i w_i=1,\quad \sum_a h_{ia}=Lw_i,\quad
F_a=\sum_i h_{ia},\quad S_b=\sum_i C_{ib}w_i,\quad
\sum_u W_{abu}=\sum_i C_{ib}h_{ia}.
$$

These equations share one residual pair table and one entropy constraint across the full group. When the marked counts of ranks $b,c$ are constant throughout the group, the numbers of their marked pairs at every union rank are also constant. The complement of each mark is empty, a complete nontrivial star, or a singleton. Distinct nontrivial stars are disjoint. A nontrivial star of size $s$ contains exactly $s-1$ singleton omissions, one for each leaf. Equal marked rows and the top row have fixed incidences. These facts determine each union histogram from the rank counts. We can therefore use the marked Gram vectors at all common ranks in a single PSD test. The checker also enumerates the ordered pairs of marks independently for every saved group. [Construction of the mixed Gram matrices](../marked/mixed.md)

For four groups, sharper inequalities use all admissible orbit representatives of a given rank and order. A representative $A$ and a mark $M$ satisfy $|A\cup M|=|M|+|A\cap(U\setminus M)|$. For every threshold $e$, count the rank-$b$ marks whose missing blocks contain at least $e$ points of $A$. The population in a full family lies between the minimum and maximum over representatives, multiplied by $h_{ia}$ and summed over the orders. The number of available masks also bounds $h_{ia}$ by that rank's orbit capacity times $w_i$. These calculations discard residual masks that meet fewer than three centers. The last group with 72 orders was split into two disjoint groups of 36, both infeasible. [Exporter](export.py)

## Reproduction

Gurobi 14.0.0, MOSEK 12.0.1 and COPT 8.0.7 each used one solver thread. MOSEK and COPT read identical CBF inputs for each of 26 paired runs, including unsuccessful parents. A branch closes only with an explicit COPT infeasibility verdict or a MOSEK primal-infeasibility certificate status. Unknown, numerical and ill-posedness statuses contribute no exclusions. The original depth-five prefix attempt at nineteen points reached its 660-second wall-clock limit and supplies no 139-member exclusion there. [Tree records](trees.json.gz) · [Group indices, hashes, model sizes and solver verdicts](runs.json.gz)

Run `python3 -B check.py` here for the coverage and histogram checks. In the MOSEK Fusion environment, `python -B check.py --rebuild` also rebuilds all 26 inputs and compares SHA-256 digests. To regenerate an individual input, run the exporter in the MOSEK Fusion environment with the triples, full list of indices and envelope flag from its record. For example, the unique all-singleton order has index 485.

```sh
python -B ../marked/tree.py 19 139 0 1 --star-degrees --three-centers
python -B export.py example.cbf 19 139 0 485
python -B ../../fifteen/solver/conic_solve.py mosek example.cbf --seconds 25
```
