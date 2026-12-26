# Intersecting triples force a common Boolean subcube

Research draft for independent review, 12 December 2026

**Claim.** Let $\mathcal F$ be a finite union-closed family in which each point occurs in fewer than half the members. Suppose two distinct triples of $\mathcal F$ intersect. Write $B$ for their union. There exists a member $U$ disjoint from $B$ and a four-element subset $D\subseteq B$ such that
$$
 U\cup A\in\mathcal F \qquad(A\subseteq D).
$$
One may take $U$ to be the union of all members disjoint from $B$. If the two triples meet in one point, at least 20 distinct members have exterior part exactly $U$. When the two triples meet in two points all 16 possible traces occur there.

This claim is independent of the family size and the ground size. It requires no normalization or previous lower bound.

## Proof

For each exterior set $I$ disjoint from $B$, take the fibre
$$
 H_I=\{A\subseteq B:I\cup A\in\mathcal F\}.
$$
A nonempty fibre contains $B$, is union-closed and is stable under adjoining each of the given triples. Call it pure if it contains the empty trace. Put $T_*$ equal to the set of points $i$ for which some pure fibre contains $\{i\}$. The central step is to prove $|T_*|\ge4$.

Number the points from zero and encode a subset by the sum of the corresponding powers of two. Suppose $|T_*|\le3$. Enlarge it to a three-set $T$. Up to permutations preserving the unordered pair of given triples, the following table covers every possibility. The last column counts the nonempty stable union-closed fibres that pass the indicated restriction.

| Triple masks | Mask of $T$ | Weights in point order | Fibres |
|---|---:|---|---:|
| 7, 11 | 7 | 32, 32, 27, 9 | 1,898 |
| 7, 11 | 13 | 1, 1, 1, 1 | 1,864 |
| 7, 28 | 7 | 4, 4, 8, 5, 3 | 652,977 |
| 7, 28 | 11 | 20, 20, 28, 20, 13 | 636,847 |
| 7, 28 | 13 | 9, 7, 16, 11, 5 | 652,362 |

For every row the attached integer calculation checks
$$
 \sum_{A\in H}\left(2\sum_{i\in A}w_i-\sum_{i\in B}w_i\right)\ge0
$$
for every such fibre $H$ whose singleton traces, **if the fibre is pure**, are all in $T$. Impure fibres are unrestricted as to their singletons. An empty fibre contributes zero. The same weights therefore work simultaneously for all exterior sets. Summing over them gives $\sum_{i\in B}w_i(2\deg(i)-|\mathcal F|)\ge0$, contradicting strict failure at every point.

For completeness, the enumeration starts with the full trace included. It takes an undecided trace $A$ and either excludes it or includes it together with its unions with the already included traces and with the given triples. The resulting included collection remains closed. Indeed, unions of old traces are old, two new unions with $A$ combine to another such union, and adjoining a given triple to an old trace gives an old trace. The union of the two triples is the full trace. Any collision with a previous exclusion is impossible for an admissible completion. Thus each admissible nonempty fibre reaches exactly one terminal state. The check also verifies the coverage by permutations directly.

There is now at least one pure fibre. The union $U$ of the exterior sets of all pure fibres belongs to $\mathcal F$ by closure. For each $i\in T_*$ take a pure witness $I$ with $I\cup\{i\}\in\mathcal F$. Union with $U$ shows $U\cup\{i\}\in\mathcal F$, since $I\subseteq U$. Taking further unions produces the asserted cube. On five points, if the omitted fifth point belongs to just one triple, adjoining it via that triple gives four additional traces. If it is the shared point, the two triples give seven additional traces by inclusion-exclusion. This proves the count.

**Scope.** This is a necessary condition on an intersecting pair. It does not exclude the pair. The replay visits 2,216 and 808,154 possible local fibres respectively, independently of how many sets the family has. Run the accompanying file with Python 3.10 or later using `python3 -IB Frankl-pure-singletons.py`. No optimizer is required.
