# Counting all marked intervals and tracking frequency deficits

Research draft for independent review · 12 December 2026

**Result.** Suppose a strict counterexample exists on at most fifteen points. In the normalization of the [marked deletion proof](../marked-deletion/README.md), a smallest one has odd size $m$ at most **1,553**. If the normalized family contains no triple, $m$ is at most **1,407**. The previous ceilings were 1,633 and 1,495. The [lower bound of 245](../../../finite203/companions/Frankl-245-on-15-points.md) leaves the fifteen-point problem open.

Two certificates suffice for this update. The input bounds, their mathematical assumptions and their earlier checks remain necessary. The claims concern a normalized minimum. In particular these ceilings do not apply to an arbitrary nonminimal failure. All results are proposed for independent mathematical review.

## 1. Simultaneous extensions of every size

Keep the notation, probabilities and inequalities of Sections 1–5 of the [previous calculation](../marked-deletion/README.md), including the [normalized upper bound](../../../finite203/companions/Frankl-normalized-upper.md) and the [recursive deletion system](../../../finite203/companions/Frankl-deletion.md). A history $p$ reaches the principal ideal inside a present $k$-set $K$. Every expectation includes the history indicator. In the code, the parameter `m` in constraint generators denotes the minimum allowed nonempty rank $s$, either three or four. The symbol $m$ here denotes the number of members.

For a present $a$-set $A$ let $D_A=\{x\in K\setminus A:A+x\in\mathcal F\}$, and write $d=|D_A|$ and $r=k-a$. These directions are required by every minimal omission witness of $A$. Let $W_{i,t}(A)$ count present $B\supseteq A$ with exactly $t$ points of $D_A$ and $i$ other points in $B\setminus A$. In particular
$$
 W_{0,t}(A)=\binom dt,\qquad
 W_{i,t}(A)\le\binom dt\binom{r-d}i,\qquad
 tW_{i,t}(A)\ge(d-t+1)W_{i,t-1}(A)\quad(t\ge1).
$$
For the last inequality, add any unused marked direction by union with its immediate extension. The larger set can have at most $t$ preimages. At $i=t=1$ one has
$$
 W_{1,1}(A)=\sum_{x\in D_A}(d_{A+x}-d+1),
$$
since the other $d-1$ marked directions remain available at $A+x$. At $(i,t)=(2,0)$ this is exactly the earlier count $g_A$ of covers at distance two.

For $j=i+t\ge2$, average $W_{i,t}(A)/\binom rj$ over uniform $A$, using zero for absence or a different mark count. Call this $V_p(i,t,d)$. Equivalently sample a uniform $B$ of size $a+j$, then a uniform $a$-subset $A$ of $B$, and require both to be present with the indicated counts. The entries with $i=0$ follow from the mark histogram. Summing all admissible types recovers the membership probability $M_p(a,a+j,a)$. The new entries have tag 308, reusing tag 306 for $(2,0)$.

Deletion outside $B$ leaves both endpoints present in the new largest member. Of the $k-a-j$ points available to delete, $d-t$ are marked at $A$. Deleting any one of those changes $d$ to $d-1$, and deleting any other leaves it unchanged. The number of marked directions inside $B$ stays $t$. Consequently
$$
\begin{aligned}
 \binom{k-1}{a+j}\big[(r-i-d)V_p(i,t,d)+(d+1-t)V_p(i,t,d+1)\big]
 = (r-j)\sum_{b=a+i+d}^{k-1}\binom b{a+j} V_{pb}(i,t,d).
\end{aligned}
$$
The factor counting $a$-subsets in each $B$ cancels. The lower limit allows space for the $d-t$ marks outside $B$. The code uses the interval variables from $k=12$ up and the recurrence when every needed child has size at least 12.

## 2. Charging the loss of a mark

A center is a point whose incidence column properly contains another column. The normalized order consists of stars with at most three centers and at most two leaves per center. Choose one leaf per center. The chosen pairs are disjoint. A missing center forces its leaves to be missing. Stability allows adjoining a missing leaf whenever its center is present.

