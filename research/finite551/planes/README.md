# Cutting the fifteen-point interval down to 1,099

Computer-assisted research note for independent review, 23 December 2026.

Assume the normalization, structural restrictions and earlier upper bound of [the intermediate-set calculation](../middle/README.md). In particular the minimum is taken **among counterexamples with at most fifteen points**. It has fifteen points, at most three triples, pairwise disjoint if there are three, and odd size at most 1,149. We retain the inherited constraints including at least twelve coatoms and at most 68 four-sets. This note does not establish those reductions or an upper bound for counterexamples in general.

Restrict the same moment relaxation to $1081\le m\le1149$. The [integer replay](replay.py) proves $m<1101$. Consequently **25 additional odd sizes** from 1,101 through 1,149 are excluded. Below 1,081 no calculation is needed for the stated ceiling. The argument leaves open whether a counterexample exists at any size in the remaining range.

## Reusing directions

The previous calculation supplied directions for the positive semidefinite constraints. We reused each direction $v$ for a matrix $G_j(x)$ as a linear inequality $-v^T G_j(x)v\le0$. We maximized the size over this linear relaxation, added directions from negative eigenvalues at a trial solution, and repeated with narrower size intervals. The final linear optimization in Gurobi took about 232 seconds on eight threads, excluding assembly. This is a discovery time for one run. The earlier trial points and floating-point accuracy play no role in checking the proof.

## Exact bound

Each nonconstant coordinate is a probability in $[0,1]$. The empty tuple denotes one. The objective is
$$
 m(x)=2+\sum_{a=3}^{14}\binom{15}{a}x_{(a)},
$$
since the empty set and full set are present and singletons and pairs are absent. The verifier generates the linear rows $a_i(x)\le0$ and Gram blocks of the preceding calculation with the new endpoints. It checks nonnegative integer multipliers $w_i$ and integer vectors of the appropriate dimensions. Put $u=10^{26}$. Expand
$$
 c+\sum_k z_k x_k =
 \sum_i w_i a_i(x)-\sum_j\sum_{v\in D_j}v^T G_j(x)v - u m(x).
$$
The right side is at most $-u m(x)$, while the left side is at least $c-\sum_{z_k<0}|z_k|$. Thus the [recorded numerator](replay.txt) divided by $u$ is an upper bound on $m(x)$. It is less than 1,100.025. The comparison with 1,101 uses only integers.

Run from this directory with Python 3.10 or newer. The verifier checks the pinned sibling directory before importing its generators. The mathematical validity of the inherited inequalities and the separate earlier reductions still require review.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
```
