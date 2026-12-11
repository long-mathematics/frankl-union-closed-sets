# Proof of the finite extension

[Results, scope and replay instructions](README.md)

## 1. Reduction and proof order

Assume the two upstream theorems listed in the README and suppose a counterexample exists with at most 158 members. Minimize the number $m$ of members, then the number $n$ of distinct nonzero incidence columns. We may equivalently minimize subject to an upper bound on $n$ if proving the result on at most 17 columns. The operations used for minimality preserve this upper bound.

Delete an inclusion-minimal member if $m$ is even or the maximum degree is below $(m-1)/2$. The family remains closed, the top survives, and strict failure persists, a contradiction. Thus $m=2D+1$ and the maximum degree is $D$. Replacing a minimal member by the empty set when necessary preserves closure and the cap. No member can have size one or two, by adjoining it to members missing it. The baseline leaves only $m=151,153,155,157$, and $n\ge15$. For the refinement with $m\le160$ there is also the case $m=159$.

Use the [stable compression and projection proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/rank-entropy/rank.tex). If a point $y$ occurs only with $x$, enlarge each $x$-row missing $y$ by $y$ whenever its partner is absent. This preserves closure and the cap, and increases total incidence whenever it changes a row. At stability the strict inclusion order on columns consists of stars. A leaf requires its center, and a missing leaf can be added to a row containing its center. Each nonempty row meets at least three components. If it meets just one or two, joining that row injects rows missing their centers into rows containing all those centers, forcing a half-frequency point.

Mark the top and the $n$ distinct maximal omissions $M_i$, each the complement of $i$ and its strict predecessors. The remaining nonempty rows form $\mathcal R$. Put

$$
L=m-n-2,\qquad k=D-n,\qquad q=L-k.
$$

The [directional argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/rank-entropy/rank.tex) supplies at least five full edges and two edges inside $\mathcal R$ in each direction. An edge is a pair differing just at that point. Ordinary degrees $d_i$ satisfy $2\le d_i\le k$, and ordinary ranks range from 3 to $n-2$. A maximal point occurs in $n$ marks. A leaf occurs in $n-1$ and its full degree is at least five below its center's. In particular a comparable pair has ordinary degree gap at least four.

The [star theorem](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/orders/star_note.md) leaves components of sizes one, two and three at all five odd sizes. Its proof only uses minimality for smaller projections, so it also applies to the restricted minimum. The script `star_test.py` reruns the integer exclusions. The [prefix calculation](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/extended/finite_plus.md) excludes $23\le n\le79$ at these sizes. The invocation is unsharded. Thus the conic cases to be certified have $15\le n\le22$.

## 2. Rank counts and orders

Write $F_a,S_a$ for ordinary and marked populations. A variable $Y_{abu}$ counts ordered ordinary pairs with input sizes $a,b$ and union size $u$. It is symmetric in $a,b$ and $Y_{aaa}=F_a$. Only one of two symmetric entries is stored. The mixed count $W_{abu}$ uses a marked second input. In a sum of ordered counts both orientations contribute when the two ordinary ranks differ. Write $C_u=F_u+S_u$, treating absent ranks as zero.

The following is a guide to the reconstructed inequalities. The links give the underlying proofs, including the hypotheses on compression.

