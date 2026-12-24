# Changing the number of sets in a counterexample

Research draft for independent review, 23 December 2026.

A failure is a finite union-closed family of distinct sets with nonempty union in which every point has degree strictly below half the number of sets. Write $E(m)$ for existence of a failure with $m$ sets. We distinguish two questions.

1. Does $E(m)$ imply $E(m+1)$?
2. Can **every given** failure be extended to a failure by adding one set, keeping all its members?

We leave the first question open. Even allowing a bounded choice of increments and arbitrary new points, the second assertion is equivalent to Frankl's conjecture. We also give explicit intervals of sizes attainable from any one failure.

## The cost of an addition

A missing subset of the ground set maximal under inclusion can always be added while preserving union closure. Its union with any old member is itself or a proper superset. There is a missing subset since the full cube has frequency half.

For a union-closed extension by $l$ rows to remain a failure, the exact further condition at each point $x$ of old degree $d_x$ is
$$
 \#\{\text{added rows containing }x\}
 \le \left\lfloor\frac{m+l-1}{2}\right\rfloor-d_x .
$$
In particular the first $m-2\max_x d_x-1$ additions in decreasing size order are safe, as in the [density argument](../feedback/projection_feedback.md#exact-transfer-of-cap-and-density-bounds). There are enough missing sets since the omission section of a point of maximum degree has at most half the cube.

For $m=2D+1$, call a point of degree $D$ tight. A single addition must avoid every tight point. Two additions cannot both contain the same tight point. A [smallest failure has at least three tight points](../../finite203/companions/Frankl-three-tight.md). If two distinct coatoms are absent, adding both fails since together they omit at most two distinct points. For example, starting at 597, a common tight point would have degree 300 out of 599.

There is a useful parity reduction. $E(2D+2)$ holds exactly when a failure of size $2D+1$ **without the empty set** exists. In one direction delete the empty set if present, otherwise delete any minimal member. The top survives and degrees remain at most $D$. Conversely adjoin the empty set. Also $E(2D+2)$ implies $E(2D+3)$ by a maximal missing set. These arguments leave the odd-to-even step for families containing the empty set unresolved.

## A failure with no small extension

**Proposition.** If Frankl's conjecture fails, for every positive integer $K$ there is a failure contained in no strictly larger failure having at most $K$ additional members. This includes extensions on larger ground sets.

Take a failure $H$ containing the empty set, adjoining it if necessary. Write $V$ for its union, $m=|H|$ and $d$ for its maximum degree. Choose
$$
 r>2(1+\lfloor\log_2 K\rfloor).
$$
Take the product on $r$ disjoint copies $V_i$ of $V$, with union $U$. It has $M=m^r$ rows and maximum degree $D=dm^{r-1}$. Add $t=M-2D-1\ge0$ sets forming a chain
$$
 U\cup\{z_1,\ldots,z_j\}\qquad (1\le j\le t)
$$
using fresh points. The result $F$ is union-closed with $M+t=2(D+t)+1$ members. Its maximum degree is $D+t$, since the new points have degree at most $t$. In each factor choose one tight point $x_i$ coming from a maximum-degree point of $H$.

Suppose a union-closed extension adds $1\le l\le K$ rows. For any added row $A$ let $b$ count the factors $V_i$ not entirely contained in $A$. For $b\ge1$ we show that at least $2^{b-1}$ added rows are forced by $A$ alone. Any union of whole factors belongs to the product because both the empty set and the top belong to $H$.

* If $A$ has a point outside $U$, join $A$ with arbitrary subsets of the $b$ whole missing or incomplete factors. This gives $2^b$ distinct rows. At most one contains all of $U$, and every old row using a point outside $U$ contains all of $U$.
* If $A\subseteq U$, its trace on some factor is absent from the corresponding copy of $H$. Keep that factor unchanged and fill any subset of the other $b-1$ incomplete factors. Each result still has the absent trace, so all are new.

Thus $b\le 1+\lfloor\log_2 l\rfloor<r/2$, also true for $b=0$. Each new row contains more than half of the chosen tight points. Some chosen point occurs in more than half of the new rows, violating the addition condition. This proves the proposition.

In particular five factors suffice to obstruct both one and two additions. This construction gives no obstruction to **changing** the family to attain a prescribed size. Nor does it show that a smallest failure has no small extension.

## Explicit intervals by varying the support

**Proposition.** Given a failure $H$ as above containing the empty set, put $h=m-1$. For every integer $k\ge2$, failures exist at $1+h^k$ and at every integer in
$$
 [\,1+h^k+(k-1)h^{k-1},\ (h+1)^k\,].
$$

Write $G=H\setminus\{\varnothing\}$. It is union-closed and each degree is at most $h/2$. In the product $H^k$, the support of a row is the set of factors where it is nonempty. The complete layer of support $S$ consists of $h^{|S|}$ rows, with choices from $G$ on $S$. Each point occurs on at most half the layer. Start with the empty row and the full-support layer. This gives the isolated size. Add any $k-1$ complete layers of support size $k-1$, giving the lower endpoint of the interval.

Continue through all remaining nonempty supports in order of decreasing cardinality. Within a support add rows in order of decreasing set size. Every prefix is union-closed. A union having strictly larger support lies in a completed layer, and unions within a partial layer are already present since they contain their operands. The empty row is neutral.

At any partial layer there are at most $h^{k-1}$ rows in that layer. Every point active there is absent from a completed layer of size $h^{k-1}$, namely the one omitting its factor. Indeed for the last support of size $k-1$ this holds for each of its active factors, and subsequently all supports of that size are complete. The omitted layer pays for the entire partial layer even if all partial rows contain the point. All other complete layers cost at most half, and the empty row gives strictness.

Consequently $E(N)$ holds for every $N\ge1+h^k+(k-1)h^{k-1}$ once $(1+1/h)^k\ge h+k$. Such a $k$ exists, the inequality persists at the next exponent by multiplication, and the interval for $k+1$ then starts at most one above the end for $k$. This elementary argument gives an explicit threshold from a given failure. See also the [regular construction](../../../tensor/amplification/descent/sizes.md) for stronger control of degrees. Neither threshold settles consecutive sizes just above a first failure.

## Checks

Run `python3 -IB check.py | diff -u checked.txt -` with Python 3.10 or newer. The checks use small union-closed families to test the combinatorial counts and degree accounting. They do not assume that any example is a failure.
