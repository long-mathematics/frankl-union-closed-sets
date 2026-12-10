# The triple-free case on 20 points at 145 members

**The numerical conic check excludes a normalized minimum counterexample with 20 points, 145 members and no three-element member.** Its 22 model inputs cover every stable star order and every possible number of four-element members. The result concerns this size and dimension. The combinatorial counts are exact. The final infeasibility decisions come from floating-point solvers.

## Order coverage

There are 627 integer partitions of 20. For any part of size $s$, the center's maximal omission set has size $20-s$ and contains every family member omitting the center. At least 73 members omit it, since its degree is at most 72. In the normalized triple-free branch every nonempty member has rank at least four. A set on at most seven points can therefore contain at most $1+35+21+7+1=65$ family members. Consequently each part is at most 12. The standard order generator already omits four partitions with a part larger than 17. Within its 623 candidates the argument removes 41 more. [Stable star orders](../../marked/star_orders.py)

| Test | Orders excluded | Orders remaining |
|---|---:|---:|
| Omission-set size, from 627 partitions | 45 | 582 |
| Integral packing of center demands | 321 | 261 |
| Twenty grouped conic models | 259 | 2 |
| Two fixed-order conic models | 2 | 0 |

The packing test uses integer row counts. Every numerical model treats the entire range from zero through 123 four-element members. Here 123 is the residual family size after removing the empty set, the full set, and the twenty maximal omission sets. [Packing criterion](../../sixteen151/structure/packing.md)

The grouped models impose the conditional Gram constraints for the marked members, the rank-four output inequalities, the local five- and six-point output inequalities, and the leaf-cube bounds at ranks four through seven. The two final models also resolve residual membership by its orbit under the automorphisms of the fixed star order. Order 562 has nontrivial part sizes 4, 3, 3 and ten singleton parts. Order 568 has nontrivial part sizes 4, 3, 2 and eleven singleton parts. [Conditional Gram constraints](../../universal143/zero18/conditional-gram.md) · [Leaf-cube bounds](../../sixteen151/structure/leaf_cubes.md) · [Exporter](model.py)

## Verification

Run the first command in this directory to check the order inventory, exact packing test, disjointness of the covered cases and recorded solver statuses. The second also regenerates each CBF via MOSEK Fusion and matches its SHA-256 digest and model dimensions. Neither command reruns a solver. MOSEK returned a primal infeasibility certificate status and matching problem status on 13 inputs, including order 562. COPT returned infeasible on nine inputs, including order 568. The receipts record the solver and limits, including inconclusive attempts preceding a successful solve. [Receipts](runs.json.gz) · [Checker](check.py)

```sh
python3 -B check.py
python3 -B check.py --rebuild
```