* `base.py` implements the [rank identities and exterior traces](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/rank-entropy/rank.tex). Fix an ordinary anchor $A$ and the exterior $B\setminus A$ of a nonempty partner. The traces $B\cap A$ are union-closed and contain their top in every occupied group. For an analogous family on $h$ bits with rank counts $g_j$, the inequality $(h-j)g_j-jg_{j+1}\le\binom h{j+1}$ holds. Each absent $(j+1)$-set has at most one present immediate subset. For $3\le h\le6$ the program also checks the stored inequalities on all positive-rank trace counts. Descending through ranks fixes all larger unions before a new mask is chosen. Points can be sorted by their successive rank degrees, and the possible singleton counts run from zero to the clique number of the available singletons in the selected pairs. The C++ enumeration recovers 12, 71, 681 and 11,981 profiles.
* `exp.py` adds [degree differences, leaf promotions, triple scores and principal filters](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/orders/cap_model_audit.md). The filter of $A$, after removing $A$ from each superset, is union-closed with empty row and top. Its $v$ singleton extensions force $\binom vh$ extensions at distance $h$ and $2^v\le D$. Discrete supporting lines for $\binom vh$ give linear inequalities. `model.py` and `cap.py` apply the same trace bounds to these filters. The verifier separately enumerates the 90 triple trace families containing their top for the triple-score bound.
* For the two-edge model `marks.py` assigns a unit selector to the actual numbers of two- and three-point stars. With $i$ dimers and $j$ three-point stars there are $n-2i-3j$ singletons and $n-i-2j$ components. The masks are a canonical realization. The pair-count identities are invariant under relabeling. For a nonsingleton star of size $h$, its mark has rank $b=n-h$. A union with this mark has size $u>b$ precisely when the center occurs, in which case $u-b-1$ counts the leaves in the anchor. The center degree inside $\mathcal R$ is at most $k$ and each leaf degree at most $k-(5\cdot2^{h-2}-1)$, by lifting each of five center edges through the other leaves. There are at most $a-3$ leaves in a row of size $a$. At most $\lfloor(n-a)/h\rfloor$ disjoint size-$h$ stars can miss the row completely. These facts give `cmax`, `lmax`, `three`, `ccount` and `outs`.
* `more.py` uses the [local capacity bounds](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/rank-extension/check.py). The upper counts for fours on 5–8 points are $4,6,9,11$, for fives on seven points 13, and for sixes on eight points 25. Double counting after one-point deletions propagates a rank-$a$ bound by $H_b=\lfloor bH_{b-1}/(b-a)\rfloor$. For a fixed anchor $A\subseteq U$, the exterior of any partner producing $U$ is fixed. Thus there are at most $\binom a{a+b-u}$ possible partners of size $b$. The four-set inequalities on 5–7 points are verified by generating all systems up to relabeling the first four-set, closing them under unions, and checking every corner between the forced and permitted five- and six-set counts. This checks 73 inequalities on 885 profiles.
* For outputs on 4–6 points, all nonempty contained rows are ordinary. Place the disjoint triples in canonical order, choose the fours subject to the local caps, then the compulsory and optional proper fives, and include the output. All possible ordered rank counts are retained. A variable counts the outputs of each profile, and the $(u,u,u)$ equation recovers $F_u$. This gives each such output's exact preimage mass for the entropy calculation.

### Triples

The [overlap theorem](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/fourteen/context/frankl_restrictions.md) gives disjoint triples throughout this calculation, including the later cap cases. Selecting one full cube above the union of the members disjoint from each triple gives the cube inequalities of the rank argument.

For the minimum-size cases put $e'=n-3$ and $K=\max(14,\lceil(22e'+30)/23\rceil)$. For each triple, the nonempty disjoint members, numbering $d$, omit each exterior point at least $K$ times by [four-point avoidance](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/fifteen/avoidance/README.md). They are all ordinary since an omission mark meets at least two of the triple's three components. Adding the empty member gives a smaller union-closed family, so $(d+1)/2\le d-K$ and $d\ge2K+1$. Their support has at least eight points. On seven points the sum of the omissions would be at least 98, whereas the local caps and disjointness give at most $4\cdot2+3\cdot9+2\cdot13+7=68$.

Each triple point is an isolated center. Indeed a missing leaf would give at least $z=2(d+1)$ supersets by [promoting the leaf](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/universal-frontier/sixteen151/structure/leaf_cubes.md). Counting incidences on the triple then gives $3D\ge m-(d+1)+2z\ge m+3(d+1)$, impossible for $m\le159$. Thus a nonsingleton star's omission mark contains the entire triple, giving **$W_{3,b,b+1}=0$ for $b<n-1$**. At least $3J$ singleton components are needed for $J$ triples.

