# Two four-set anchors exclude order 224 at 149 members

The numerical conic tests and an elementary packing argument exclude the entire 16-point, 149-member, zero-triple case with two two-point stars and twelve isolated points. The first tests of this same order produced feasible counts with 24 four-sets, even after one four-set had been fixed. Distinguishing two actual four-sets and their forced union excludes that count. The earlier interval tests exclude counts below 21 and above 25. [Earlier models and interval verdicts](../README.md) · [New inputs and solver verdicts](runs.json.gz)

| Four-set count | Single-anchor types left | Pair types tested | Pair types left | Consequence |
| ---: | ---: | ---: | ---: | --- |
| 21 | 1 | 4 | 0 | At most one four-set |
| 22 | 2 | 12 | 2 | At most eleven four-sets |
| 23 | 2 | 12 | 3 | At most twelve four-sets |
| 24 | 2 | 12 | 0 | At most one four-set |
| 25 | 0 | 0 | 0 | No four-set |

For the 24-four-set case we reuse the five single-anchor runs from the earlier test. Each of the other counts gets its own five single-anchor tests. Only a conclusive numerical infeasibility status removes a type. When a single-anchor type is excluded at a given count, its entire orbit population is set to zero in that count's pair tests. [Previous 24-four-set runs](../anchor-runs.json) · [Coverage checker](check.py)

## The two remaining packing arguments

At 22 and 23 four-sets, the single-anchor tests leave two types. A *pure* four-set lies among the twelve isolated points. The second type consists of a complete two-point star and two isolated points. There are 495 and 132 concrete masks of these types, respectively.

At both counts, any two pure four-sets must meet in at most one point. Each of them uses six unordered pairs of isolated points, and no pair can be used twice. This gives at most $\binom{12}{2}/\binom{4}{2}=11$ pure four-sets. At count 22, both surviving pair types are pure–pure. As there must be at least two four-sets, all four-sets would be pure. At count 23, the one additional surviving pair type consists of disjoint four-sets, one of each type. Two four-sets containing complete stars cannot coexist, so the four-set count is at most $11+1=12$.

## Conic model

Fix distinct four-sets $Q,R$ and require the residual members $H=\{Q,R,Q\cup R\}$. The stabilizer preserves each specified set. Its singleton blocks are classified by membership in neither, one, or both of $Q,R$. Its two-point stars are classified by their complete membership patterns in $Q,R$. The refined populations sum to the original star-orbit populations. Each member has its unions with $H$ and the ordinary marked sets. The model also retains compression and point-frequency bounds. The total number of residual four-sets stays fixed, and the unmarked four-sets remain variables. [Orbit construction](pairs.py) · [CBF exporter](model.py)

Let $H_b$ contain the known members of rank $b$ and let $Z_{abu}$ count ordered partners $(A,B)$ with $A$ residual of rank $a$, $B\in H_b$ and $|A\cup B|=u$. The refined populations determine these counts exactly. The $Y$ counts include pairs with the known member in either position, yielding
$$
Y_{abu}\;\ge\;Z_{abu}+Z_{bau}
 -\bigl|\{(C,D)\in H_a\times H_b: |C\cup D|=u\}\bigr|.
$$
The subtracted term corrects the double count when both members are known. The mixed Gram blocks contain the vector sum for each known rank, including the sum for $Q,R$ and the separate vector for their union. The ordinary marked ranks on this order are 14, 15, and 16. The exporter uses their otherwise empty lower-rank coordinates for the known-row cross products, after substituting the original zero terms in the base inequalities. The original family rank counts continue to include the distinguished residual members.

## Reproduction

Run the checker with standard Python. It generates the five eligible single-anchor types from all physical four-subsets, checks distinct pair-orbit signatures, and sums orbit multiplicities to cover every unordered pair of the surviving single types. At 24 four-sets, the twelve pair classes cover all $\binom{627}{2}=196{,}251$ unordered mask pairs. The checker tests each recorded solver status and the final packing bounds.

```sh
python3 -B check.py
python3 -B pairs.py --absent 32781 49157 57348
```

An independent Rust check visits all 668,746 unordered pairs of the 1,157 eligible concrete masks at each of the five counts. It verifies the packing implication directly on the surviving pairs, including pairs incident to a previously excluded single-anchor type in its coverage total. At counts 22 and 23 it finds 72,765 and 100,485 pairs without an infeasibility verdict. Any collection using only those pairs has at most 11 and 12 members respectively. [Rust coverage checker](concrete.rs) · [Input adapter for the solver records](concrete.py)

```sh
run_dir=$(mktemp -d)
rustc --edition=2021 -O concrete.rs -o "$run_dir/concrete"
python3 -B concrete.py | "$run_dir/concrete"
```

Use the MOSEK Fusion Python environment to rebuild an input, then the corresponding MOSEK or COPT environment to solve it. This example uses two pure four-sets meeting in three isolated points. Its three zero populations were established at count 24 by the single-anchor tests.

```sh
python -B model.py pair.cbf 24 61440 59392 --absent 32781 49157 57348
python -B ../solve_primal.py pair.cbf
python -B ../../../../fifteen/solver/conic_solve.py copt pair.cbf --seconds 8
```

All 60 CBF inputs regenerated byte-for-byte from the recorded mask, count and zero populations. The saved records preserve the input SHA-256 and the numerical verdicts, including unknown, numerical-difficulty and stalled statuses. Each solver used one thread. An exclusion requires COPT infeasible or MOSEK primal-infeasibility solution and problem statuses. The packing step counts pairs of points exactly. [Solver records](runs.json.gz)
