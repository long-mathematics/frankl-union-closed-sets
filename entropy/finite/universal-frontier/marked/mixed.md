# Gram matrices for the residual and marked rows together

At 17 points, 139 members and zero triples, the orbit LP left 12 star orders. MOSEK 12.0.1 returned a primal infeasibility certificate on all 12 using the conic model below. COPT 8.0.7 independently returned infeasible on six of the identical inputs and numerical difficulty on six. Only explicit infeasibility statuses count toward this exclusion. For the all-singleton order an independent pointed model also gives an integer contradiction. [All input hashes and solver verdicts](mixed-17-139-0.json) · [Orbit LP inventory](../size139/README.md) · [Pointed integer checker](../critical-point/check.py)

Fix the star partition. For each rank and harmonic degree, the existing model sums the signed contrast vectors of the residual members of that rank. Now take the corresponding vector sum for the *marked* members of each rank as well. All vectors live in the same inner-product space. Their joint Gram matrix must therefore be positive semidefinite. [Underlying Gram identity](../../rank-entropy/rank.tex)

For a pair of ranks $a,b$, let $g_\ell(a,b,u)$ be the inner product for two subsets whose union has size $u$. The residual–marked entry is $\sum_u W_{abu}g_\ell(a,b,u)$, where the orbit variables give the actual partner counts $W$. For two marked ranks $b,c$, the entry is the integer sum $\sum_{B,C}g_\ell(b,c,|B\cup C|)$ over the known ordered pair of marked rows. Rational elimination on this constant submatrix selects independent marked vectors before exporting the cone. Positive diagonal rescalings improve numerical conditioning. The model also imposes the rank entropy constraint, the capacities of the residual orbits, union closure with marks, closure under adding leaves above an occupied center, and per-point degree bounds. A solver reading CBF can represent a one-dimensional positive semidefinite block as a single nonnegative scalar. [Exporter](mixed_cones.py) · [Orbit constraints](../../fifteen/solver/conic_orbits.py) · [Cone definitions](../../fifteen/solver/conic_build.py)

Run `python3 -B mixed_check.py` here to match every remaining order to its saved verdicts. To rebuild the input for order 291 and re-solve it, run the exporter using MOSEK Fusion, followed by the desired solver in its own Python environment. Each solve uses one solver thread. [Conic solver driver](../../fifteen/solver/conic_solve.py)

```sh
python -B mixed_cones.py example.cbf 17 139 0 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
python -B ../../fifteen/solver/conic_solve.py mosek example.cbf --seconds 20
```


## Testing the 149-member target

For the no-triple, all-coatom order on sixteen points, COPT reports infeasibility at 141, 143, 145, 147 and 149 members. MOSEK independently excludes the first four and reports unknown at 149. This improves the earlier rank and pointed tests on this particular order. At 149 the pointed model with finitely many entropy tangents had a numerical feasible solution. The present calculation enforces the continuous relative-entropy inequality using exponential cones. [Pointed-model comparison](../critical-point/native-runs.json) · [Probe inputs and outcomes](frontier-probes.json)

Neighboring orders show the limit of the method. With one two-point star and fourteen isolated points, COPT reported feasible and MOSEK returned unknown. With two two-point stars and twelve isolated points, both solvers returned feasible. The latter input uses sixteen points, 149 members, zero triples, and the restriction that every nonempty member meets at least three star components. It can be regenerated with the command below. Both solvers also find feasible counts on this order after fixing 24 four-sets and all corresponding rank-product equalities. A feasible vector of aggregate counts leaves open whether a union-closed family realizes it. [Four-set stress test](stress149/README.md) [Three-component argument](../size139/README.md) · [Both solver outcomes](frontier-probes.json)

```sh
python -B mixed_cones.py two-stars.cbf 16 149 0 2 2 1 1 1 1 1 1 1 1 1 1 1 1 --scalar-psd --three-centers
```