The branch code $-1$ permits all counts, $9$ means at least two, $8$ means at least three, and the remaining codes give exact counts. For exact $J$ the row count against all ordinary triples is $JF_a$ and the number of distinct unions of $i$ triples is $\binom Ji$. For lower bounds on $J$ the model keeps only one-sided counts. The coverage checker iterates through every integer from zero to $\lfloor n/3\rfloor$. It skips a comparable case when fewer than two points remain outside the isolated triples. The supplementary size-159 checks explicitly leave the branches listed in the README.

## 3. Complementary partitions

Fix an output member $U$ of size $u$ and a type $a+b=u$. Consider its splits into two nonempty ordinary members of these sizes. A split is unordered unless a side is designated. Write $p$ for the number of splits and $f=1+\mathbf1_{a=b}$. The number of oriented rank-$a$ choices is $fp$.

### A common refinement

Partition the points by their side in every split. For each block $H$, **$U\setminus H$ belongs to the family** when $p>0$. It is the union, over the splits, of the sides opposite $H$. If $H$ lies on side $A$, then $(A,U\setminus H)$ produces $U$. The pair recovers the split from $A$ and recovers the block from the partner. These charges are distinct for a fixed split type.

Let $\pi$ be the integer partition of block sizes, $M_h(\pi)$ the number at most $h$, and put

$$
P_a(\pi)=\left\lfloor\frac{[z^a]\prod_{i\in\pi}(1+z^i)}{f}\right\rfloor .
$$

Every side is a union of blocks, so $p\le P_a(\pi)$. We can cap this by $m$, and by 5 for a balanced split at eight points because there are at most eleven fours. Replace $P_a$ by that capped value. When every proper submember of $U$ is ordinary, summing over rank-$u$ outputs gives, for $h<\min(a,b)$,

$$
tY_{abu}-f\sum_{i=1}^{h}\sum_{s\in\{a,b\}}Y_{s,u-i,u}
\le f C_u\max_{\pi\vdash u} (t-M_h(\pi))_+P_a(\pi).
$$

The inner sum uses the distinct sizes. Indeed at a single output the expression divided by $f$ is at most $(t-M_h)p$. This proves `atomcuts`. The general model stops at $u=n-3$, the antichain model at $n-2$, and the later cap model at $n-4$.

For the oriented variant allow a marked forcing partner. For each indexed subcollection $I$ of parts of $\pi$ of sum $a$, write $r_h(I)$ for its number of parts of size at most $h$. The same injection gives

$$
tY_{abu}-\sum_{i=1}^h (Y_{a,u-i,u}+W_{a,u-i,u})
\le C_u \max_{\pi\vdash u}
\sum_{I:\,\sum I=a}(t-r_h(I))_+ .
$$

This time each designated first side is charged separately, including when $a=b$. Enumerating integer partitions of both sides and multiplying binomial choices for repeated parts computes the sum. `sidecuts` uses a subset of these valid inequalities. Dropping some thresholds for speed is harmless.

### Full forced profiles at eight points

There are 35 unordered splits into two fours. By symmetry make one prescribed split the first. For $1\le p\le5$ choose $p-1$ others. Starting with the empty mask, for each split adjoin all unions with its two sides and their union. This gives exactly the union closure of the selected sides with the empty mask included.

The smaller table in `more.py` counts forced proper subsets of ranks 5, 6, 7. The verifier reproduces its coordinatewise minimal vectors. In `eight.py` count **all** ordered pairs of generated nonempty members producing $U$, by input ranks from 4 through 8. The split count is already exact and the top's self-pair is fixed. For the other entries keep only the coordinatewise minimal vectors for each $p$. This leaves respectively $1,1,2,3,7,11$ vectors for $p=0,\ldots,5$. An actual output can always select a retained vector below its generated counts. Summing the selectors gives $F_8$, summing $2p$ gives $Y_{4,4,8}$, and the remaining components give lower bounds. This stronger table enters the 18- and 19-point cases at 157 and the selected 159-member cases.

### Sampling a bounded number of splits

