# Four-set placements in the triple-free 149-member case

For a normalized minimum counterexample on 16 points with 149 members and no triples, the numerical exclusions here cover all four-set counts for all 17 star orders with indices 208 through 223 and 225. They include the order with a single dimer and fourteen isolated points, for which the earlier mixed Gram and entropy model admitted fractional counts. The neighboring order with two dimers has a separate integer proof. [Earlier numerical results](../../marked/mixed.md) · [Two-dimer integer certificates](../../marked/stress149/union-counts/README.md)

Let $q$ be the number of four-sets. There are 131 residual sets after removing the empty set and the 17 marked sets. Each order considered here has all marks larger than seven, so every four-set is residual and $0\le q\le131$. At a fixed value of $q$, each residual rank $a$ satisfies $\sum_u Y_{a,4,u}=qF_a$. For an interval, substitute its two endpoints to bound this sum. Use the marked incidences, entropy, Gram matrices and the local inequalities for unions of four-sets in each model. [Four-set count and local inequalities](../local.py) · [Marked incidences](../../marked/README.md)

A distinguished four-set $Q$ permits a finer calculation. Enumerate orbits under the permutations of the star order that preserve $Q$. Force $Q$ to be present, and force union with $Q$, union with each mark, and all partners required by stable compression. Sum the refined populations to obtain the ordinary orbit counts. For each residual rank $a$, the refined populations determine the number $Z_{a,u}$ of rows $B$ with $|Q\cup B|=u$. Add the known vector for $Q$ to each Gram matrix using these actual cross terms. Impose $Y_{a,4,u}\ge Z_{a,u}$, sharpened at $a=4$ to $Y_{4,4,u}\ge2Z_{4,u}-\mathbf1_{u=4}$ because pairs can put the anchor in either position. The degree caps apply separately to the centers, inside leaves and outside leaves of every class of stars preserving $Q$. [Model exporter](model.py) · [Original four-set anchor construction](../../marked/stress149/anchor_four.py)

If a placement is infeasible throughout a count interval, every four-set of that orbit is absent throughout the interval. A later run may use that omission only after the earlier result applies. In order 225, the remaining counts after the unanchored runs were 21 and 23. At 21 the initial anchored exclusions allowed only four isolated points. At 23 they allowed only a complete dimer and two isolated points. Imposing the excluded orbit counts as zeros then ruled out both cases. The checker enforces these dependencies separately at each integer $q$, enumerates the physical four-subsets to verify the placement inventory, and requires infeasibility from COPT or a primal-infeasibility certificate status from MOSEK for every exclusion. The receipts are floating-point solver results. [Coverage checker](check.py) · [Solver records and input hashes](runs.json.gz)

Run the first command to check the coverage inventory. The second requires MOSEK Fusion and also rebuilds every CBF input to verify its SHA-256. The last command exports the unrestricted one-dimer count-21 input without a specified anchor.

```sh
python3 -B check.py
python -B check.py --rebuild
python -B model.py one-dimer.cbf 225 21 21
```