At the root, let $l$ be the number of centers missing from $A$ and $u$ the number of those centers belonging to $D_A$. The missing centers and their chosen leaves consume $2l$ exterior positions, of which only $u$ can be marked. In particular
$$
 2l-u\le r-d,\qquad l-u\le\lfloor(r-d)/2\rfloor,\qquad u\le\min(3,d,r-d).
$$
On deleting a missing center, the surviving $A$ loses one mark precisely when that center was marked. The leaves removed at the same step cannot be marked. Deleting a center gives a first child of size 12 or 13, and only such deletions give these sizes.

Let $L_d,U_d$ denote sums of $l,u$ over present $a$-sets with $d$ marks, and let $H_{p}(a,1,d)$ be the probability for a uniform $a$-set to be present with $d$ marks. Then
$$
 L_d-U_d+U_{d+1}=15\sum_{b=12,13}\binom ba H_{(15,b)}(a,1,d). \tag{1}
$$
Use zero for impossible terms and the history probability for its top with zero marks. The code stores $U_d/(3\binom{15}a)$ as tag 309. Summing $L_d$ over $d$ counts missing centers, also obtained by testing whether each exterior point has an absent complement. Moreover a marked center $x$ at $A$ has $d_{A+x}\ge d$, since at least one new leaf is addable. The edge counts in the earlier calculation therefore bound $U_d$.

Write $D=(m-1)/2$ and $\delta_i=D-\deg(i)$. A chosen pair $(x,y)$ is split when $x$ is present and $y$ absent. Its number of splits is $\delta_y-\delta_x$. Each marked center gives a split by adjoining the center, injectively for that pair. Thus $\sum_{a,d}U_d\le\sum_i\delta_i$. This turns a frequency bound into a restriction on the distributions of marks after deletion.

## 3. Predecessors and split rows

Let $t$ now denote the immediate predecessor count at $A$. This count is unchanged under every deletion outside $A$. Thus the mark histogram recursion in the earlier proof holds with each term weighted by $t$ or $t(t-1)$ as well. The first moment is given by the incoming edge counts, and the second by the earlier tag 303. In particular (1) holds with the same weights.

For each root class $(a,d,t)$ record its population and the sums over its members of $l,u,h,z,v$. Here $h$ counts centers present, $z$ counts split chosen pairs and $v$ counts removable chosen leaves. Tag 310 stores the population divided by $\binom{15}a$. Tags 311 through 315 store the sums for $l,u,h,v,z$, respectively, divided by $3\binom{15}a$. In particular [the generator](pred.py) and [the direct count](audit.py) use 314 for removable chosen leaves and 315 for split chosen pairs. The predecessor count ranges from zero to the inherited local cap $c(a-1,a)$, or zero at the minimum rank. Its first two factorial moments and the total at each $d$ must agree with the earlier tables. The total of $h$ at each rank counts points in a member whose complements are absent.

In addition to the preceding bounds use
$$
 h+l\le3,\quad z+v\le h,\quad z+u\le d,\quad v\le t,\quad 2h-z\le a,
 \qquad t\le a-2h+2z+v.
$$
In the last inequality there are $a-2h+z$ points outside the chosen pairs. Of the chosen pair positions, only split centers and the $v$ removable leaves can be removed. In particular $h-z-v\le\lfloor(a-t)/2\rfloor$. By stability, splits at rank $a-1$ correspond bijectively to removable chosen leaves at rank $a$, counting the pair as well as the member. The total number of split incidences is at most $\sum_i\delta_i$.

