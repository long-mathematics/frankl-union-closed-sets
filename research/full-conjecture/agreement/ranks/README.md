# Small full bases on thirteen exterior points

29 December 2026 · [Parity restrictions](../parity.md) · [Certificates](certificates.json.gz) · [Exact checker](check.py) · [Replay](replay.txt)

**Application.** Suppose a strict counterexample of minimum size, then minimum ground, has 16 points, exactly three tight points and [equality at thirty](../thirty.md). Then at least **18 full bases have size three or four**, including at least **12 four-element bases**. The original family contains at least **23 four-sets**. These are necessary conditions in one case. They do not rule out that case.

The common family of full bases keeps all maximal omissions of the exterior points. This lets us use one entropy calculation on the family shared by all four [parity projections](../partners.md), even though each projection has a strict majority. We first give the general statement used by the calculation.

## A rank bound allowing small majorities

Let $F$ be a separating union-closed family on 13 used points with $N\ge63$ members, each of size at least three. Suppose it has $t\le6$ triples and $b$ four-sets. Write $f_x=2\deg_F(x)-N$. Assume either

1. all $f_x\le1$, or
2. all $f_x\le2$, and at most three points have their incidence column contained in a column of positive sign, counting equality.

Then
$$
 t+b\ge18,\qquad 3t+b\ge23.
$$

### Reduction from the equality profile

Take $F$ to consist of the nonempty full bases, those with all eight traces on the three tight points. This family is union-closed. Each base itself occurs in the original family, so there are no singletons or pairs by the usual adjoining injections. The [521-set bound](../../../finite521/) gives $8N+19\ge521$. The [triple classification](../../../triple-systems/) applies to the original family, hence to the triples in $F$. Each allowed path of $k$ triples uses at least $2k$ points, and the components are disjoint. Thus $t\le6$.

