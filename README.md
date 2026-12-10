# Frankl’s union-closed sets conjecture

A finite family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether, provided the union is nonempty, some element belongs to at least half the members.

Write $m$ for the number of distinct sets and $p$ for the largest fraction of sets containing any one element. Write $n$ for the number of distinct nonzero incidence columns. Elements that always occur together count once. This identification preserves union closure, $m$ and $p$.

**The unrestricted conjecture remains open in this work.** The following proof drafts and verification programs are available for independent review.

## Results

| Question | Conclusion in the drafts | Proof and dependencies |
| --- | --- | --- |
| How dense can a counterexample be? | $m<(17/48)2^n$ | [Density manuscript](density/frankl_density.pdf) and [proof guide](density/README.md). Uses Karpas and Ellis–Leader. |
| How sparse can it be? | $m>5.26931742202774\ldots\,n$ | [Exact coefficient](sparse/Slim.md) and [endpoint checks](sparse/endpoint/README.md). The unbounded range uses the Bhattacharjee–Bhattacharya scalar certificate. |
| How many sets are necessary? | $m\ge95$ using the twelve-element theorem, or $m\ge109$ using the reported fourteen-element theorem | [Sparse manuscript](sparse/frankl_sparse.pdf) and [finite replay instructions](sparse/README.md). These exclusions use a separate integer search. |
| When can we exceed two fifths? | $p>0.4001$ for $m\le30\,000$ | [Entropy and rank proof](sparse/frequency/README.md) and [rational check](sparse/frequency/check.py). Uses Chase–Lovett and has no ground-set constraint. |
| What happens on fifteen elements? | If every nonempty set has size at least six, a counterexample needs six-sets meeting in five, with no common endpoint for all such pairs. | [Fiber argument](sparse/Fibers15.md) and [six-point enumeration](sparse/fibers15.py). The general fifteen-element case is unresolved here. |

The sparse and dense results give a necessary interval for any counterexample. In the sparse argument the exact coefficient is $R_*=1+1/(1-2C_*)$, where $C_*$ is the endpoint of the Liu–Jiang scalar inequalities. The [independent-input proof](sparse/Boundary.md) gives the smaller coefficient $3+\sqrt5$ without the coupled scalar certificate. The [finite rank correction](sparse/endpoint/README.md) improves the endpoint frequency estimate by a term of order $1/\log m$.

## Height and computation

[Coordinate deletion at bounded height](sparse/height.md) relates Tian’s strict-majority formulation to the size bounds. In a smallest counterexample, let $r_i$ count pairs differing only at coordinate $i$. After removing the full set and the largest sets omitting each coordinate, at least $\lfloor r_i/2\rfloor$ pairs remain in that direction, and $r_i\ge3$. The [mixed-integer model](sparse/milp/README.md) includes both conditions in its minimality mode. An optional height bound counts nonempty members of a strict chain.

To run the short checks from the repository root, use Bash, Python 3.10 or later and GCC with C++17 and signed 128-bit integers.

```bash
bash sparse/check.sh
python3 density/verify_density.py
```

The short run covers the linear bounds, rational estimates, fiber enumeration, model tests and a check of the archived search records. It repeats one part of the size search. The [full size replay](sparse/README.md), [density enumerations](density/README.md) and [external interval checks](sparse/endpoint/README.md) have separate instructions. Commercial optimization software is optional.

## Related work in this repository

- [Determinants and uniform union roots](density/README.md) develops an alternative formulation through Möbius inversion and the distribution of a union.
- [Bounds above two fifths](above-two-fifths/README.md), [tensor consistency and capacity](tensor/README.md), and [inverse moments and marginal repair](inverse-moments/README.md) investigate the unrestricted frequency problem. The 30,000-member result above addresses its finite version.
- [November manuscripts and certificates](november-2026/README.md) cover earlier structural reductions and the 55-member search.
- [October sources and verification code](research/2026-10/README.md) cover exact coupling and Bellman inequalities.