Every nonempty member meets at least three star components, counting isolated points as components. Otherwise joining that member injects rows missing the one or two component roots into rows containing them, contradicting strict deficiency. Hence $h-z\le a-3$. If a member $A$ of rank $a$ splits $(x,y)$, join it to all members missing $x$. At least $(m+1)/2$ inputs miss $x$, and they also miss $y$. Each image is split and has at most $2^{a-1}$ preimages, since only the input positions in $A$ other than $x$ can vary. Thus there are at least $\lceil(m+1)/2^a\rceil$ splits at this pair. At most $c(a,14)$ of them can have rank $a$, as they miss $y$. Multiply the rank-$a$ split count by $\lceil(\mathrm{lo}+1)/2^a\rceil$ and bound the product by $c(a,14)$ times the total split count. Summing over chosen pairs remains valid, including pairs without a rank-$a$ split.

## 4. Deficits counted on both sides of each point

Let $c$ be the number of centers, $N_a$ the rank counts and $Y$ the set of chosen leaves. Use the directional five-edge bound from the normalization. Every chosen leaf has deficit at least five because its center has at least five upper endpoints missing that leaf. Define
$$
 e_i=2\delta_i-10\mathbf1_{i\in Y}\ge0,\quad W=\sum_i e_i=\sum_b(15-2b)N_b-15-10c,\qquad c=15-N_{14}.
$$
The scalar $W$ allows the rank counts to be weighted by residual deficits. The product $N_a N_b$ is simply the total ordered rank pair count over intersections.

Write $B_a$ for the sum of $h$ and $S_a$ for the sum of $z$ from Section 3 at rank $a$. Then $B_a-S_a$ is the total number of chosen leaf incidences there. Let $P_{abj}$ be the number of ordered pairs of ranks $a,b$ meeting in $j$ points. We have the exact identities
$$
 I_a=\sum_{|A|=a,\ A\in\mathcal F}\sum_{i\in A}e_i
 =-aN_a+\sum_{b,j}(a-2j)P_{abj}-10(B_a-S_a),\qquad
 O_a=WN_a-I_a.
$$
Both are nonnegative. In particular a pair table cannot place zero total deficit inside all the rows that contain chosen leaves.

For each $i$, the members missing it and the members containing it after erasure form two union-closed families on the other fourteen points. The weighted rank counts for the first are $O_a$ and for the second $I_{a+1}$. Apply the immediate predecessor inequality to each, along with binomial bounds on their rank counts. For the first use the inherited local caps as well. At least eleven 14-sets contain any specified point, so $I_{14}\ge11W$. Finally
$$
 W\le\sum_a(O_a-I_a)=\sum_i e_i(1+e_i+10\mathbf1_{i\in Y})\le11W+W^2.
$$

The remaining rows in `deficits.py` multiply rank inequalities by each of $3-c,c,W$. These inequalities include the size bounds, total incidence cap, $N_{14}\ge12$, nonnegativity and the local caps. Counting rank-$a$ members in all $b$-sets gives
$$
 \binom{15-a}{b-a}N_a\le c(a,b-1)\binom{15}b+
 (c(a,b)-c(a,b-1))N_b,
$$
where $c(a,b)$ denotes the earlier local capacity. Also use $c,3-c\le3$, $(c-t)(c-t-1)\ge0$ for $t=0,1,2$ and $W^2\ge0$. Every product here has degree at most two in the rank counts.

## 5. The numerical certificates

Use the signed combination of integer linear rows and Gram squares in Section 5 of the [marked deletion proof](../marked-deletion/README.md). Retain the multipliers of the size bounds and support the root rank square by the stored integer vector as there. We slightly sharpen its last step. In the notation of that section, let $b=N_{14}$ and $t=N_3$. Take $\beta=\min_{4\le a\le13}w_a$. Instead of bounding the whole interior contribution by $\beta(m-2)$, use
$$
 \beta(m-2-b-t)+w_{14}b+w_3t,
$$
where the triple term vanishes for $s=4$. This uses $12\le b\le15$ and $0\le t\le7$ if triples are allowed. At fixed $m$ the resulting expression is affine in the two counts, and at each corner it is concave in $m$. Thus positivity at the endpoints and corners rules out the full interval. No intermediate size needs its own search.

