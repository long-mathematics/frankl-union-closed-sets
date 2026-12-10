# At least 143 members on at most sixteen points

The subsequent checks through 149 raise the computer-verified bound on at most sixteen points to **151 members**. [Updated theorem](../../sixteen151/README.md)

After the universal 141-member bound and the fifteen-point 153-member bound, a minimum on at most sixteen points could attain 141 only on sixteen points. Disjointness limits the number of triples to five. All six possible counts are excluded. [Previous universal coverage](../../README.md) · [Fifteen-point bound](../../../fifteen/README.md)

For zero, one and two triples, the marked Gram and entropy group models cover all 227 admissible orders at each count. The models use orbit capacities and conditional intersection bounds throughout. They initially group by the number of nontrivial stars. Groups without a decisive verdict are split by their ordered index lists. The coverage checker requires an explicit infeasibility verdict for every successful group and tests that these groups partition all 227 orders at each triple count. Each stored run contains the indices, input digest and both numerical verdicts. [Group method and fixed Gram argument](../README.md) · [Numerical records](runs.json.gz)

With three and four triples, Gurobi gave integer contradictions using the disjoint-triple orbit model, with 480 and 534 positive multipliers respectively. The previous rank calculation covers five triples. Run `python3 -B check.py` here for the complete inventory and integer checks. Use `python -B check.py --rebuild` with MOSEK Fusion to regenerate all 35 CBF inputs and compare the stored hashes. [New integer multipliers](disjoint.json.gz) · [Previous rank certificates](../../rank-certificates.json.gz)