This further generalization only enters the 159-member refinement. Fix a sample size $d$. When $p<d$ retain the closure of all splits. Otherwise draw $d$ splits uniformly without replacement. Let $v_i$ count the expected number of outputs assigned to minimal profile $i$ of the sample, and $w_i$ the corresponding sum weighted by $p-d$ when $p\ge d$. Both are nonnegative and $w_i\le L v_i$. Summing the profile split counts times $v_i$ plus $w_i$ recovers the total unordered split count. Other profile counts always give lower bounds in expectation.

For an ordered pair whose first side has the smaller size $a$, that side can be generated only if its unique split was sampled. This is because no strictly smaller generators were used. Its probability of appearing is at most $d/p$. Hence in these bins we may multiply the sampled contribution by $p/d$, giving coefficient $v_i+w_i/d$ after aggregation. This also works in the balanced case. All proper inputs here are ordinary. Dominating a retained vector componentwise preserves these inequalities.

`bundle.py` uses $d=3$ or 4 on outputs of sizes 9–13. To enumerate up to point permutation, a point is labeled by its membership bits in the chosen sides. Sorting these labels canonicalizes the ordered list of splits. Extending each representative by every possible next side exhausts the next layer. For equal sides one orientation per split suffices. The final distinctness check removes repeated unordered splits.

## 4. Entropy and the two-column alternative

Give every ordinary row weight one and the empty set weight $c\ge1$. Other members have zero input weight. Set $N=L+c$, and let $Z$ be the union of two independent normalized draws. All logarithms are natural. The [multiplicity recurrence and its proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/notes/general_entropy_proof.md) give the following lower bound, with $e$ a floor on ordinary edges in every direction, $E$ the number of edges from ordinary rows to marks, and $\lambda$ a nonnegative price.

$$
N^2 H(Z)\ \ge\
1.6180339(q+c)(N\log N-c\log c)
+2.24e\bigg(nk-\sum_a aF_a\bigg)
+\mathcal D-\lambda E+G .
$$

Here $\mathcal D$ is computed with the appropriate number of reserved coordinates. For no reservation $G=0$. At most one edge per direction has a marked lower endpoint, and there are at least $e+3$ full edges in each direction. Thus $E=\sum_a W_{a,a+1,a+1}$ covers the sum of positive shortfalls from $e+2$ internal edges, also when some directions are reserved.

