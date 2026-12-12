# A split by one point and the pair inequality for distributive lattices

Research draft for independent review · 12 December 2026 · [Sampling theorem](README.md) · [Exact checks](split_checks.txt)

**Theorem.** Let $F$ be a union-closed family of at least two members whose inclusion order is a distributive lattice. For a uniformly random pair of distinct members, the expected maximum whole-family degree among the points where they differ is at least $|F|/2$. Equality holds precisely when deleting constant and repeated columns leaves a Boolean cube.

Here the lattice meet need only be the greatest member contained in the intersection. The theorem concerns the [pair inequality](README.md), which asks for more than the existence of one abundant point. We first prove a gluing rule that also applies outside the distributive case.

## 1. The cost of conditioning

For a nonempty family $F$ with $m$ rows use the score
$$
 S(F)=\sum_{\{Y,Z\}\subseteq F,\ Y\ne Z}
             \left(2\max_{i\in Y\triangle Z} d_i(F)-m\right).
$$
A one-row family has score zero. Split $F$ on a varying point $x$. After erasing $x$ let $A$ be the rows without it and $B$ the rows with it. Put $a=|A|,\ b=|B|$ and assume $b\ge a$. For any other point $i$ write $p_i(A)=d_i(A)/a$ and similarly for $B$. Define
$$
 u=\max_i (p_i(B)-p_i(A))_+,\qquad
 v=\max_i (p_i(A)-p_i(B))_+,
$$
where empty maxima here mean zero.

**Split bound.** Without any closure assumption,
$$
 S(F)\ge \frac ma S(A)+\frac mb S(B)
       +ab\big[b-a-(a-1)v-(b-1)u\big]. \tag{1}
$$
Each cross pair contributes at least $b-a$. For a pair in $A$, choose a differing point of largest frequency within $A$. Its frequency in $F$ is at least $p_i(A)-bv/m$. Hence the pair contributes at least $m/a$ times its child score minus $2bv$. The analogous loss for a pair in $B$ is at most $2au$. Summing gives (1).

Suppose $A\subseteq B$ and the point frequencies all move in the same weak direction from $A$ to $B$. Then one of $u,v$ vanishes and the other is at most $(b-a)/b$, by writing $B$ as $A$ and the extra rows. Consequently
$$
                 S(F)\ge \frac ma S(A)+\frac mb S(B)+a(b-a). \tag{2}
$$
This gives a recursion on any tree of such splits. More generally, when $A\subseteq B$, the bound (1) suffices whenever $(a-1)v+(b-1)u\le b-a$, including some changes of opposite signs. With nonnegative child scores, even a single split with strict inequality proves $S(F)>0$.

## 2. Families closed under both operations

First take $F$ closed under both union and intersection. Delete constant and duplicate columns. These operations preserve the order, closure and scores. When there is more than one row the new family contains the empty set and some singleton $\{x\}$. Indeed if a minimal nonempty member has two points, intersect it with a row distinguishing them.

Split on $x$. Adding the singleton gives $A\subseteq B$. Moreover $A$ is a down-set **within $B$**. For $Y\in A,\ Z\in B$ with $Z\subseteq Y$, intersect $Y$ with $Z\cup\{x\}$ to obtain $Z\in A$.

We give the positive association argument explicitly. For a uniform row in any family closed under union and intersection, two increasing real functions have nonnegative covariance. Induct on the number of rows, the one-row case being immediate. The deletions above are order isomorphisms onto the reduced family, so they preserve increasing functions. At the split, the two conditional covariances are nonnegative by induction. For either increasing function $f$, apply the induction hypothesis in $B$ to the function $Z\mapsto f(Z\cup\{x\})$ and the increasing indicator of $B\setminus A$. Thus
$$
      \mathbb E_{Z\in B} f(Z\cup\{x\})
      \ge \mathbb E_{Z\in A} f(Z\cup\{x\})
      \ge \mathbb E_{Z\in A} f(Z).
$$
The two conditional means therefore move in the same direction for both functions. Their covariance is nonnegative, completing the induction by the decomposition of covariance.

In particular every $p_i(B)\ge p_i(A)$ for this split. Apply (2) and induct on the number of rows to prove the pair inequality. Equality requires $a=b$ and hence $A=B$. This exhibits a free binary coordinate and the remaining family must again have score zero. Iteration gives the claimed cube after deleting constant and repeated columns. Conversely every varying point of such a cube has degree exactly half.

## 3. When the meet is only an internal operation

For a finite distributive lattice let $J$ be its nonbottom join-irreducibles. Each $j\in J$ is join-prime. If $j\le Y\vee Z$ then
$$
          j=(j\wedge Y)\vee(j\wedge Z),
$$
so $j\le Y$ or $j\le Z$. Let $M_j$ be the join of all rows that do not contain $j$ as a subset. This collection includes the bottom, and $M_j$ still does not contain $j$ by join-primality. Choose an actual point $i_j\in j\setminus M_j$. Then
$$
                i_j\in Y\quad\Longleftrightarrow\quad j\le Y.
$$
Distinct $j$ give distinct columns. Projection onto these points is injective since each lattice element is a join of irreducibles below it, allowing the empty join for the bottom. It preserves joins as unions and meets as intersections.

By Section 2 the projected family has nonnegative score. Restoring points can only increase the maximum in each pair, so the original family has nonnegative score as well. For equality the projected family must be a cube. On this cube every further nonconstant point is the OR of a nonempty set of cube coordinates, since joining rows takes unions and the point is absent at the bottom. An OR of two or more coordinates has frequency strictly greater than half and varies on some pair, making the total score positive. Thus only repeated and constant columns can be restored at equality.

## Scope and checks

The proof of (1) does not require comparable layers. For example, in a smallest failure of the pair inequality, any varying coordinate with $b\ge a$ must have $(a-1)v+(b-1)u>b-a$. This is a restriction on such a minimum and need not hold in a family minimized for Frankl alone.

Run `python3 -IB check_split.py | diff -u split_checks.txt -` here. The [check](check_split.py) covers 155,788 eligible splits of arbitrary families on four labelled points and tests the pair inequality on 715 families closed under both operations. The proof is independent of these finite checks. The draft and code were prepared with AI assistance for review.
