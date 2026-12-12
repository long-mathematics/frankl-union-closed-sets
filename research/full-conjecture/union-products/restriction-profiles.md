# Which log sizes of restrictions can occur?

Research draft for independent review · 11 December 2026 · [Rank bound](support-rank.md) · [Sharp fractional bound](restriction-packing.md) · [Exact checks](support_checks.txt)

Fix $b\ge1$ labelled blocks. Each block is nonempty, and their sizes may vary. For a family $F$ on these blocks containing the empty member and at least one other member, define
$$
 F[S]=\{X\in F:X\text{ meets no block outside }S\},
 \qquad h_F(S)=\frac{\log_2|F[S]|}{\log_2|F|}
 \quad(S\subseteq[b]).
$$
These are restrictions obtained by keeping entire rows. A [projection](equivalence.md#4-an-equivalent-condition-on-the-projections-of-one-family) instead erases points and identifies equal traces.

**Theorem.** The closure of the set of vectors $h_F$ for union-closed $F$ is the polytope described below. Every vector in the polytope is a limit along such families with log size tending to infinity, with a number of points at most linear in that log size for fixed $b$.

Set $h(\varnothing)=0,\ h([b])=1$. Introduce nonnegative weights $w_{S,i}$, zero when $i\notin S$, with $\sum_i w_{S,i}=h(S)$. For any collection $\mathcal D$ of distinct nonempty subsets of $[b]$, put
$$
 P(\mathcal D)=\sum_{S\in\mathcal D}
  \sum_{\substack{i\in S\\ i\notin T\text{ for all }T\in\mathcal D\setminus\{S\}}}w_{S,i}.
$$
Require exactly the following additional inequalities,
$$
 \boxed{\quad P(\mathcal D)\le h(V)
 \qquad\left(\bigcup_{S\in\mathcal D}S\subseteq V\subseteq[b]\right).\quad} \tag{1}
$$
Thus only the blocks private to a single selected subset contribute to the left side. The single-subset inequalities already give monotonicity of $h$. In particular all entries and all weights are bounded by one, so projecting the finite system onto $h$ gives a closed polytope.

## 1. Necessity

For each $S$ take the uniform distribution on $F[S]$. Let $w_{S,i}$ be the conditional entropy in bits charged to block $i$ in a fixed reading order, divided by $\log_2|F|$. By the chain rule the charges sum to $h_F(S)$. For any set of positions, their charges sum to at most the normalized log number of distinct projections on them, as in the [rank bound](support-rank.md#1-a-general-interaction-inequality).

For each $S\in\mathcal D$ select an arbitrary trace on the blocks private to $S$, and take any row of $F[S]$ realizing that trace. The union of these rows lies in $F[V]$ and recovers every chosen trace. Thus $|F[V]|$ is at least the product of the projection counts. Taking logs proves (1) with the same weights for all collections.

## 2. Sufficiency in the limit

Given any feasible weights, take a positive integer $M$. In each block $i$ place one fixed point and mutually disjoint groups $B_{S,i}$ of
$$
 \lfloor M w_{S,i}\rfloor
$$
points for each $S$ containing $i$. All the groups avoid the fixed point. Denote the entire block by $B_i$. For every nonempty $S$ take a family $A_S$ using only the blocks in $S$. Inside each such block use
$$
 B_i\setminus Z_{S,i},\qquad Z_{S,i}\subseteq B_{S,i}
$$
with all choices independent. Every row meets precisely $S$, and $A_S$ is union-closed.

Let $F_M$ consist of the empty set and all unions obtained by choosing at most one row from each $A_S$. It is union-closed, since multiple choices from the same $A_S$ can be merged into one. For a fixed collection $\mathcal D$ of the chosen labels, a block covered twice is necessarily full because the two groups of optional omissions are disjoint. The number of distinct outputs from that collection is exactly
$$
 2^{\sum_{S\in\mathcal D}\sum_{i\text{ private to }S}\lfloor M w_{S,i}\rfloor}.
$$
It follows that for $C=2^b-1$ and every $V$,
$$
 M h(V)-b\le\log_2|F_M[V]|\le M h(V)+C .
$$
For the lower bound use $A_V$ if $V\ne\varnothing$. For the upper bound each contributing collection uses only labels inside $V$ and gives at most $2^{M h(V)}$ outputs by (1). There are at most $2^C$ collections, including the empty one. The number of points is at most $b+MC$. Applying the two-sided bound at $V=[b]$ and normalizing proves convergence.

The construction even works with only a specified collection of labels, if one seeks a lower bound from each of those labels and controls the total by the private sums. This version gives the [sharp examples for fractional packing](restriction-packing.md).

## 3. What this decides

Every homogeneous linear inequality in the log restriction sizes on these fixed blocks holds universally if and only if it holds throughout the displayed polytope. The same is true for any closed condition on the normalized vector. Indeed necessity applies to every actual family, and a strict violation in the polytope persists for large enough $M$.

This leaves out individual frequencies, bounded block sizes, and strict inequalities which can vanish in a limit. The fixed points in the construction ensure that block supports are exact. They need not model the frequencies of a candidate counterexample to Frankl. The theorem describes precisely what can be inferred using the stated restriction sizes alone with unbounded blocks.

The [checker](check_support.py) tests the counting construction, including multiple choices that fill a shared block. Run `python3 -IB check_support.py | diff -u support_checks.txt -` with Python 3.10 or later. The proof and software were prepared with AI assistance and need independent review.
