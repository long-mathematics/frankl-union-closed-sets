# Which points can occur outside the support of a triple’s disjoint members?

Research draft for review · 11 December 2026 · [Ongoing research](../ongoing.md)

**Conclusion.** In a strict counterexample stable under column compression, every point of every three-element member is isolated in the column order. This holds at every family size and on any ground, including when triples overlap. The argument combines the [one-triple fibre calculation](../../entropy/finite/fifteen/triple-cuts/README.md) and the [promotion argument](../../entropy/finite/universal-frontier/sixteen151/structure/leaf_cubes.md).

There are also restrictions before compression. For a fixed triple, all other triples are supported on its union with the members disjoint from it. Any outside point requiring a point of the triple occurs in fewer than a quarter of all rows. These assertions concern the ground on which the triple is specified.

## Pure and impure bases

Let $\mathcal F$ be a strict counterexample, with the empty member included. Adjoin it first if necessary and measure all counts after that operation. Write $m=|\mathcal F|$, $D=\lfloor(m-1)/2\rfloor$, $\eta=m-2D$ and let $S$ be a three-element member. No singleton or pair can occur, by the [small-member injection](../finite159/proof.md#1-reduction-and-proof-order).

Let $\mathcal H$ consist of the members disjoint from $S$, including the empty member. Put $h=|\mathcal H|$ and $C=\bigcup\mathcal H$. At each occupied base $K$ outside $S$, the traces
$$
L_K=\{A\subseteq S:K\cup A\in\mathcal F\}
$$
are union-closed and include $S$. A base is pure if the empty trace occurs, equivalently $K\in\mathcal H$. Write $t$ for the number of impure bases. There are exactly $h+t$ supersets of $S$.

**Budget.** At every size,
$$
2t\le h-2-3\eta .
$$

To see this put $W(L)=\sum_{A\in L}(2|A|-3)$. If $L$ has $j$ singleton traces, union closure forces at least $\binom j2$ pair traces. The full trace contributes three. Thus $W\ge3-j+\binom j2\ge2$ on an impure base, and $W\ge-1$ on a pure one.

Two pure bases improve the latter bound by one each. The empty base has traces $\varnothing,S$. At $C$ all eight traces occur by the [full-cube argument](../../entropy/finite/fourteen/context/frankl_restrictions.md#a-full-cube-above-a-disjoint-member). Indeed for $S=\{x,y,z\}$ more members avoid both $y,z$ than contain both. Every occupied base supplies the full trace, so some base supplies both $\varnothing$ and $\{x\}$. It is nonempty, since no singleton is a member. Consequently $C\ne\varnothing$ and union with $C$ gives trace $\{x\}$ there. Repeat for the other points and close under unions. Both improved bases have score zero. Summing gives
$$
-h+2+2t\le\sum_K W(L_K)=\sum_{x\in S}(2\deg(x)-m)\le-3\eta .
$$

## A projection inequality for every exterior trace

Put $V=U\setminus(S\cup C)$. For every distinct nonempty trace $P$ of $\mathcal F$ on $V$, select a member $B_P$ giving that trace and minimizing $k_P=|B_P\cap C|$. Then

$$
\sum_{P\ne\varnothing}2^{-k_P}\ \le\ \frac th
\ \le\ \frac12-\frac{2+3\eta}{2h}.
$$

Indeed, the unions $D'\cup B_P$, for $D'\in\mathcal H$, produce impure exterior bases since they contain points outside $C$. For fixed $P$ their exterior parts determine $D'$ except possibly on $B_P\cap C$, so there are at least $h/2^{k_P}$ distinct bases. Different $P$ use disjoint groups of bases. This proves the inequality.

Consequences that need no stability or global minimality follow immediately.

* Every member meeting $V$ contains at least two points of $C$. At most one nonempty exterior pattern can be realized with just two.
* Every triple lies inside $S\cup C$. A triple meeting $V$ would have to meet $S$ as well, since every member disjoint from $S$ is contained in $C$. This would leave room for at most one point of $C$, a contradiction.
* Every four-set containing $S$ has its fourth point in $C$. More generally a member meeting $V$ uses at least three points outside $S$.

## Domination and compression

Suppose $y\notin S$ occurs only with $x\in S$. Then $y\in V$. In every fibre whose base contains $y$, all traces contain $x$. The full trace and the possible singleton $\{x\}$ have combined score at least their number, and each additional pair trace contributes one. Hence these fibres have total score at least $\deg(y)$. Keeping both improved pure bases gives
$$
\deg(y)\le h-2-3\eta .
$$
On the other hand $x$ occurs in all $h$ distinct rows $S\cup D'$ for $D'\in\mathcal H$ and in all the rows containing $y$. These groups are disjoint. Therefore
$$
2\deg(y)\le D-2-3\eta .
$$

In a stable family, promotion of a missing $y$ at the member $S$ would give $S\cup\{y\}$, contradicting the four-set conclusion. No exterior point can dominate a triple point, since the triple itself distinguishes them. Finally no triple point can require another point of that triple. If $x$ requires $y$ in $S=\{x,y,z\}$, every row avoiding $y,z$ avoids $x$. The map $A\mapsto A\cup S$ is injective on those rows and lands among the rows containing $y,z$. The degree cap makes this impossible and proves isolation.

## A rank inequality

For any collection of $T$ triple members of a family as above, let $J$ count ordered pairs of a chosen triple and a disjoint member, including the empty partner. Let $Z$ count ordered pairs of a chosen triple and a member containing it. Summing the budget yields
$$
2Z\le3J-(2+3\eta)T.
$$
This inequality is linear in the existing ordered rank counts when all triples are chosen. It requires neither disjoint triples nor a special form of the column order.

## Returning to height seven

There is a separate consequence for the original rows, without compression. Suppose $15\le n\le55$ after equal columns are identified, and the longest chain of nonempty members has at most seven members. In a counterexample **every triple $S$ has $C=U\setminus S$**. In particular all eight rows $(U\setminus S)\cup A$ with $A\subseteq S$ occur. In the complementary intersection family every subset of the triple is closed. Thus no pair inside a triple is exceptional.

To prove it put $e=n-3$. The [four-point avoidance bound](../../entropy/finite/fifteen/avoidance/README.md#omission-bounds-in-larger-dimensions) says that the nonempty members of $\mathcal H$ omit each exterior point at least
$$
\max\left(14,\left\lceil(22e+30)/23\right\rceil\right)>e-1
$$
times, since $e<53$. Suppose $C\cup S$ is proper. Then $|C|\le e-1$. Take a longest chain of nonempty members of $\mathcal H$. It ends at $C$ and extends by three strict steps through the cube and one more to the top, so its length is at most three. Take complements in $C$ of the nonempty members of $\mathcal H$. This intersection-closed family contains the empty set and has maximum rank two. Any fixed point of $C$ belongs to at most $|C|$ rows. Indeed, all such rows contain its singleton closure, and the distinct strict supersets of that closure have disjoint nonempty differences over it. This contradicts avoidance, proving the assertion.

More generally, at any ground size, if $C\cup S$ is proper at height at most seven then $|C|$ is at least the avoidance bound. In fact the same argument bounds the number of distinct nonzero columns in $\mathcal H$ below by that quantity, by identifying twins within $\mathcal H$ before counting supersets.
