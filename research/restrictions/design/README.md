# A design on the rows meeting a longest line

[Previous proof](../height_triple.md) · [Exact checker](check.py) · [Output](checked.txt)

**Research draft for independent review.** Under the reductions of the previous proof, a strict counterexample at nonempty height at most seven containing a three-element member has at most **9,289 members** and **137 distinct nonzero columns**. For each triple, some exterior point is missed by at most **130** nonempty members disjoint from that triple. The previous limits were 11,017, 162 and 154. This leaves smaller cases and families without triples open.

The useful step is to build a matrix from the two-point rows forced by a long line. Among 2,321 integer profiles reaching the matrix comparisons, the rank test excludes 206. All 206 also fail a simple bound on the number of entries in the blocks. Counting pairs in the matrix excludes all 2,321. The improvement also uses the trace and triple estimates below.

## 1. Range and inherited bounds

Use the [notation and hypotheses of Sections 1–3](../height_triple.md#1-inputs-and-notation). In particular the complements of the nonempty members disjoint from a fixed triple, on the classes of exterior points, give an intersection-closed family $\mathcal G$ of $N$ rows on $r$ classes. Its bottom is empty and the maximum rank is three. Write $u$ for the minimum class degree and $I$ for the total size of its rows. We exclude $131\le u\le154$. The earlier proof excludes $u\ge155$.

Here $1+\binom{16}2<u$, so $r\ge17$. The count of missing singletons $k_0$ is at most 13 because $14u-\binom{14}2>13u$. We can use $k_0\le k$, where $k=0$ for $r<u$ and otherwise
$$
 k=\min(13,\lfloor(N-r+77)/(u-1)\rfloor).
$$
This follows by counting the supersets of nonsingleton point closures as in the previous proof.

Let $\ell$ be the maximum length of a line (rank-two row). The earlier proof that $\ell\le r/2$ still works. For $r\ge52$ use $26(1-23/44-1/u)>12$. The case $r=17$, $\ell=9$ would force $N\ge u+8(u-9)>\sum_{j=0}^3\binom{17}j$. In the other cases with $r<52$ a longer line would have $\ell\ge10$ and at most $\ell$ supersets including itself. Retain the upper bound $-18$ on the sum of costs $P$ outside the empty base. Each of the $b$ supersets costs at least $-24$ and each other row at least $2-18/\ell$. Thus $(2-18/\ell)N\le(26-18/\ell)b-18$ and
$$
 (2-18/\ell)\big[u+(\ell-1)(u-\ell)\big]\le26\ell-36.
$$
The checker excludes these lengths. In the earlier rectangle test the monotonicity step $3N\ge4b$ follows from $N\ge2b-13$ and $N\ge131$, where $b$ counts the supersets of the chosen line. These observations justify reusing the earlier estimates in the extended range.

## 2. Traces and integer secants

Put $H_0=\sum_{Y\in\mathcal G}(2|Y|/r-1)_+$. For $z=s/r>1/2$ with integer $s$ we have $z(z-1/r)\ge 2/9$, using $s\ge9$ when $r=17$. Summing the second generating-triple estimate in the previous proof gives $H_0\le9$, since $z(z-1/r)(z-\ell/r)\ge(2z-1)/9$ and $6\binom r3\le r^3$.

For any upper bound $H$ on $H_0$ the same trace costs as in (5) there give $I/r\ge B$, with
$$
 B=\max\left(u,\min\left(\frac{N+12-3H}{6},
 \frac{2N+40-8H+(22-30/r)(13r/14-k)}{18}\right)\right).
$$
The two alternatives distinguish absence and presence of a global exception. For $17\le r\le42$ all singletons occur. In the exception branch let $z=\lfloor(r-1)/14\rfloor$ and let $A$ count the rows meeting the set of at most $z$ classes wholly contained in the exceptional base. In addition to $A\le z(1+\binom r2)$ we have $A\le I-(r-z)u$ by counting incidence in those classes. Substitute both bounds separately in the projection estimate (6) with $H$ initially nine,
$$
 48I/r\ge 24N+18-8H-22A.
$$
Take the maximum of these two lower bounds and the exception term before comparing with the other branch.

After deleting the empty row and all singleton rows, the remaining rows have count at most $M=N-r+k-1$ and total size at least $J=r(B-1)$. For any integer $h\ge2$ their sizes $s$ satisfy
$$
 (s-1)(s-2)=(h-1)(2s-h-2)+(s-h)(s-h-1).
$$
The last term is nonnegative. Thus the first generating-triple estimate forces
$$
 R=2\binom r3-(h-1)(2J-(h+2)M)\ge0.
$$
The checker takes $h=\lfloor J/M\rfloor$. In the short range we round the lower bound on $I$ up to an integer, after rounding the last projection bound down to a multiple of $1/1008$ on the first pass. When $r>2h+2$, we also have
$$
 (s-h)(s-h-1)\ge r(r-2h-2)(2s/r-1)_+.
$$
For $2s>r$ replace the left side by the smaller $(s-h-1)^2$ and complete the square, leaving $(s-r+h+1)^2$. Hence we can replace $H$ by $\min(H,R/[r(r-2h-2)])$ and repeat the secant test once.

To bound $\ell$ from below retain $6\binom r3$ in place of $r^3$ in the last two inequalities of (4) in the earlier proof. Write $a=(B-1)/M$ and $c=(r-1)(r-2)/r^2$. For $a>1/r$ the second inequality gives
$$
 \ell/r\ge z=a-\frac{c}{(B-1)(a-1/r)}.
$$
When $z>1/r$ the third permits replacing $z$ by the maximum of its previous value and
$$
 \frac{B-1-c/[3(z-1/r)^2]}{M}.
$$
These substitutions use the lower bound on total size and upper bound on count, with positive factors whenever the inequality is needed. After up to five updates take $L=\lceil zr\rceil$.

## 3. Rows meeting the line

Fix a longest line $W$. Write $b$ for its number of supersets including itself. Its strict supersets have disjoint nonempty increments. Thus $b\le b_+=r-L+1$. In every profile reaching this test $10\le L\le r/2$ and $b_+<u$. All points $x\in W$ have singleton rows, since otherwise their closures must equal $W$ and their degrees would be $b$.

Every row outside the $b$ supersets misses $W$ or meets it at one point. At least $r-\ell-k+1$ rows miss it, including the empty row. For each $x\in W$ at least $u-b$ rows meet it just at $x$. Thus the surplus
$$
 S=N-b-(r-\ell-k+1)-\ell(u-b)
$$
is nonnegative. Its upper bound $H$ is the same expression with $\ell,b$ replaced by $L,b_+$. Indeed
$$
 H-S=(\ell-L)(u-1-b_+)+(\ell-1)(b_+-b).
$$
Reject $H<0$. Otherwise $b\ge b_-=b_+-\lfloor H/(L-1)\rfloor$ and $\ell\le\ell_+=L+\lfloor H/(L-1)\rfloor$ because $b_+-b\ge\ell-L$.

Let $D$ be the outside points $y$ with $W\cup\{y\}\in\mathcal G$. The disjoint increments give
$$
 |D|\ge d=\max(0,2(b_--1)-(r-L)).
$$
Whenever $Y\cap W=\{x\}$ and $y\in Y\cap D$, intersection forces $\{x,y\}\in\mathcal G$. This pair has rank two since $\{x\}$ occurs.

Build one block for each $x$. Its $A_x$ rows are all these forced pairs and its $B_x$ columns are the remaining members meeting $W$ at $x$, excluding $\{x\}$ and the forced pairs. The entry at $(\{x,y\},Y)$ is $1$ if $y\in Y$, and zero otherwise. Take the block diagonal sum. Two distinct columns share at most one nonzero position. Otherwise two distinct members would intersect in a strict superset of a rank-two pair. Both members already have maximum rank three, making this impossible.

Put $A=\sum A_x$ and $C=\sum B_x$. Counting the disjoint rows, supersets and singleton rows in $W$ gives
$$
 A+C\le T=N-b_--r+k-1,\qquad A_x+B_x\le P+1,\qquad P=u-b_-+H-2.
$$
The second inequality uses at most $u-b+H$ members meeting $W$ at a given $x$, including its singleton. Every column has at most $P$ nonzero entries.

For $y\in D$, at most one superset of $W$ contains $y$. Among rows missing $W$, at most its singleton and $H$ further rows contain $y$. Subtracting the forced pairs themselves costs at most $T$ incidences. Hence the number of nonzero entries is at least $E=d\max(0,u-H-2)-T$. For a second bound let $v$ be the total size of the nonempty nonsingleton rows disjoint from $W$. There are at most $H$ of these. Pad with zeros to $H$ rows. For $H>0$ apply Jensen to the convex function $s(s-1)(s-\ell_+)_+$ on $s\ge0$. By the second generating-triple estimate its sum is at most $6\binom r3$. Consequently either $v\le H\ell_+$ or
$$
 v(v-H)(v-H\ell_+)\le 6H^2\binom r3.
$$
The checker finds the largest allowed integer $v_*\le rH$ by bisection, using zero when $H=0$. Replace $E$ by the maximum of its previous value and $d(u-2)-T-v_*$.

## 4. Three tests on the same matrix

The number of rows satisfies $A\le A_*=T-\lceil E/P\rceil$. Reject $A_*<0$. For $2\le h\le P$ with $(h-1)T<E$ at least
$$
 n=\left\lceil\frac{E-(h-1)T}{P-h+1}\right\rceil
$$
columns have size at least $h$. The [design rank inequality, target 508](https://github.com/kolinhuang0427/open-math-results/blob/313fcff443d5470f67193aefae7e4f8baecf1ca0/targets/barak-1009.4375-design-matrix-q-indep/PROOF.md) requires
$$
 n h^2\le A_*(h^2+n-1).
$$
For this binary instance a short proof suffices. Choose $n$ such columns and normalize to unit length. Their Gram matrix has trace $n$ and off-diagonal entries at most $1/h$ in absolute value. Cauchy–Schwarz on its nonzero eigenvalues gives rank at least $nh^2/(h^2+n-1)$.

A block has at most $A_x B_x\le(P+1)(A_x+B_x)/4$ entries, so $4E\le(P+1)T$. A stronger test counts unordered pairs in both directions. For a single block with dimensions $a,b$, sum $e$ and $t=a+b$, no pair of positions repeats among the columns or among the rows. Applying Cauchy–Schwarz to the column sums and then to the row sums gives
$$
 e^2\le b(e+a(a-1)),\qquad e^2\le a(e+b(b-1)).
$$
Adding yields $2e^2\le te+ab(t-2)$. For $t\ge2$, use $ab\le t^2/4$ to obtain $4e\le t(1+\sqrt{2t-3})$.

Write $p=u-b_--1\ge2$ and $w_x=(A_x+B_x-p)_+$. These excesses sum to at most $H$, since the baseline of $u-b$ rows meeting $W$ just at $x$ includes its singleton. The previous square root is at most $\sqrt{2p-3+2w_x}$, which works even for $t<2$ as those blocks have no entries. Summing and applying Cauchy–Schwarz with weights $t$, using $\sum t\le T$ and $t\le P+1$, gives the necessary test for $E>T$,
$$
 (4E-T)^2\le T\big[(2p-3)T+2(P+1)H\big].
$$

## 5. Replay and comparison

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The checker imports [the previous verifier](../check_height_triple.py) without modifying its proof or data. For $r\ge43$ it applies the earlier rectangle rule on $0\le r/u\le(23u-30)/(22u)$ and $1\le N/u\le13$. It bisects until a rectangle is rejected or has a single integer pair. Each distinct remaining pair gets the inherited rule again at exact endpoints before the new tests. The [output](checked.txt) separates short-range pairs, rejected rectangles and distinct refined points.

Of the 2,321 profiles reaching the three independent tests, 206 fail all three, 1,087 fail the block capacity and pair tests alone, and 1,028 fail only the pair test. The rank comparison adds no rejection beyond block capacity on this run. These are arithmetic profiles, with no assertion that any realize the earlier structural conditions.

Thus $u\le130$. The inherited inequalities give $m\le72u-71\le9289$ and at most $3+\lfloor(23u-30)/22\rfloor\le137$ distinct nonzero columns. The numerical certificate depends on the earlier structural reductions and the argument above.
