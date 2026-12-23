# Predecessor classes and the six triple patterns on fifteen points

Computer-assisted research note for independent review, 23 December 2026.

**Conditional result.** Assume the [previous reductions and ceiling of 1,099](../planes/README.md) for a normalized size minimum among counterexamples on at most fifteen points. The calculation below excludes **1,087 through 1,099** in this model and leaves a ceiling of **1,085**. Together with the [579 lower bound](../six/README.md), this leaves 254 odd sizes. The upper bound applies only to this restricted minimum. This certificate does not prove the earlier reductions or settle the fifteen-point problem.

We keep the [intermediate-set relaxation](../middle/README.md), now with $1001\le m\le1099$. In particular, assume the empty set, the full set, no singletons or pairs, at most three triples which are disjoint if there are three, at most 68 four-sets and at least twelve coatoms. Write $N_b$ for rank counts and $c(b,k)$ for the inherited rank caps on $k$ points. We use the earlier deficit inequality
$$
 165-10N_{14}+\sum_b (2b-15)N_b\le0.
$$
Indeed each point contributes at least one unit of deficit by oddness. Each missing coatom corresponds to a center with a distinct chosen leaf of degree at least five below that of its center, by the inherited stability and edge hypotheses.

## Rows classified by predecessor count

For a uniform $a$-set $C$, $4\le a\le14$, let $E$ be the event that $C$ is present and exactly $t$ of its immediate predecessors are present. Write $H=\Pr(E)$, and let $d$ count present one-point extensions of $C$. For uniform $B$ with $h$ points in $C$ and $j$ outside put
$$
 P(j,h)=\Pr(E,\ B\in\mathcal F).
$$
These are the existing variables in `bridge.py` indexed by 321. Index 310 gives $\Pr(E,d=i)$ for each $i$. Known memberships are substituted. The counts of predecessors and extensions give $aP(0,a-1)=tH$ and $(15-a)P(1,a)=\mathbb E[\mathbf1_E d]$. All subsets of the $d$ additions give present extensions, proving $\binom{15-a}{j}P(j,a)\ge\mathbb E[\mathbf1_E\binom dj]$. The rank caps, coatom minimum and deficit inequality can all be averaged on $E$ by counting the $\binom ah\binom{15-a}j$ choices for $B$.

Fix the exterior part of $B$ and let $n_h$ count the traces of rank $h$ in $C$. On $E$ their family is union-closed and, whenever occupied, contains $C$. This gives $P(j,h)\le P(j,a)$. The [trace enumeration](traces.py) checks each supplied inequality for $a=4,5$ on every feasible rank vector. Starting with the full trace, visit nonempty masks in descending numeric order. Any required union different from the mask being inserted must have already been included. The empty trace has coefficient zero and its presence is immaterial. For larger $a$, among the $h$-subsets of any $(h+1)$-set at most one can be present unless the larger set is present. Thus
$$
 (h+1)P(j,h)\le hP(j,h+1)+P(j,a).
$$
The same argument on the exterior, with the interior fixed, gives the analogous inequality with $j$ in place of $h$ and $H$ in place of the occupancy bound.

Let $D=\{i\in C:C-i\in\mathcal F\}$ and let $z$ count those $i\in D$ for which $C-i$ also occurs as a trace on the fixed exterior. Every occupied trace contains the other $t-z$ positions of $D$, by joining with $C-i$. Consequently, if $n_h>0$ then $n_{a-1}\ge z\ge t-h$. Also
$$
 n_h\le\binom{a-t+z}{a-h}.
$$
The right side is a convex sequence in $z$ by Pascal's identity. Apply the chord between zero and $t$ for $t>0$, then use $z\le n_{a-1}$. Allowing empty fibres gives
$$
 t n_h\le t\binom{a-t}{a-h} n_a+
 \left(\binom ah-\binom{a-t}{a-h}\right)n_{a-1}.
$$
Averaging these two estimates yields the last two groups in `facts` in [flagged.py](flagged.py).

## One relaxation for all six triple layers

[shapes.py](shapes.py) uses probabilities for the intersection of a specified layer type with membership of a given row after relabelling that layer into its canonical position. They need no conditional division. For zero to three disjoint triples use the triples as blocks and put the unused points in a final block. For an intersecting pair use its intersection, its two differences and the unused points. Block sizes distinguish the two intersection sizes. Average uniformly within the blocks and over exchanges of the disjoint triples or of the two differences. Each orbit probability is shared by all its block-count vectors. The loop still counts each vector with its own product of binomial coefficients.

Within each type impose known memberships and closure under adjoining any triple. For a host of size $a$, at most one immediate predecessor is present if the host is absent. Its contained $b$-rows are bounded by $c(b,a)$ if present and $c(b,a-1)$ otherwise, since their union in an absent host is proper. For one disjoint triple on each fixed exterior use $n_1\le n_2+n_3$ and $2n_1\le n_2+3n_3$ on its trace. These are checked by the three-point enumeration. Finally apply the size, coatom, deficit and four-set bounds within each type, and sum the degree bounds separately in each block.

After adding the six types, recover the original expected rank counts and every expected number of ordered pairs of a triple and a row of given rank and intersection. This couples the six systems to the original model. If a row misses just one point of some triple, that point can be adjoined. The number of **distinct** such points lower-bounds its extension count. The final inequalities compare the two corresponding tail counts at each rank. A shared missing point is counted once.

## Integer certificate

The [replay](replay.py) uses 414,282 linear rows, 7,874 Gram blocks and the same integer bound as the [preceding calculation](../planes/README.md#exact-bound). The [numerator](replay.txt) gives $m<1085.526$ after division by $10^{26}$. Oddness gives the asserted ceiling. Discovery used Gurobi on seven threads with additional directions from earlier trial points. The final barrier solve took 225 seconds. The replay uses only the Python standard library.

The [separate count test](test_counts.py) constructs one family for each layer. They are not counterexamples. The test compares the complete multiset of positive residuals from the new rows with those predicted by the actual degrees and total deficit, averaging degrees over interchangeable blocks. It exercises the indexing and signs without assuming the example families satisfy the degree bounds.

Run here with Python 3.10 or newer and assertions enabled.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
python3 -IB test_counts.py | diff -u tests.txt -
```