For an exterior point $x$ take the union of all original rows omitting it. This row contains the three tight points, since each has degree strictly larger than that of $x$. It contains every other exterior point of degree $h-1$ by separation and the exterior degree cap. Its base therefore cannot be an $H_i$, which misses two whole $X_J$ classes by [the projection argument](../partners.md#1-four-classes-from-the-parity-of-a-projection). No other defective base has the full trace. Thus the base is in $F$. In particular every witness that one exterior column is not contained in another can be replaced by a witness in $F$, by taking this union for the omitted point. The entire column inclusion order survives.

By the [sign bound](../parity.md#three-tests), $f_x\le2$, so odd $N$ meets condition 1. For even $N$, positive sign forces $f_x=2$ and absence on all nine defective bases. The same absences hold for any point whose column in $F$ lies below such a column, by preservation of the order.

To count these points, let $R'$ consist of points of $R$ occurring on some $A_i$ or $S_i$. We need $|Y|+|R'|\ge7$. The [even count](../parity.md#even-number-of-full-bases) works with $R'$ throughout. Here are the details to distinguish it from the bound using $R$.

* The three distinct $A$ bases force at least two points in $R'$. If there are exactly two, neither can occur together with the other on an $A$ base, since this would contain every $S_i$. Thus the $A$ bases extend $Y$ by the empty set and the two singletons, and all $S_i$ contain both points. Off-diagonal noninclusion now forces a private point in each $Y_i$ since its points have one or three $H$ memberships. Test I forces shared points in at least two classes. Hence $|Y|\ge5$.
* If $|Y|=|R'|=3$, at most one index is shared by Test III. For a shared index its two witnesses in the nonprivate-index argument belong to $R'$ because they occur on an $A$ or $S$ base. Test I on the other two indices needs a third point of $R'$ in two $A$ bases and in both corresponding $S$ bases. Neither of the first two witnesses can occur in those $S$ bases, forcing a forbidden inclusion. With no shared index, Test I needs a different point of $R'$ for each pair, each missing just one $A$. All three $A$ bases must have an omission in $R'$, so they omit different points. Again each $S_i$ is contained in an $A$ base.

In addition to these seven points, three distinct nonempty $X_J$ classes occur in some $H_i$ and are disjoint from $Y\cup R'$. At most three points remain absent on all nine bases. This proves condition 2.

Each full triple yields three four-sets by adding one of the three tight points. These are distinct from the $b$ bare four-sets and from one another. This proves the application from the rank bound.

## Proof of the rank bound

We adapt the [rank and entropy inequalities](../../../../entropy/finite/rank-entropy/rank.tex) and the [principal filter inequalities](../../../feedback/ranks/). The degree estimates here are different because we allow positive signs.

Mark the top and the 13 unions $M_i$ of rows omitting point $i$. These are nonempty since each point is missed by at least $(N-2)/2$ rows. They are distinct by separation, since the points missing from $M_i$ are exactly those whose columns lie below or equal to column $i$. Remove the marked rows to obtain $L=N-14$ residual rows. They have sizes three through eleven, since a row missing just $i$ equals $M_i$.

Let $d_i$ denote residual degrees. A column maximal under inclusion loses exactly 13 occurrences. Every column is below or equal to some maximal column, and restriction preserves containment. Consequently
$$
2d_i\le L-10,\qquad
2\sum_{i\in I} d_i\le |I|(L-12)+\max(6,|I|) \quad (I\subseteq[13]).
$$
Indeed condition 1 gives the individual cap $L-11$ on doubled degrees. Under condition 2 at most three columns can exceed $L-12$, by at most two each.

### Counts in the checker

We describe the unscaled counts. Let $P_a,Q_a$ count residual and marked rows of size $a$. Let $Y_{abu},W_{abu}$ count ordered pairs with a residual first row of size $a$, a second row of size $b$ respectively residual or marked, and union size $u$. The $Y$ counts are symmetric in the inputs and $Y_{aaa}=P_a$.

* Summing over residual partners gives $LP_a$. For each first row there are $a$ marked omissions whose size increases on union and $13-a$ that stay unchanged, and one top. Summing $W$ for a fixed second rank gives $LQ_b$. Equal-sized distinct rows cannot have union of that same size. At least $(L+10)/2$ residual rows are contained in each $M_i$, since all rows missing $i$ are contained in it.
* For $b<13$ each marked row has $12-b$ strict predecessors of its omitted point in the column order. Their total is at most $\binom{13}2=78$, also when counted separately for each first row. For $u>b$ the code writes $12-b=(u-b-1)+(13-u)$.
* Count incidences inside and outside the first row against all residual partners using intersection size $a+b-u$ and outside size $u-a$. Apply the subset degree bound above to each side, and also to all 13 points. Each size-$u$ output accounts for at most $\binom ua\binom a{a+b-u}$ ordered pairs of the indicated ranks.
* For a fixed first row, group partners by their part outside that row. Each occupied group gives a union-closed family of traces containing the whole first row. There are at most $\binom{13-a}r$ groups with outside size $r$. Each trace rank $j$ has count $g_j\le\binom aj g_a$. For $a\le6$ we use the checked positive-rank profile tables. For larger $a$ a missing $j$-set contains at most one selected $(j-1)$-set. Also $2z g_j\le z(z+1)g_a+g_j(g_j-1)$ for integer $z$ by consecutive-integer convexity. Count the ordered distinct pairs in the last term by their union as above. These are the two larger-rank trace bounds.
* Partners containing the first row give a union-closed principal filter after deleting that row's points. We use the same shadow and small profile bounds, and the [binomial supports](../../../feedback/ranks/) obtained by taking all unions of singleton extensions.
* The [Gram inequalities](../../../../entropy/finite/rank-entropy/rank.tex) apply unchanged with 13 points. For each order $l$ use the vector on ordered lists of $2l$ distinct points with entries $\prod_j(1_B(x_j)-1_B(y_j))$ for row $B$. The inner product for two rows is $2^l$ times the integer returned by `gram`, by counting opposite orientations. Sum these vectors with coefficients depending on rank and use the nonnegative squared norm.

### Entropy and exact arithmetic

Let $Z$ be the union of two independent uniform residual rows. Each residual omission probability is at least $(L+10)/(2L)$. The binary entropy product inequality and the chain rule as in [the input and output argument](../../../../entropy/finite/rank-entropy/rank.tex) give, in nats,
$$
H(Z)\ge \frac{1+\sqrt5}{2}\frac{L+10}{2L}\log L.
$$
The residual family need not be closed. The output belongs to $F$. Apply $x\log x\ge x(1+\log w)-w$ to each output multiplicity, with $w=Lc_u$ for output rank $u$ and positive rational $c_u$. After division by $L$,
$$
\sum_{a,b,u}(Y_{abu}/L)\log c_u-\sum_u(P_u+Q_u)c_u
\le (0.191L-8.090)\log L-L.
$$
Here $(1+\sqrt5)/4>0.809$. The right side is convex, so a secant through upper bounds at interval endpoints suffices.

The checker keeps $P,Q$ unscaled, uses $Y/L,W/L$, and writes $f(a)=P_a/L$ and $S(a)=Q_a/L$ in the code only. Products with $L$ are bounded by the interval endpoints. The coordinate `y` is zero. The logarithm bounds use the odd series for twice the inverse hyperbolic tangent after range reduction, rounding outwards. Entropy coefficients on nonnegative counts use lower bounds for logarithms.

The search used SciPy/HiGHS with numerically chosen entropy tangents and Gram directions. The [replay](check.py) uses only integers and rational arithmetic. Each record gives nonnegative multipliers for one interval and objective. After adding $10^{19}$ times the objective to the combined left side, every negative residual coefficient is charged at the upper bound $\mathrm{hi}+13$ for its variable. This gives a lower bound on the objective, strictly above 17 or 22 throughout $49\le L\le8192$. Integrality gives the two claims. Independent mathematical review is pending.

From this directory run

```sh
set -eo pipefail
python3 -IBS ../../../feedback/ranks/check_profiles.py
python3 -IBS check.py | diff -u replay.txt -
```
