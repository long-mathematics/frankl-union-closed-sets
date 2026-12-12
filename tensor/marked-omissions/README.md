# Missing points, sign matrices and a bound at 245 sets

Research note for independent review · 12 December 2026

The [December 12 announcement](https://github.com/openai/math/blob/main/history.md#december-12-2026) leads to a natural question. Can the arithmetic of a tensor distinguish union-closed families that become indistinguishable under a change of basis over a field? For the ordinary union algebra the obstruction is integral. Keeping the individual points leads to a different calculation. We derive an exact bound on a structural statistic at 245 sets. The existence of a counterexample of that size remains open.

**Update.** Charging [a forest of complete edges](forest/) lowers the 245-row upper bound from 971 to **964**. The [canonical witness bound](../../research/full-conjecture/normal-forms/) treats a common letter order.

## What survives a change of basis

The [arithmetic tensor geometry paper](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) studies the cost of sharing indices under simultaneous Euclidean and divisibility error conditions in a specified approximation model. The [scope note](https://github.com/openai/math/blob/main/lean/docs/382.md#scope) excludes the general tensor bounds from the listed Comparator statements. We use no assertion about transcendence or approximate tensor networks.

Let $F$ be a nonempty union-closed family of size $m$. In its algebra $e_Ae_B=e_{A\cup B}$, the map $e_A\mapsto(\mathbf 1_{A\subseteq D})_{D\in F}$ converts multiplication into coordinatewise multiplication. This is the [earlier diagonalization](../frankl_tensor_methods.md). The matrix is triangular with diagonal one in inclusion order. Both it and its inverse are integral, so the equivalence persists over every $\mathbb Z/2^q\mathbb Z$ and under tensor powers. Any invariant of the unmarked algebra up to these isomorphisms sees only $m$. This argument makes no claim that a change of basis preserves a specified Euclidean norm.

For example, the four-row Boolean square and the four-row chain have maximum frequencies $1/2$ and $3/4$. Their union algebras are integrally isomorphic. To retain frequencies we keep the point labels and the uniform law on rows.

## Minimal sets of omissions

For each row $A$ choose an inclusion-minimal set of points $S_A$ outside $A$ satisfying
$$
 B\in F,\quad B\cap S_A=\varnothing \quad\Longrightarrow\quad B\subseteq A.
$$
Thus $A$ is the largest member avoiding $S_A$. The full complement is a possible starting choice. The top uses the empty set. Write $b(A)$ for the largest size of such a minimal set. By minimality, for each $i\in S_A$ there is a row avoiding $S_A\setminus\{i\}$ which is not contained in $A$. It meets $S_A$ just at $i$. Uniting witnesses and using $A$ for the empty trace realizes every trace on $S_A$.

Let $c_A(I)=|\{B\in F:B\cap S_A=I\}|$ and choose an arbitrary real function $g_A$ on those traces. We claim
$$
 \det [g_A(B\cap S_A)]_{A,B\in F}
 =\prod_{A\in F}\sum_{I\subseteq S_A}(-1)^{|I|}g_A(I). \tag{1}
$$
Order rows and columns in the same linear extension of inclusion. Expand each function in the basis of indicators that $B$ avoids $J$, for $J\subseteq S_A$. This is ordinary Boolean inclusion-exclusion. Its coefficient at $J=S_A$ is the signed sum in (1). Each avoidance indicator is a column of the inclusion matrix evaluated at the largest member avoiding $J$, which exists since $A$ avoids $J$. This largest member equals $A$ when $J=S_A$, and strictly contains it for all proper $J$ by minimality. The two triangular matrices therefore give (1). This is a specialization of the [poset determinant argument](../../density/frankl_determinants_and_union_roots.md#2-the-determinant-and-its-optimal-row-normalization).

For $g_A(I)=(-1)^{|I|}$ the determinant is exactly $2^{\sum_A|S_A|}$. Hadamard's inequality gives
$$
 \sum_A b(A)\le \tfrac12 m\log_2m.
$$
Now set $g_A(I)=(-1)^{|I|}/c_A(I)$. Each factor in (1) is also the squared norm of its row. Hadamard yields the sharper test
$$
 \prod_A\left(\sum_{I\subseteq S_A}\frac{1}{c_A(I)}\right)\le1. \tag{2}
$$
For any chosen $A$, the factor can be maximized independently over its minimal sets. This is a restricted version of the earlier row optimization. The advantage here is a formula entirely in terms of trace populations. In particular $c_A(\varnothing)$ counts the members contained in $A$. If that number is $u<m$, the factor is at least
$$
 \frac1u+\frac{(2^{|S_A|}-1)^2}{m-u}.
$$
These counts connect (2) to the [principal-ideal calculation](../../research/finite179/notes/README.md). Under direct products on disjoint grounds, minimal sets for a product row are exactly unions of minimal sets for its factors. Testing one component at a time proves necessity, and the converse follows from the definition. The trace counts multiply. The mean log of the optimized factor in (2) is additive, so repeating independent copies alone yields no improvement per copy.

## A finite consequence on fifteen points

Take a normalized minimum on fifteen distinct columns as in the [203-set proof](../../research/finite203/README.md). Every direction has a complete edge, meaning two rows differing only in that point. The largest omission $M_i$ of point $i$ therefore has $M_i\cup\{i\}\in F$ by adjoining the upper endpoint. Every valid $S_{M_i}$ must contain $i$, and $\{i\}$ already suffices. Hence $b(M_i)=1$ for all fifteen distinct omissions. The top has $b=0$.

Suppose $m=245$. The simple power-of-two determinant gives $\sum b(A)\le972$. In (2) choose the largest minimal set at every row. If its size is $k$ then $0\le k\le7$, and for $245=q2^k+r$ with $0\le r<2^k$ the factor is at least
$$
 L_k=(2^k-r)/q+r/(q+1).
$$
Indeed reciprocal sum is minimized by balancing the positive integer counts. Let $a=L_5/L_4>1$. All eight rational comparisons $L_k\ge L_4a^{k-4}$ hold. If the total were at least 972, the 229 remaining rows would have total at least 957, exceeding $4\cdot229$ by 41. Their contribution together with the known sixteen rows gives
$$
 1\ge L_0L_1^{15}L_4^{188}L_5^{41}>1.
$$
Consequently **the total is at most 971**. For a strict failure at this size each point is missing from at least 123 rows. The total difference $\sum_A(15-|A|-b(A))$ is therefore at least $15\cdot123-971=874$. This is a necessary condition. A conflicting lower bound on the total of $b(A)$ would be needed to eliminate the size by this route.

Run `python3 -IB check.py` in this directory with Python 3.10 or later. The [checker](check.py) verifies the arithmetic and tests the sign determinant and reciprocal inequality on every nonempty union-closed family of subsets of a four-point set. See the [log](checked.txt). The finite test is diagnostic. The general identities follow from the arguments above.
