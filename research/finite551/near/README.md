# How many columns can disappear near the minimum?

Research draft for independent review, 23 December 2026.

A failure is a finite union-closed family of distinct sets with nonempty union and all degrees strictly below half its size. Assume a failure exists and let $s$ be the least possible size. The first two parts are general. The last uses the computer-assisted [591-member bound](../multiple/README.md) and [fifteen-column reduction](../boundary/README.md).

## 1. A quantitative projection bound

For **any** finite family $F$ of $m$ distinct rows, let $r_i$ be its number of pairs differing just at point $i$. Project onto $C$, keeping one copy of each trace. Define
$$
 w(a)=\sum_{j=0}^{a-1}\frac{1}{1+\operatorname{popcount}(j)}.
$$
Then
$$
 \boxed{\displaystyle\sum_{i\notin C} w(r_i)\le m-|\pi_C F|.} \tag{1}
$$
This charges directions simultaneously even if the pairs overlap. The first six prices, starting at zero, are $0,1,3/2,2,7/3,17/6$. Equality holds on a cube projected onto the empty ground.

**Proof.** In each nonempty fibre over $C$, erase the fixed bits and compress the remaining sets down one coordinate at a time. A row containing the point moves to its lower neighbour if that neighbour is absent. This preserves the number of edges parallel to that coordinate. In any other direction, on each two-dimensional face, the old edge count is the intersection size of two subsets of a two-element set. After compression it is the minimum of their sizes. Thus no directional count decreases. Iterate to a downset, terminating by decrease of total rank on every nontrivial step.

Each nonempty set $A$ in each resulting downset gives $1/|A|$ to each of its points. This spends exactly the right side of (1), since every occupied fibre now contains the empty set. For a fixed $i$, delete $i$ from the sets paying it. These links are downsets in the individual fibres, with total size $a\ge r_i$ since every paying set completes an edge.