The recurrence deletes a free coordinate with the fewest edges of the projected ordinary support, and reveals coordinates in reverse order. Given $j$ identifications, deletion of a bit with $d$ splitting classes gives $j+d$ identifications. The conditional gain uses [Chase–Lovett](https://arxiv.org/pdf/2211.11689) and the slack when one history has deterministic absence. For total ordinary absent mass $b$ in the splitting classes the latter is bounded using $(2-\varphi)(q-b)_+$ times their unnormalized input entropy, where $\varphi=(1+\sqrt5)/2$. The linked proof derives the integer transition bounds and the endpoint minimization. The implementation is `entropy/general_matched_entropy.py`.

There is one extra option at the minimum sizes 157 and 159. If the least nonempty ordinary rank is at least $s_0$, the first $s_0-1$ deletions cannot project an ordinary row to zero after deletion. The empty weight has deterministic absence at those reveals. Use $q+c$ in place of $q$ in the split cost and in clipping $b$ at those steps only. The stopping rule $j\ge q$ may still return zero. This is the empty-cell argument from the [star proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/orders/star_note.md). Take $s_0=4$ with no triples and 3 otherwise. Earlier sizes use the unmodified lower bound.

### Threshold test

For $e=2$ and two reserved columns let $a\le b$ be their ordinary degrees and $i$ their ordinary intersection. Their joint input counts in order $00,10,01,11$ are

$$
x=(N-a-b+i,\ a-i,\ b-i,\ i).
$$

The OR convolution $y$ has $y_{00}=x_{00}^2$, $y_{10}=(N-b)^2-y_{00}$, $y_{01}=(N-a)^2-y_{00}$, and the remaining mass in $11$. Reveal these columns first. Replace the two scalar input charges by the actual joint entropy of their union. A safe whole-unit lower bound for the additional term $G$ is the directed rounding in `two.py` of

$$
N^2 H(y/N^2)-1.618034(q+c)N H(x/N)-4.48(2k-a-b).
$$

The upper approximation to $\varphi$ occurs in a subtraction. The coefficient $4.48$ subtracts exactly the reserved part of the conservative degree term. In a comparable order take a leaf and its center and minimize this score over $i=a$, $2\le a\le b-4$, $b\le k$. The code `cmp` uses this lower bound.

In an antichain the $n$ omission marks are the co-singletons. There are at least five full rows on which any two columns differ, since each edge in one direction supplies a distinct such row. At most two are marks. Thus $a+b-2i\ge3$. Choose an integer threshold $t$.

* If some pair has computed score at least $t$, reserve it and take $G=t$ (branch `strong`).
* Otherwise enumerate every admissible triple $(a,b,i)$ of score below $t$. Let $a_0$ be the least first degree, and $l,h$ the extreme intersections. Every ordinary degree is at least $a_0$, and for each pair of points the intersection count $I$ satisfies $(I-l)(I-h)\le0$ (branch `weak`). Use the unreserved entropy bound in this branch.

For the degree floor, the sum of intersections of an ordinary rank-$a$ anchor with all ordinary rows is at least $aa_0$. For the second inequality use

$$
\sum I=\sum_a \binom a2 F_a,\qquad
\sum I^2=\sum_{a,b,u}\binom{a+b-u}{2}Y_{abu}.
$$

The sums on the left range over unordered pairs of columns. The second identity counts ordered row pairs including the diagonal. These formulas turn the column test into linear inequalities. Both branches use the same $c,t$. Prices may differ. The verifier also accepts a single antichain certificate (`anti`) or a single unrestricted order certificate (`all`).

### Upper bound by union counts

For nonempty output $U$ let $w_U$ be its weighted ordered preimage count. Then

$$
N^2H(Z)=N^2\log(N^2/L)-c^2\log(c^2/L)
-\sum_{U\ne\varnothing}w_U\log(w_U/L).
$$

The total nonempty output mass at rank $u$ is $T_u=\sum_{a,b}Y_{abu}+2cF_u$. At ranks 4–6 use the exact local profile masses and round $100w_U\log(w_U/L)$ down. At all other ranks, for any $v>0$ the corresponding sum of costs is at least $T_u(1+\log v)-LC_uv$. This follows from the tangent to $x\log x$ at $v$, including zero masses by continuity. Comparing the upper and lower bounds gives the single necessary entropy inequality in each certificate. `exp.py` rounds the right side up at scale 100.

## 5. Integer contradiction

At harmonic level $\ell$, assign a row $A$ the vector with coordinates $\prod_{r=1}^\ell(1_A(x_r)-1_A(y_r))$ over lists of $2\ell$ distinct points. For sizes $a,b$, union size $u$ and $j=a+b-u$, the inner product divided by $2^\ell$ is

$$
g_\ell=\sum_{i=0}^{\ell}(-1)^i\binom{\ell}{i}
(j)_{\ell-i}(n-u)_{\ell-i}(a-j)_i(b-j)_i
$$

with falling factorials. This counts the equal and opposite orientations. Summing vectors by rank gives positive semidefinite matrices with entries linear in $Y$. The minimum-size model appends the marked rank vectors. The mixed entries use $W$, and the marked block is computed directly for each selected order. Zero vectors may be dropped. In a genuine family only the actual order is selected. Each stored integer direction $d$ therefore gives $-d^\top G_\ell d\le0$.

The compressed JSON contains the case and a list of nonnegative row multipliers, integer directions by level, positive tangent numerators, and a flag. With flag 1 the proof omits the entropy inequality. Multipliers use scale $10^{16}$, Gram directions use the same scale before squaring, and tangents have denominator $10^{12}$. The verifier forms an integer combination with denominator $10^{48}$. Logarithms in this step use binary range reduction and 24 positive terms of $2\operatorname{atanh}(x)$ with $0\le x\le1/3$. At scale $10^{16}$ the remainder is below one unit. Rounding each term down and allowing 25 units gives outward bounds. The recurrence uses its own integer scale and tail bound.

Suppose the resulting necessary inequality is $\sum_z a_z z\le b$. All variables are nonnegative. For groups of variables of total mass at most $M$, bound the left side below by $M\min(0,\min_z a_z)$ for that group and sum. The diagonal group $F$ has mass $L$, other ordinary pairs at most $L^2$, marks $n+1$, and mixed counts $(n+1)L$. Cube choices, low profiles, and each eight-point table separately have mass at most $L$. Order selectors have mass one. The sampled profile and weighted blocks have bounds $20L$ and $20L^2$, since there are at most twenty types tested and no split count exceeds $L$. With zero triples the variable $F_3$ vanishes. A positive lower bound minus $b$ is a contradiction. The verifier uses integer arithmetic for this decision and checks branch coverage separately.

## 6. Cap feedback and scope

Since trimming inclusion-minimal members to size $2D+1$ would preserve a violation with nonempty top, the bound through 158 gives $B(D)\le2D$ for $1\le D\le78$. Now suppose $B(c)\le2c+b(c)$ with nondecreasing $b$ for smaller caps. To exclude a family of size $m=2D+s$ with $s>\max_{c<D}b(c)$, minimize its ground at that fixed size and cap and stabilize. The [cap projection proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/notes/capped_edge_bootstrap.md) works at either parity. It gives an ordinary edge floor $s-b(D-2)+1$ and a full edge floor three larger. The model can weaken these floors.

| $D$ | Size excluded | Ordinary edge floor used | Explicit duals |
|---:|---:|---:|---:|
| 79 | 161 | 4 | 13 |
| 80 | 163 | 4 | 14 |
| 81 | 166 | 3 | 13 |
| 82 | 168 | 2 | 14 |
| 83 | 171 | 3 | 13 |
| 84 | 173 | 3 | 14 |
| 85 | 175 | 2 | 15 |

The proof of the cap step in `cap.py` does not assume an odd minimum, the three-vertex star theorem, the isolation of triples, or the two-column alternative. A star with four leaves would force at least $15(e+3)+n-4>D$ occurrences of its center, so marks have rank at least $n-4$. The rank and entropy estimates use the relevant cap $D$ even at even sizes. Every ground from 15 through $D-e$ is covered either by a certificate or by the [scalar entropy comparison](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/notes/cap_entropy.md). Larger grounds violate the ordinary degree floor. In the scalar case, sort outputs in inclusion order. The first $i$ outputs have cumulative mass at most $\min(N,c+i-1)^2$, and the empty mass is fixed. Slopes of the lower convex envelope after that fixed mass minimize the convex sum of output costs by summation by parts. The code compares this upper entropy bound with the unpriced scalar lower bound. Trimming shows that excluding the stated size excludes every larger size at the same cap.

## 7. Prefix range audit

`prefix.cpp` is the [151-member prefix verifier](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/saturation151/prefix151.cpp) with expanded tables and argument ranges. The [proof of the enumeration and pruning](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/extended/finite_plus.md) is unchanged. It includes the empty row in the input of size $N'=m-n-1\le135$, with ordinary degree cap $k=D-n$. Here $D\le79$. Each cell refines an initial cell of size at most 79. Pair products are at most 6241, within 14400, and full counts are at most 159. The diagonal arrays have dimensions 80 and 160. The largest odd bin is at most 157, and the largest setup logarithm argument is $2N'-1\le269$. The two-bit capacity is at most 135. The offset lies between $-135$ and $405$ by the cube edge bound. The subset-transform totals are at most $135^2$. The dynamic product uses signed 128-bit arithmetic. The complete check uses the undefined-behavior sanitizer and requires the unsharded success line `PASS 23 79 151 159 5 0 1`.

The proof of the 159-set lower bound uses only the first four sizes. The fifth is used for the additional reduction. A restriction on ground size applies to every family within that upper bound because projection, trimming, column identification, and compression cannot enlarge the ground. For the unrestricted 159-member question the reduction applies to a stabilized minimum.