| Minimum allowed nonempty rank | Size bounds used | Unadjusted rational bound below | Excluded interval | Remaining odd ceiling |
|---|---|---|---|---|
| 3 | 1100–1633 | 1570.688 | 1555–1633 | 1553 |
| 4 | 1000–1495 | 1430.833 | 1409–1495 | 1407 |

Smaller sizes already meet the respective upper bounds. Together with the earlier minimum-five exclusion, a normalized minimum must contain a triple or a four-set. Above 1,407 it would have to contain a triple.

## 6. A separate result on canonical omissions at 245

The [canonical normal forms argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/af828267cd7a7c44d8a87d156d3dc92b8de2e4b6/research/full-conjecture/normal-forms/README.md) chooses one omission witness per row by a common ordering of point labels. Its collection $K$ is a downset, meaning closed under taking subsets. Each of the fifteen letters occurs in at least five witnesses by the full edge argument. We sharpen the upper bound of 900 on the sum of their cardinalities to **886**. This refinement is independent of the two size certificates.

For an unrestricted downset of size $m$, let $U(0)=U(1)=0$ and use
$$
 U(m)=\max_{1\le r\le m/2}\{U(m-r)+U(r)+r\}.
$$
Splitting at any used letter proves this upper bound on rank sum. The lower section omits the letter, and the upper section contains it and is counted after erasure. The latter is contained in the former. To bound the contribution to rank sum of only $k$ specified letters in a downset of size $r$, partition according to all the other letters. Each nonempty part is a downset on the $k$ letters. Hence the contribution is at most
$$
 P(0,k)=0,\qquad P(r,k)=\max_{1\le i\le\min(r,2^k)}(U(i)+P(r-i,k)).
$$

In a downset using $n$ letters, maintain lower bounds $F_j$ on the sum of the frequencies of **every** choice of $j$ letters. Start with $F_j=5j$. Split at a least frequent letter of frequency $r$. For any $j$ remaining letters their frequencies before the split sum to at least $jr$ and also at least $F_{j+1}-r$. The upper section can account for at most $P(r,j)$ of this sum. Thus the lower section inherits
$$
 F'_j=\max(jr,F_{j+1}-r)-P(r,j).
$$
If the target on total rank is $T$, the lower section also needs total rank at least $\max(T,F_n,nr)-r-U(r)$. The recursion retains all possibilities, using $r\ge\max(1,F_1)$, $2r\le m$ and $nr\le U(m)$. The routine `basic` uses the earlier bound obtained by retaining just a minimum letter frequency. The lower section there has minimum at least $\lceil r/2\rceil$ by containment of the upper section. The [projection loss argument](triangle.md) shows that at least $3k$ canonical sets meet any $k$ letters. Each recursive step keeps only the lower section, so with $n$ letters remaining we discard sizes above $245-3(15-n)$. The test at $T=887$ has no possible path.

For a strict failure each point is missing from at least 123 rows. In the notation of the normal forms argument, if $b_i$ counts canonical witnesses containing $i$, the remaining omissions at point $i$ give at least $123-b_i$ distinct boundary sets that normalize by deleting $i$. The same boundary set cannot normalize by deleting two different letters. Therefore there must be at least $15\cdot123-886=959$ such sets for every order. This is a necessary condition. It does not exclude 245.

## 7. Verification

Run from this directory with Python 3.10 or later and assertions enabled. The standard library suffices.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
python3 -IB endpoints.py
python3 -IB normal.py
~~~

The first program checks the two signed combinations exactly. The second exercises the local laws on explicitly constructed stable families with one, two and three centers. It omits global strict-deficiency assumptions for those examples. It also compares the product formulas of Section 4 with direct signed counts even when the signs need not be those of a counterexample. The third separately checks the endpoint calculation on the vertices of the rank count simplex with the stated triple and coatom ranges. The last checks Section 6. As with the earlier proofs, the software checks require the accompanying mathematical argument, including its stated dependencies.
