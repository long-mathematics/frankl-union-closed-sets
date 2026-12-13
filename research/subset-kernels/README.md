# Weighted subset kernels and a lower bound of 231 sets

[Research log](../ongoing.md) · [Quadratic tilt](../finite203/tilt/) · [Design matrices at height seven](../restrictions/design/) · [Exact replay](#5-replay)

**Research draft for independent review.** The new computation rules out strict failure at every odd size from 203 through 229 with the empty set present and at least sixteen distinct nonzero columns. With the [earlier results on smaller grounds](#4-from-the-tilt-comparison-to-the-size-bound), a counterexample to Frankl's conjecture would need **at least 231 distinct sets**. The case of 231 sets remains open. The submitted 203-set paper and its certificates are unchanged.

The gain comes from optimizing a quadratic expression in the distances between active columns. The optimizing distribution can concentrate on a few columns. Applying a weighted Gram inequality to this new distribution bounds its mean pair distance and gives a stronger test on triangles.

| Test | What changes |
| --- | --- |
| Averaging out the point labels | On 15 through 18 points the proposed unit-scale kernel is already a nonnegative combination of the full rank Gram inequalities. |
| Keeping a point label | An exact pair table passes the unmarked Gram test and fails the marked test by $1/3$. |
| Tilted columns | Of 209 parameter boxes, 125 pass before the triangle step. Of the remaining 84, the earlier triangle table handles 22, the new triangle constraints without projection handle another 25, and the projected bound handles the final 37. |

The last comparison holds for the same planes, meshes and stored triangle thresholds. It measures this certificate's use of the projection. It does not imply that any particular method is necessary in every proof.

## 1. The subset kernel in the rank model

The starting point is the equal-layer Gram construction in [Open Math target 41](https://github.com/kolinhuang0427/open-math-results/blob/313fcff443d5470f67193aefae7e4f8baecf1ca0/targets/riener-2605.25743-conjHermite/PROOF.md). On any finite ground take nonnegative measures $w,v$ and $t\ge0$. For arbitrary subsets define
$$
 K_t(A,B)=\frac{w((A\cup B)^c)}{1+t v(A\triangle B)/2}. \tag{1}
$$
The numerator is the Gram matrix of weighted complement indicators. For the reciprocal, integrate $\exp(-st v(A\triangle B)/2)$ against $e^{-s}ds$ on $[0,\infty)$. At fixed $s$ the matrix is a tensor product of two-by-two correlation matrices with off-diagonal $\exp(-st v_i/2)$. Take a principal submatrix, integrate and use the Schur product theorem. This proves positive semidefiniteness, including unequal row sizes and different measures for the numerator and distance.

Use the ordered residual pair counts $Y_{abu}$ of the [rank model](../../entropy/finite/rank-entropy/verify.py). If the two sizes are $a,b$ and their union has size $u$, put $Y^{00}_{i,abu}$ for the number of these pairs both missing $i$. For any real vector $x$ and counting measure $v$,
$$
 \sum_{a,b,u}\frac{2x_ax_b}{2+t(2u-a-b)}\sum_i w_iY^{00}_{i,abu}\ge0.
$$
The [row generator](kernels.py) accepts rational prices in the existing `Rows` format. It uses the original $Y$ variables for uniform weights by $\sum_i Y^{00}_{i,abu}=(n-u)Y_{abu}$. For other weights the marked counts must be available. In particular a single specified point cannot be recovered by assigning the same fraction of every orbit to it.

**What the full Gram cone already contains.** Let $G_l(a,b,u)$ be the repository's `gram` function. On each pair of ranks $3\le a,b\le n-2$ solve the square system in $u$,
$$
 \frac{2(n-u)}{2+2u-a-b}=\sum_{l=0}^{\min(a,n-a,b,n-b)}
    M_l(a,b)G_l(a,b,u).
$$
The [exact check](kernels.txt) reconstructs all 3,215 ordered orbit values for $15\le n\le18$ and verifies every coefficient matrix $M_l$ is positive semidefinite by rational elimination. Congruence by $\operatorname{diag}(x)$ preserves this. Decomposing each matrix into weighted outer products gives the old Gram directions. A particular finite list of directions can still miss one of these combinations.

**An example with a marked point.** On 15 positions take four 4-sets sharing one common point with disjoint triples, and add their four extensions by the same new point. The ordinary $Y$ table comes from actual subsets. Split each orbit formally according to the two bits at one marked point. Give the eight rows two zeros and two ones at each rank. The following counts use ordered endpoints, transposing for reversed ranks.

| $(a,b,u)$ | 00 | 01 | 10 | 11 |
| --- | ---: | ---: | ---: | ---: |
| $(4,4,4)$ or $(5,5,5)$ | 2 | 0 | 0 | 2 |
| $(4,4,7)$ or $(5,5,8)$ | 2 | 4 | 4 | 2 |
| $(4,5,5)$ | 4 | 0 | 0 | 0 |
| $(4,5,8)$ | 0 | 4 | 4 | 4 |

Share the remaining orbit totals equally among the other fourteen marks. All counts are nonnegative, consistent with endpoint margins and the four orbit totals. With $x_4=1,x_5=-1$, the unmarked quadratic form at scale one is $115/3$. The marked form at zero is zero. At scale one it is $2(2+2/4)-2(4\cdot2/3)=-1/3$. This is a separation in the stated marginal relaxation. The marked table cannot come from actual sets, and the example makes no feasibility claim for the full Frankl model.

## 2. A projection on the active columns

Use the [quadratic tilt setup and notation](../finite203/tilt/README.md#2-a-law-that-keeps-the-second-moment). In brief, $S(X)$ is the score of a row under the optimizing weights $w_i$ on maximal columns. The tilted law $\nu$ is proportional to $\exp(-1.65S-2.5S^2)$ on the $m$ rows. The active columns $A_i$, regarded now as subsets of the row space, all have $\nu(A_i)=p$. Write $q=1-p$, $W=E_\nu S^2$ and
$$
 d_{ij}=\tfrac12\nu(A_i\triangle A_j),\qquad D=\max_{i,j}d_{ij}.
$$
Let $T$ be $d_{ij}$ under two independent draws with weights $w$. For independent rows $X,Y$ of law $\nu$ and their union $Z$, the earlier argument gives
$$
 E T=p-W,\qquad E S(Z)^2=p^2+2qW+E T^2. \tag{2}
$$
The observation we need applies to **every** probability vector $z$ on these columns,
$$
 \sum_{ij} z_i z_j d_{ij}\le pq. \tag{3}
$$
In (1) use $w=v=\nu$, $t=0$, and include the empty subset of the row space as an extra index. The kernel on active columns is $q-d_{ij}$. Project away the constant vector to obtain the positive semidefinite matrix with entries $pq-d_{ij}$. Equivalently the slack in (3) is $\operatorname{Var}_\nu(\sum_i z_i\mathbf1_{A_i})$.

There is also a positive-scale proof on the new triangle boxes. Here $p\ge0.375$, $D\le0.350$ and $m\le229$. Discard the atom corresponding to the empty family member from both measures in (1). Its mass is at least $1/m$ since its tilt factor is maximal. The remaining measure has mass $s\le1-1/m$ and unchanged column masses and distances. Put $b=s-p$. At $t=1/200$, project off the vector for the empty subset of this reduced row space. The kernel on the columns is $(b-d_{ij})/(1+td_{ij})$. The projection gives
$$
 \frac{1+tb}{1+tD}\sum_{ij}z_i z_jd_{ij}
 \le b-\frac{b^2}{s(1+tp/2)^2}
 \le (1+tb)(p-p^2/s).
$$
The last step uses $(1+tp/2)^{-2}\ge1-tp$. Now $(1+tD)(p-p^2/s)\le pq$ since $tD(m-1)q\le p$. Thus the denominator can be retained, although the variance proof already supplies the bound needed here.

## 3. The strengthened triangle test

Fix $0<C\le D$ and $A>C$. Set $f(d)=d(d-C)$. Take any $V\ge pq$, let $R=(A-C)V$ and $Q=f(A)+2R$. Suppose every triangle of three distinct active indices whose distances are all greater than $C$ satisfies
$$
 f(d_1)+f(d_2)+f(d_3)\le Q.
$$
Then
$$
 \boxed{E T^2\le C(p-W)+\max\{f(D)/2,R\}.} \tag{4}
$$

**Proof.** Maximize $M=\sum_{ij}z_i z_j f(d_{ij})$ over the probability simplex on active indices. Choose a maximizer with smallest support. Every distinct support pair has $d_{ij}>C$. Otherwise vary the two weights at fixed sum. The objective is convex along that segment since the diagonal is zero and their cross coefficient is nonpositive. An endpoint would still maximize with smaller support.

Every support index $i$ has $\sum_j z_j f(d_{ij})=M$ by the first derivative along transfers and averaging. Suppose $M>\max\{f(D)/2,R\}$. If all support distances were at most $A$, (3) would give $M\le(A-C)pq\le R$. So take an edge $ij$ with $d_{ij}>A$. In
$$
 2M=\sum_k z_k\big(f(d_{ik})+f(d_{jk})\big)
$$
the two endpoint terms inside parentheses are strictly less than $2M$. Some third support index has sum greater than $2M$. This gives a triangle with sum greater than $f(A)+2R$, a contradiction. Evaluate the quadratic form at the original $w$ and use (2). The optimizing $z$ is auxiliary and changes neither the tilt nor the distances.

**Comparison without (3).** Under the same triangle constraint one can always replace $R$ in the maximum in (4) by $Q/3$. If $M>Q/3$, some edge has value greater than $Q/3$. The same stationarity argument then gives a triangle with sum greater than $Q$ when $2M>f(D)$. This is the unprojected comparison used in the replay.

### Pricing the triangle constraint

Write $G=H(Z)-\phi qH(\nu)$ in nats, where $\phi=(1+\sqrt5)/2$. We use the earlier [entropy chain argument](../finite203/tilt/README.md#2-a-law-that-keeps-the-second-moment) and its explicit [three-bit entropy formulas](../finite203/tilt/README.md#5-checking-the-table-of-triangle-gains). Revealing a particular triple first bounds $G$ below by its output entropy less $\phi q$ times its input entropy.

Each [table](thresholds.json) starts with the endpoints of a $p$ interval in thousandths. A row stores $(1000C,1000A,10000g)$. Use $V=p_+(1-p_+)$ at the upper endpoint $p_+$. The [triangle verifier](triangles.py) proves that if $C\le d_1\le d_2\le d_3\le0.350$ and $\sum_j f(d_j)\ge Q$ then $G\ge g$. It bisects boxes in $p,d_1,d_2,d_3$ and the probability of three ones. At a center with edge entries $t_j$, radii $r_j$ and displacements $e_j$, the constraint implies
$$
 0\le \sum_j(f(t_j)+(2t_j-C)e_j+r_j^2)-Q.
$$
Subtracting any nonnegative multiple of the right side from the earlier affine lower bound for entropy preserves validity on the constrained region. The code tries zero and the nonnegative rounded-down ratios of the corresponding linear coefficients. It keeps the largest lower bound. This yields [93 comparisons over 1,106,404 evaluated boxes](triangles.txt).

Use the first row at which $G<g$. The preceding gain floor holds, or zero if this is the first row. The current triangle hypothesis for (4) is valid by contrapositive. A table may stop before $C>D$, using the preceding gain and $E T^2\le D(p-W)$. If all gain floors hold use the final one and that direct bound. This argument requires no nesting of triangle classes.

### Combining with the existing checker

The [new tree](planes.json) has the format of the [original verifier](../finite203/tilt/bounds.py). Linear optimization and numerical searches supplied candidate coefficients. Verification uses integer arithmetic only. The [comparison driver](check.py) imports the original score bounds and substitutes the new triangle tests, leaving the original files unchanged. On each $p,D$ rectangle we require a common moment test and a common convex combination of the pair and constant gains at all eight corners including both $W$ endpoints. The maximum in (4) is convex in $D$ and its coefficient in the score is nonpositive. The other interpolation, padding and logarithm bounds are those of [Section 6](../finite203/tilt/README.md#6-checking-continuous-parameter-coverage).

For a fair comparison, all triangle tests use the finest score grid of 10,000 intervals. Direct tests may succeed earlier. The [transcript](checked.txt) counts successful boxes in the order of the table at the top of this note. The same tree is inconclusive at 231, including the box $p\in[.375,.390]$, tilt normalizer in $[.261,.274]$ and $W\in[.125,.187]$. An unsuccessful certificate does not produce a family.

## 4. From the tilt comparison to the size bound

If a strict counterexample exists through 230, take one of minimum cardinality. Deleting an inclusion-minimal member at an even size preserves strict failure and union closure, so its size is odd. The top survives since a strict counterexample has more than two members. If necessary replace a minimal member with the empty set and merge equal nonzero columns. These steps preserve size and strict failure.

For at least sixteen columns, the maximal-column count in the [earlier reduction](../finite203/tilt/README.md#1-reduction-and-dependencies) gives $m\ge33$. The replay verifies every odd size from 33 to 229, using the two earlier trees through 201 and the new tree thereafter.

For at most fifteen columns the inputs are the [203-set result](../finite203/), [crossed splits through 227](../finite179/notes/crossed-splits.md), and the [rank-product argument at 229](../finite179/notes/rank-products.md). Apply the [marked-output correction](../finite179/notes/MARKED-OUTPUTS.md) first. At each relevant size exclude centers with at least three leaves and then with two leaves before using the remaining comparisons. The least remaining possible marked rank is thirteen. The argument needs no fifteen-point cases at 231 or above.

The [input inventory](inputs.py) checks positive margins in the repository logs for 162 records, including some redundant smaller-star cases. It omits superseded large-star records and uses the replacements. This inventory does not validate the duals afresh. The small-ground conclusion depends on the prior proofs and their verification archives. This draft does not resolve the unrestricted conjecture.

## 5. Replay

Run in this directory with Python 3.10 or later and assertions enabled. Only the standard library is used. The optional worker count for the new triangle check defaults to one.

~~~sh
set -e
python3 -IB kernels.py | diff -u kernels.txt -
python3 -IB triangles.py 4 | diff -u triangles.txt -
python3 -IB check.py | diff -u checked.txt -
python3 -IB inputs.py | diff -u inputs.txt -
python3 -IB audit.py | diff -u audit.txt -
~~~

The separate [diagnostic](audit.py) checks the variance identity, compression on six cyclic translates with unequal weights, and stationarity on rational three-column laws. The [design calculation](../restrictions/design/) uses a different incidence matrix and makes a separate comparison with elementary counting.
