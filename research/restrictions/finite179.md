# A local restriction at 179 members

This calculation strengthens a rank restriction in Christopher D. Long’s [179-set draft](https://github.com/long-mathematics/frankl-union-closed-sets/blob/82b2e79995a9d424a83012a6d2f83d138ba99032/research/finite179/manuscript/main.tex), § “What small entropy gains force”. The [repository guide](https://github.com/long-mathematics/frankl-union-closed-sets/tree/82b2e79995a9d424a83012a6d2f83d138ba99032/research/finite179) describes the prior computations and corrections. We use the draft’s structural reductions as hypotheses. The calculation does not settle the 179-member case or verify the draft’s earlier certificates.

## The small fibre

Suppose a union-closed family has 179 members including the empty set, degrees at most 89, no singletons or pairs, and pairwise disjoint three-element members. The last hypothesis is available in the draft’s setting from the [overlapping-triples restrictions](https://github.com/long-mathematics/frankl-union-closed-sets/blob/82b2e79995a9d424a83012a6d2f83d138ba99032/entropy/finite/fourteen/context/frankl_restrictions.md).

For a member $A$ of size $a$ with $x\in A$, $y\notin A$, put

$$
q=\#\{B:x\in B,\ y\notin B\},\qquad r=\#\{B:B\subseteq A\setminus\{x\}\}.
$$

Write $N(C)$ for the number of members below $C$ and $M_x$ for the union of all members missing $x$. Then $r=N(A\wedge M_x)$ in the inclusion lattice. The map $B\mapsto A\cup B$ sends the members missing both points into the $q$ rows counted above. The fibre over $A$ has exactly $r$ members. Each other fibre has fixed exterior and at most $2^{a-1}$ members. Thus

$$
90\le179-d_y\le q+r+(q-1)2^{a-1},
$$

where $d_y$ here denotes the full degree. For $a=3,4,5$ the bounds $r\le1,2,3$ respectively give $q\ge19,11,7$. In particular a five-set with $q=6$ would give $90\le 6+3+5\cdot16=89$.

If $a=5$, each $z\in A\setminus\{x\}$ agrees with any other column on at most eight members of each nonempty-exterior fibre. In such a fibre the other column is constant or one of the three other free bits. Consequently every such full Hamming distance is at least $90-q-3-8(q-1)=95-9q$, which is at least 23 for $q\le8$.

## A consequence for the low-score cases

Assume the normalized minimum of Long’s draft at $m=179$, with $18\le n\le22$ distinct nonzero columns. Remove the empty row and the $n+1$ marks (the top and the maximal omissions) to form the ordinary rows. Their degrees are between 2 and $k=89-n$. We use the draft’s stable star order, the five full and two ordinary edges per coordinate, and its edge count reductions below. An edge in direction $i$ means a pair differing only at $i$.

For a pair or triple of columns let $X$ be the ordinary trace histogram plus three units at the empty mask, $N=180-n$, and $Y$ its ordered OR convolution. With $a_i$ ordinary degrees, set

$$
G=\sum_s Y_s\log(N^2/Y_s)
-1.618034(N-k)\sum_s X_s\log(N/X_s)
-4.48\sum_i(k-a_i).
$$

Use natural logarithms and omit zero terms. We use the unrounded score.

**Claim.** Join columns at ordinary Hamming distance at most 24. Write $h_1,\ldots,h_g$ for the component sizes. In either of the following cases, every member of size at most five is a union of components.

* The column order is an antichain and every pair has $G<872$.
* The order has a strict comparison, every pair has $G<1175$, and every triple has $G<1374$.

Thus for $j=3,4,5$ the rank counts satisfy

$$
F_j\le [z^j]\prod_{i=1}^g (1+z^{h_i}).
$$

Compared with the draft’s five-set bound at 175 and 177 this removes its allowance of two orientations per two-point class in these 179-member branches. No entropy certificate for the complementary high-score branches is asserted here.

### Pair reductions

For a pair of ordinary degrees $a\le b$ and intersection $i$ the input histogram is $(N-a-b+i,a-i,b-i,i)$. In the antichain case the check labelled `anti` gives $G\ge872$ whenever $a+b-2i\le24$ and $b-i\ge6$. Thus each directed difference on an edge is at most five on ordinary rows and six on all rows. The small fibre proves the claim.

In the comparable case the following are the draft’s elementary reductions, restated to specify their use at 179. A leaf $y$ under a center $w$ has full support contained in the center’s. Stability pairs every center row missing the leaf with its enlargement by the leaf. Thus for their ordinary degrees $a,b$ respectively,

$$
a+4\le b\le 2a+n+1.
$$

Indeed the full degrees are $a+n-1,b+n$ and the center has at least five full edges. For two leaves at one center those five upper endpoints and their enlargements by the other leaf give at least ten center rows missing each chosen leaf. Both ordinary degrees are then at most $k-9$ and the ordinary distance is at least two by the ordinary edges. Check `same` excludes this.

For leaves of different two-point stars let $r,s$ be their ordinary directed differences. At least four edges of the first center are ordinary, since only the edge between the center and leaf omissions can meet a mark. At most $\lfloor s/2\rfloor$ of the four have the other leaf present. On the remaining upper endpoints adjoin the first leaf by stability. This gives distinct rows counted by $r$ except for at most two marks. Hence $r+\lfloor s/2\rfloor\ge2$ and likewise with $r,s$ exchanged. Their distance is at least three and both degrees are at most $k-4$. Check `distinct` excludes this. Exactly one leaf remains.

The admissible leaf degrees are contained in $[k-6,k-4]$ by the center-pair loop. If a pair has distance at most 24 and larger directed difference at least seven, the pair loop checks that a score below 1175 forces both degrees above $k-4$. We can then append the distinct leaf as a third column. Check `leaf` gives $G\ge1390$ for every possible table. Thus every graph edge has both ordinary differences at most six, and distance at most 12. In particular adjacency together with equality is transitive by the triangle inequality. The center and leaf are adjacent.

### The remaining possible separation

If a row of size at most five splits a component in the comparable case, it separates adjacent $x,y$ with $x$ present. There are at most two marks missing $y$, so $q\le8$. The small fibre forces size five. The present point $x$ cannot be a leaf, since its center would also be in the row and its full distance from $x$ is at most seven, contradicting the Hamming bound above. If $y$ is a leaf with center different from $x$, its center cannot be in the row for the same reason. Replace $y$ by that center, which is still adjacent to $x$.

We now have either two maximal points or a center and its own leaf. In either case exactly one mark contains $x$ and misses $y$. Hence $q=7$ and the ordinary difference is six. Project the family of rows missing both points onto the exterior of $A$. Its image is a union-closed family $E$ containing the empty set. There are at least 83 rows missing both, and each exterior corresponds to a different image under union with $A$. Therefore

$$
6\le |E|\le7
$$

by the fibre capacities $3,16,16,\ldots$.

Some exterior point $z$ occurs in at least half the members of $E$. For completeness, identify repeated columns in $E$ and delete zero columns. If $p$ distinct columns remain, a column maximal under support inclusion occurs in the top and in all $p-1$ other maximal omissions, so has degree at least $p$. Since $2^p\ge6$, only $p=3$, $|E|=7$ needs a further argument. That family is the three-cube with one row removed. Since the top remains, a point missing from the removed row has degree four.

At most three exterior patterns omit $z$, one of which is empty. Thus at most $3+2\cdot16=35$ rows missing both omit $z$. For two maximal points no mark misses both, so at least $83-35=48$ ordinary rows have the singleton trace $z$ on $x,y,z$. For a center and its leaf, at least 90 rows miss both and at most one is marked, giving at least 54. Check `exterior` gives $G\ge1374$ for either possibility, a contradiction. This proves the claim.

### Reproduction

Run `python3 -B verify179.py` with assertions enabled. The file `checks.txt` records counts and lower bounds. All loops use integers or rational arithmetic. For the two triple checks, split each pair cell into counts with the third bit absent and present. The latter counts in mask order are $(z,u,w,t)$. The leaf check fixes their sum to the leaf degree, while the exterior check imposes $z\ge48$ and sum at most $k$. No other triple restrictions are needed. The ordered OR histogram is computed by squaring subset sums followed by Möbius inversion.

To enclose $\log r$ for $r\ge1$, write $r=2^e s$ with $1\le s<2$. For $s$ and for 2 use the first ten terms of $2\sum_{j\ge0} t^{2j+1}/(2j+1)$ with $t=(s-1)/(s+1)$. The omitted tail is at most $2(1/3)^{21}/(21(1-1/9))<10^{-9}$. Rounding down to multiples of $10^{-9}$ and adding $2\cdot10^{-9}$ for the upper bound therefore encloses each logarithm. The code uses lower bounds for the positive terms and upper bounds for the subtracted terms before taking the integer floor.
