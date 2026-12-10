# Rank screen on nineteen through twenty-one points

Of the 85 fixed-size, fixed-triple-count LPs in the higher-dimensional portion of the frontier, 32 have integer contradiction certificates. The other 53 allowed a fractional solution of this relaxation. The subsequent nineteen-point calculations close 139 at every triple count. [Further triple certificates](disjoint139/README.md) · [Final group exclusions](../grouped-cones/README.md) Every surviving ground size admits at least the zero-triple branch in this initial screen. The computations below apply to a normalized minimum, where all triples are disjoint at these sizes. [Fixed-size inequalities](../../rank-extension/README.md) · [Ground-size bounds from prefixes](../prefix/README.md)

| Members | Largest possible triple count in the initial rank screen |
| ---: | --- |
| 139 | 3 on 19 points |
| 141 | 3 on 19 or 20 points |
| 143, 145, 147 | 4 on 19 points, 3 on 20 points |
| 149 | 4 on 19 or 20 points, 3 on 21 points |

The row definitions are dimension-independent in this range. To reuse an entropy tangent from a smaller ground, extend its positive weight vector by repeating the final entry. To reuse a degree-specific Gram test, append zero coefficients for the new ranks. Recompute every inequality on the new ground. The square of a real linear combination of Gram vectors stays nonnegative for each such direction. The output masses and entropy constants all use the new parameters. Gurobi 14.0.0 used one thread to select the inequalities and their multipliers. The integer checker evaluates the resulting contradictions without a solver.

Run `python3 -B ../check.py --higher` from this directory. It reconstructs the expected cases, matches each infeasible LP to its exact certificate, and checks the weighted sum with integer arithmetic. [All 85 outcomes](screen.tsv) · [Integer multipliers](certificates.json.gz)