Combine two downsets $D,E$ into a downset on one more point by using $D\cup E$ below the new point and $D\cap E$ above it. Size adds, and the sum of $1/(1+|B|)$ can only decrease, since one copy of each repeated set moves up one rank. Repeat, extending the ground by unused coordinates where necessary. By the [downset comparison, §3](../../../tensor/decision-trees/ranks/README.md#3-a-comparison-for-downsets), among downsets of size $a$ the first $a$ binary integers have the most sets above every rank threshold. They therefore minimize this decreasing sum. The original payment to $i$ is at least $w(a)\ge w(r_i)$, proving (1).

For the prices through $r_i=4$ no rank comparison is needed. Pick the first three link members in order of increasing size. Their sizes are at most $0,1,1$ since a two-set already requires three proper subsets in its link. A fourth member has size at most two. Likewise the first two have sizes at most $0,1$.

## 2. A multiplicative statement

Suppose $F$ is a failure with $m\le (1+c)s$. Put $\epsilon=1$ if the empty set is absent, zero otherwise. There are points $C$ and a failure $H\subseteq\pi_C(F\cup\{\varnothing\})$ of odd size $h\le m$, containing the empty set, such that every proper projection of $H$ and every union-closed subfamily of such a projection with nonempty union satisfies Frankl. Moreover
$$
 \frac hm\ge\frac1{1+c},\qquad
 \sum_{i\notin C}w(r_i) + |\pi_C(F\cup\{\varnothing\})\setminus H|
 \le m+\epsilon-h\le cs+\epsilon. \tag{2}
$$
When $\epsilon=0$, at least $h$ original rows therefore have distinct traces forming the failure $H$. The chosen lifts need not themselves be union-closed.

Indeed, minimize first size, then ground size among failures that are union-closed subfamilies of projections of $F\cup\{\varnothing\}$. This class includes $F$ and allows further projections and union-closed subfamilies. Take the ground $C$ to be the actual union, identifying any repeated columns. Deleting a minimal member preserves failure at even size, so the size is odd. If necessary replace a minimal member by the empty set, preserving both minima and the top. This gives $H$ and the stated projection property. Apply (1) to $F$, using $|\pi_C(F\cup\{\varnothing\})|\le|\pi_CF|+\epsilon$.

For example all directions with $r_i>cs+\epsilon$ must be retained, since even deleting that one direction would lose too many rows. More generally at most $(cs+\epsilon)/w(a)$ discarded directions have $r_i\ge a>0$. The loss bound holds for the original family, without requiring it to be minimal.

Call $F$ [projection-minimal](../../full-conjecture/projection/simultaneous.md) if every projection onto a proper nonempty subset of its points satisfies Frankl. For such $F$ of odd size each direction has at least **three** edges. At even size it has at least **four**. Indeed $r_i=0$ would leave a failure. For $r_i>0$ the union of all rows missing $i$ is an edge base by joining it to both ends of any edge. Each other point either belongs to this base, losing at least one occurrence in projection, or occurs only with $i$ and misses all $r_i$ upper endpoints, giving degree at most $\deg(i)-r_i$. Thus the projected maximum is at most $\lfloor(m-1)/2\rfloor-1$, proving both assertions by comparison with $(m-r_i)/2$.

In particular when $F$ is projection-minimal with the empty set and $C$ is proper, at least one projected row must be discarded. With $n$ original points this gives
$$
 n-|C|\le
 \begin{cases}
 \lfloor(m-s-1)/2\rfloor & m\text{ odd},\\
 \lfloor3(m-s-1)/7\rfloor & m\text{ even}.
 \end{cases} \tag{3}
$$
The same holds with any proved lower bound on $s$. A direction with no edges costs zero in (1), so the column count in (3) is not asserted for arbitrary families.

## 3. Through 599

Under the linked finite bounds, every failure through 599 has such an $H$ on **exactly fifteen points**, with $591\le h\le599$. Here is why the reduction applies to a failure selected from this particular collection.

* The fourteen-point theorem and the 591-member lower bound hold for all failures. The chosen $H$ has distinct nonzero columns, the empty row, odd size and the ordinary degree cap. It has the distinct omission marks of the [521-member normalization](../../finite521/manuscript/main.tex). Singletons and pairs are excluded by the usual injections.
* The [five-edge argument](../../full-conjecture/projection/five-edges.md#assumptions-and-notation), the order of five bases and the [ordered estimate for six](../sixedges/README.md#four-ordinary-bases) require only the projection property in §2. Every projected deletion used there is an allowed subfamily. In particular the degree drop of at least two in the [boundary argument](../boundary/README.md#counting-unpaired-omissions) is available.
* The [seventeen-column](../seventeen/README.md), [sixteen-column](../sixteen/README.md), [ordered-edge](../sixedges/README.md) and [boundary](../boundary/README.md) checks now apply on their stated intervals. Their free subsets, score bounds, entropy and integer profile estimates depend on these hypotheses and size, with no assumption about unrelated smaller failures. No stability transformation or fifteen-point upper-bound calculation is used.

For a projection-minimal failure containing the empty set, (3) with the improvement below gives the following upper bounds.

| Members | 591 | 592 | 593 | 594 | 595 | 596 | 597 | 598 | 599 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Points, at most | 15 | 15 | 15 | 15 | 16 | 16 | 17 | 16 | 17 |

Here we use that each discarded direction alone costs at least three rows for odd size and four for even size. The entries at 598 and 599 use the next argument.

### Splitting the cost at an abundant point

In any projection-minimal failure of odd size, erasing **three** points and keeping a nonempty ground loses at least **eight** rows. This strengthens the bound six given by (1).

Suppose instead that the loss $L$ is at most seven. Choose a retained point $x$ abundant in the projection. Write $b$ for the projection loss on rows containing $x$. For $m=2D+1$, the original degree of $x$ is at most $D$, so
$$
 b+(D-\deg x)\le \lfloor(L-1)/2\rfloor\le3.
$$
Each erased point $i$ has at least three edges. If no such edge is through $x$, its maximum base misses $x$, so $x$ occurs only with $i$, and $D-\deg x\ge r_i\ge3$.

* If $b=0$, all three directions are in this situation. Each has exactly three edges, and $\deg x=D-3$. For each $i$ the three upper endpoints already exhaust all rows containing $i$ but missing $x$. Thus within the omission section of $x$ each of the three erased points can always be removed individually. The union of this section contains all three, so all eight subsets occur above its fixed exterior. This gives at least four edges in each direction, a contradiction.
* If $b>0$, every erased direction has an edge through $x$. By (1) applied just to that section, $b\ge3$, so $b=3$. Equality forces exactly one edge there in each direction. In the other section each direction has at least two edges, so (1) gives $L-b\ge3w(2)=9/2$, again impossible.

For even size, erasing **two** points and keeping a nonempty ground loses at least **seven** rows. Otherwise put $m=2D+2$ and use the same abundant point. Now $b+(D-\deg x)\le\lfloor(L-2)/2\rfloor\le2$, and each erased direction has at least four edges. Thus each has an edge through $x$, forcing $b=2$ and exactly one such edge per direction. In the other section the two directions each have at least three edges. Deleting one direction loses at least three rows, and at least two edges survive in the other direction since each has at most two lifts. This costs at least five further rows, a contradiction.

At 599 the projection to $C$ loses at most seven rows whenever $C$ is proper. Hence it cannot erase even three points, since further projection only increases the loss. If two points are erased, at most one of them can have five or more edges. Otherwise the first costs at least five rows and the second retains at least three edges, since each projected edge has at most two original lifts in that direction.

These are necessary conditions. They do not prove propagation between consecutive sizes or exclude a fifteen-point failure.

## Replay

Run `python3 -IB check.py | diff -u checked.txt -`. The checks test (1) on arbitrary families, including families without closure, and verify the integer bounds in the table. The earlier computer-assisted results and the general proofs above are separate prerequisites.
