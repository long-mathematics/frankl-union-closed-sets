# Testing four-set counts at 149 members

**The 149-member, zero-triple case with two two-point stars and twelve isolated points is excluded on sixteen points.** This is partition 224. Seven integer certificates cover every possible number of four-sets. A separate numerical calculation fixes two actual four-sets and their union. The experiments below record why the earlier relaxation admitted feasible aggregate counts with exactly 24 four-sets in both MOSEK 12.0.1 and COPT 8.0.7. [Integer certificates](union-counts/README.md) · [Two-anchor exclusion](pair-anchor/README.md) · [Earlier model](../mixed.md) · [Original solver records](runs.json)

Of the 149 rows, one is empty and 17 are marked. The marked ranks are 14 twice, 15 fourteen times, and 16 once. Thus the residual size is 131, and every four-set is residual. Let $q=F_4$. For every residual rank $a$ the count of ordered pairs whose second member is a four-set gives
$$
\sum_u Y_{a,4,u}=q F_a.
$$
In an integer bin $l\le q\le h$ the exporter bounds the left side between $l F_a$ and $h F_a$. At a fixed value this gives an equality for each rank. The test also imposes the three-component condition on every residual member, marked-row incidences, the continuous entropy bound, the full mixed Gram matrices and the rank model's FC restrictions. [Exporter](four_sets.py) · [Three-component argument](../../size139/README.md)

| Four-set count | Numerical result |
| --- | --- |
| 0–19 | Infeasible in both solvers. This covers minimum nonempty size at least five. |
| 20 | Infeasible in both solvers. |
| 21, 22, 23, 25 | MOSEK returned unknown and COPT reported numerical difficulty on the original runs. |
| 24 | Feasible in both solvers on the same CBF input. |
| 26–131 | COPT reported infeasible. MOSEK returned unknown. |

The input for $q=24$ has SHA-256 `7f2f380348217078d623b3a59db44ab24401cc093778399f6c9a2211e3b04adb`. MOSEK's original run stalled. A repeat in primal form with presolve disabled terminated normally with optimal status and primal and dual feasibility. Its reported primal violations were all zero, and the largest reported dual violation was below $4\times10^{-11}$. COPT independently returned optimal on the identical input. The archived records retain the original stalled verdict. [Primal-form replay](solve_primal.py) · [CBF solver driver](../../../fifteen/solver/conic_solve.py)

Run the coverage check with standard Python. To regenerate and re-solve the fixed-count input, run the exporter and the first solver in a MOSEK environment, then the second solver in a COPT environment. The solves use one thread.

```sh
python3 -B check.py
python -B four_sets.py q24.cbf 24 24
python -B solve_primal.py q24.cbf
python -B ../../../fifteen/solver/conic_solve.py copt q24.cbf --seconds 15
```

## Distinguishing one of the 24 four-sets

**A four-set consisting of a complete two-point star and two isolated points remains feasible in both solvers, even after all three excluded four-set types are removed from the family.** With the same exclusions, a four-set consisting of four isolated points remains feasible in MOSEK. COPT reported numerical difficulty for that placement. The model still permits the other 23 four-sets to vary across the two surviving types. [Full solver records](anchor-runs.json) · [Placement checker](check_anchor.py)

| Contents of the distinguished four-set | Multiplicity | Initial outcome |
| --- | ---: | --- |
| Four isolated points | 495 | Feasible in both solvers |
| One star center and three isolated points | 440 | Infeasible in both solvers |
| One complete two-point star and two isolated points | 132 | Feasible in MOSEK |
| Both star centers and two isolated points | 66 | Infeasible in MOSEK |
| One complete star, the other center and one isolated point | 24 | Infeasible in both solvers |

For a specified member $Q$, refine the orbits by the permutations preserving $Q$ and require that it is present. Each selected row $B$ requires $B\cup Q$ to be present. The model counts the exact number $Z_{a,u}$ of residual rows $B$ of rank $a$ with $|B\cup Q|=u$. The full partner count satisfies $Y_{a,4,u}\ge Z_{a,u}$. For $a=4$ both ordered positions of $Q$ count, giving $Y_{4,4,u}\ge 2Z_{4,u}-\mathbf{1}_{u=4}$. The full mixed Gram matrices include the vector for $Q$ and its actual inner products with the residual and marked vectors. No ordinary marked row has size four, so the exporter uses the otherwise zero marked rank-four coordinate for $Z$ after removing its original zero contributions from the base rows. [Anchored exporter](anchor_four.py)

Each initially infeasible anchor placement excludes its entire orbit of four-sets. Requiring the populations of all three excluded orbits to be zero gives the final two tests. The input for the complete-star-and-two-isolated-points case has SHA-256 `e20935005eb853b9458ca3690096d16f20e12690eda532a022a0151d3e3b1503`. MOSEK and COPT both returned optimal on that input. The all-isolated input has SHA-256 `3c1bb5041bf58c86d91820dbe8b3792c9896ac8a685a38e8a86737fbe50201c8`. MOSEK returned optimal in primal form with presolve disabled.

```sh
python3 -B check_anchor.py
python -B anchor_four.py anchored.cbf 49164 --absent 57348 49157 32781
python -B solve_primal.py anchored.cbf
python -B ../../../fifteen/solver/conic_solve.py copt anchored.cbf --seconds 12
```
