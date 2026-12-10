# One triple at 143, 145 and 147 members

A normalized smallest counterexample on 16 points with exactly one triple cannot have any of these three sizes. The argument combines the isolated-triple restriction with numerical infeasibility of rank and orbit models. [149-member derivation and model](../../sixteen149/one-triple/README.md) · [Saved verdicts](runs.json.gz)

Let $m$ be one of the three sizes and write $T$ for the triple. It meets three different star components, and each of its points is a center. There are $d_0\ge30$ rows disjoint from $T$, counting the empty row. If a center in $T$ had a leaf $y$, each disjoint row $D$ would give two distinct rows $D\cup T$ and $D\cup T\cup\{y\}$. The three frequencies would then sum to at least $m+3d_0$, whereas strict failure bounds their sum by $3(m-1)/2$. This would give $3d_0\le(m-3)/2\le72$. Thus all three points of the triple are isolated. An omission mark contains at least $(m+1)/2\ge72$ family members. A seven-point set can contain at most 66 of them, since there are no singletons or pairs and there is only one triple. Every missing block therefore has size at most eight. Of the 227 partitions of 16 used by the marked model, 89 have at least three isolated components and satisfy this block-size bound. [Disjoint-row bound](../../../fourteen/context/frankl_restrictions.md) · [Star-order normalization](../../../rank-entropy/rank.tex)

For each size, the grouped model has the correct residual mass $m-18$, one triple, and the corresponding incidence caps. Its local constraints count exterior fibers of the unique triple and use exact support profiles on five- and six-point outputs. A marked row missing a nontrivial star contains $T$. Exactly three of the one-point omissions miss a point of $T$. These facts give the exact marked-rank intersection counts involving the triple in every group. The checker independently enumerates those counts and the common marked-rank pair histograms used by the positive-semidefinite blocks. [Group exporter](groups.py) · [Shared grouped model](../../grouped-cones/README.md) · [Output profiles](../../sixteen149/one-triple/output_profiles.py)

For the remaining fixed-order models, residual populations are separated by the permutations preserving $T$, with closure, conditional rank counts and orbit-wise point-frequency bounds. A center occurs in at most $(m-1)/2-16$ residual rows, and a leaf in at most four fewer. Every solve covers all residual four-set counts from zero through $m-18$. [Parameterized fixed-order model](../../sixteen149/one-triple/model.py)

To check the inventory and saved verdicts, run the first command with standard Python. To regenerate every CBF and verify its SHA-256, use the MOSEK Fusion environment for the second. The coverage checker requires explicit infeasibility and partitions the 89 admissible orders exactly once at each size. Numerical, unknown, feasible and ill-posed statuses remain in the archive when encountered but cannot close a branch. [Checker](check.py)

```sh
python3 -B check.py
python -B check.py --rebuild
```
