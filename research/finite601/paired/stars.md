# The cost of a second leaf

Research draft for independent review, 26 December 2026.

Use the [stable normalization](../../fifteen/reductions/README.md) on fifteen points. Write $x>y$ when the column of $x$ strictly contains that of $y$. Each nontrivial component is a star with one center $x$ and one or two leaves. Choose one leaf $y$ in each, keeping the choice fixed. Write $c_1,c_2$ for the numbers of centers with one and two leaves. For an odd size $m\ge601$ put
$$
 \delta_i=\frac{m-1}2-\deg(i),\qquad D_*=\sum_i\delta_i.
$$
Let $P_i$ consist of members $A$ missing $i$ for which $A+i$ is present. Write $r_i=|P_i|$. Each $r_i$ is at least five by the [directional lemma](../manuscript/main.tex). The sums of $r_i$ over centers and chosen leaves are denoted by $R_X,R_Y$.

## Counting both leaves

Every member containing $x$ but missing $y$ can be enlarged by $y$, by stability. The other members avoiding $y$ cannot be so enlarged. Therefore $r_y=\delta_y-\delta_x$. The map $A\mapsto A+x$ sends $P_x$ into $P_y$.

If $x$ has a second leaf $z$, the two maps
$$
 A\mapsto A+x,\qquad A\mapsto A+x+z
$$
give disjoint injections from $P_x$ into $P_y$. Indeed $A$ misses both leaves, and stability gives all four choices for the leaves above $A+x$. Thus both $r_y$ and $r_z$ are at least $2r_x$, and the three points contribute at least $3\delta_x+4r_x$ to $D_*$. In particular
$$
 R_Y\ge R_X+5c_2,\qquad
 D_*\ge R_Y+10c_2,\qquad
 D_*\ge5c_1+20c_2 .
$$

The maximum $M_x$ among members missing $x$ omits exactly $x$ and its leaves. It belongs to $P_x$ by taking the union with the upper member of any $x$-edge. Only $x$ can be adjoined separately to $M_x$. Thus the counts $c_1,c_2$ are fifteen times the probabilities that the first deletion gives a maximum of size 13 or 12 respectively. At rank 13 the total number of addable centers with exactly one addable point is $c_1$. At rank 12 it is at least $c_2$. A center with two leaves also gives a member $M_x+x$ of size 13 with its chosen pair split, two addable points and at least one removable point.

## How small bases use the remaining edges

For each chosen pair $(x,y)$ consider $P_x$ or $P_y$. Call the chosen direction $i$. Take $A\in P_i$, and put $b=|A|$ for $i=x$ and $b=|A|-1$ for $i=y$. Let $Q_x$ be the family of members missing $x$. It has at least 301 members. Taking the union of both endpoints with any $B\in Q_x$ shows that $A\cup B\in P_i$, since $B$ misses both $x$ and $y$.

Let $C_b=1+\sum_{j=3}^b\operatorname{cap}(j,b)$, using the [local rank bounds](../../finite203/companions/Frankl-deletion.md). At most $C_b$ choices give $A\cup B=A$, since $B$ must lie in $A\setminus\{x\}$. Every other image has at most $2^b$ preimages, since only membership within those $b$ points can vary. So at least
$$
 H_b=\max\{0,\lceil(301-C_b)/2^b\rceil\}
$$
members of $P_i$ strictly contain $A$. For $b=2,3,4,5,6$ the values are $75,38,19,10,5$. Also, if $d$ points are separately addable to $A$, then all subsets of the $d-1$ others can be adjoined while retaining the edge. This gives at least $2^{d-1}-1$ strict supersets.

At most $r_i-5$ members of $P_i$ can have five or more strict supersets in $P_i$. To see this, choose a maximal such member. Its five strict supersets do not have the property. If there is no such member, use $r_i\ge5$. This bounds the count qualifying by either of the two tests simultaneously.

There is also a weighted estimate on any interval of ranks between 3 and 6 for a center, or 3 and 7 for the chosen leaf. Put $b_0$ equal to the largest corresponding value of $b$. If $p$ members of $P_i$ are in the interval and $p>0$, a largest one has at least $H_{b_0}$ strict supersets outside the interval. Let $B$ be the sum of the rank caps over the interval on 13 points for the center, or 14 for the leaf. Since $p\le B$ and $H_{b_0}\ge5$,
$$
 (B+H_{b_0}-5)p\le B(r_i-5).
$$
This also holds for $p=0$. Sum the estimates separately over centers and over chosen leaves.

## Following an edge through the center

Use the [marked counts](../../fifteen/reductions/marked-intervals/README.md). Tag 312 counts addable centers and 315 counts split chosen pairs. Under the map $A\mapsto A+x$ from $P_x$ to $P_y$, the number of addable points cannot decrease. Every other mark persists by closure and $y$ becomes addable. At least one point is removable from the image. This proves the upper-tail comparison at consecutive ranks in [the generator](stars.py).

For the reverse comparison let $B$ have rank $b$, with $t$ removable points, $h$ centers present, $z$ split chosen pairs and $v$ removable chosen leaves. The chosen pairs occupy $2h-z$ points of $B$. Removing a center is possible only if its chosen leaf is absent. At least
$$
 t-(b-2h+z)-v
$$
removals must therefore be centers, counted with their split pair. Each gives a preimage in the preceding rank with no more addable points than $B$. Sum over $B$ with at least one removable point and between one and $k$ addable points. These are the remaining rows of the generator.

The [example check](star_examples.py) evaluates the counts on ten stable families, including one with a single leaf and one with two leaves where the center has exactly five edges. For the two comparisons using strict failure it checks the signed values as identities. The examples do not have to be counterexamples. Run the check from this directory.

~~~bash
python3 -IB star_examples.py | diff -u star_examples.txt -
~~~
