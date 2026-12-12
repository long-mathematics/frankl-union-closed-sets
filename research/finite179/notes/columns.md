# Column distances, forced omissions and two further finite bounds for Frankl’s conjecture

> **Correction, 12 December 2026.** Use this draft with the supplement `MARKED-OUTPUTS.md` and its separate verification archive `Frankl-marked-outputs-and-341-verification.zip`. That calculation supersedes the indicated star cases on 15 through 17 columns, including the corresponding repository cases. Apply the remaining certificates only after those exclusions, when the omitted marked terms vanish. Historical replay counts include superseded cases.

Research draft for independent review · 12 December 2026

**Proposed result.** A union-closed family of distinct finite sets with nonempty union in which every element occurs in strictly fewer than half of the members has at least **175 members**. If there are at most fifteen distinct nonzero incidence columns, it has at least **237 members**. In particular a counterexample with at most 236 members must have at least sixteen elements.

The second conclusion retains a size restriction. Neither the 201-member goal nor the unconditional sixteen-element goal follows. This is a computer-assisted argument, developed with AI assistance. It needs independent review of the mathematics and the implementation.

## Inputs and reductions

The archive includes the preceding notes as `rank-products.md` and `crossed-splits.md`. Their previously checked extensions supply the starting bounds 173 and 235 and the precise models used here. The earlier verification packages remain separate inputs. In particular see the [finite rank proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md), the [three-coordinate and empty-cell entropy calculations](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite161/README.md), the [leaf distance argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/fifteen199/README.md) and the [overlapping-triples proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen/context/frankl_restrictions.md).

Minimize the number of rows and then the number $n$ of distinct nonzero columns in the applicable class. Even size is impossible by deleting a minimal row. As in the previous proofs we may include the empty set, stabilize the column order and mark the top and the $n$ maximal omissions. Write $m=2D+1$. The ordinary rows, obtained by removing these marks and the empty row, have population $L=m-n-2$ and degrees between two and $k=D-n$. Their ranks run from three to $n-2$. Thus at 173 we need only $16\le n\le84$. At 235 in the restricted minimum only $n=15$ remains. Repeated incidence columns can be identified without changing the number of rows.

The earlier five-edge promotion bound still rules out five leaves at a center in both computations. Branch `big` handles stars with at least three leaves. The remaining stars have at most two leaves. We retain the previous proofs for the ordinary rank system, order masks, fibre and trace inequalities, harmonic Gram constraints and integer dual correction. As in the preceding draft, each rank-product split is a complete three-way partition, and each bounded middle interval supplies the linear expansion of $(z-l)(z-h)\le0$. Here $z$ is an integer combination of rank counts.

## An alternative based on two and three coordinates

The following argument is used at selected 173-member roots with $18\le n\le22$. Give the ordinary rows weight one and the empty row weight three, so the input mass is $N=L+3$. For $p=2,3$ and a choice of $p$ points, write $x$ for the input trace counts and $y$ for the ordered OR convolution of $x$ with itself. With ordinary point degrees $d_i$, the prefix score is a lower rounding of
$$
 \sum_s y_s\log(N^2/y_s)
 -1.618034(N-k)\sum_s x_s\log(N/x_s)
 -4.48\sum_i(k-d_i).
$$
Zero terms are omitted. The two-point scores use `two.py` with whole-unit rounding. Three-point scores in `scores.py` and `scores.cpp` use units of one millionth, rounding terms down after using the earlier directed logarithms. The gains can therefore be used without a floating-point decision.

Let $C_p$ be the earlier deterministic-absence correction with $p$ coordinates reserved, including the empty mass refinement called `carry`. It uses the same price and ordinary edge floor as the underlying case. Use the following thresholds $P,H$ and distance bound $d$.

| Order | Ground | $P$ | $H$ | $d$ |
|---|---|---:|---:|---:|
| Antichain | 18, 22 | 760 | 905 | 8 |
| Antichain | 19–21 | 820 | 965 | 10 |
| Comparable | 18–22 | 1175 | 1320 | 12 |

If a pair attains $P$ or a triple attains $H$, we can use $\min(P+C_2,H+C_3)$ in the entropy lower bound. This is mode 0. We subtract the old prefix term and correction before making the replacement. In the complementary case the earlier entropy bound remains available, now with the empty mass refinement, and we use the following structure.

### What the score enumeration establishes

The distance is the Hamming distance on ordinary rows. Two ordinary edges in a direction give distance at least two. In an antichain five full edges give distance at least three after removing the two distinguishing marks.

In a comparable order with two or more leaves, either a pair of leaves has degrees at most $k-9$ and distance at least two, or leaves of different two-point stars have degrees at most $k-4$ and distance at least three. This is the earlier different-star lemma. The score enumeration excludes both alternatives at low score. Thus there is one leaf. If its ordinary degree is $a$ and its center has degree $b$, their intersection is $a$ and $a+4\le b$. Promotion injects full center rows missing the leaf into leaf rows, so $b+n\le2(a+n-1)$, which implies the looser test $b\le2a+n+1$ in the code.

The pair list starts with all permissible ordinary degrees and intersections below threshold. In the comparable case the possible leaf degrees come from the preceding test. Every other degree must occur with a possible leaf degree. Further, every pair must occur in a three-point projection involving the leaf. For a pair already containing the leaf one may choose any third point. We retain a pair if some low-score triple with at least one possible leaf degree contains that pair type. Allowing extra possibilities is harmless.

To see the exhaustive enumeration, order the three degrees $a\le b\le e$ and let $u,v,w$ be the pair intersections in order 12, 13, 23. If the common intersection is $z$, nonnegativity gives precisely
$$
 \max(0,u+v-a,u+w-b,v+w-e)\le z\le
 \min(u,v,w,N-a-b-e+u+v+w).
$$
The three singleton counts are $a-u-v+z,b-u-w+z,e-v-w+z$. The zero cell is $N-a-b-e+u+v+w-z$. Its square gives the zero output. Squaring counts with two bits absent and then subtracting the zero output gives singleton outputs. Squaring counts with one bit absent and subtracting the smaller outputs gives pair outputs. The remainder gives the top output. This is the integer formula in `scores.cpp`.

In the low case the tables verify all the following properties.

1. Every degree is at least $k-6$. Every pair has distance at most $d$ or greater than 24. In the former case each directed difference has at most six rows.
2. On three pairwise distant points every singleton trace occurs among the ordinary rows. To test a missing singleton it suffices to test the lower endpoint of the displayed interval when it makes at least one singleton count zero. The extra empty mass cannot create a singleton.
3. In the comparable case the leaf and its center are close, by the degree bounds and containment.

The pair table is an overestimate. It need not be possible to realize all its surviving types simultaneously. All C++ score terms are signed 64-bit integers. The input check bounds their absolute values by $10^{13}$ and the largest squared cell count by $250^2$. The checked runs use the undefined-behavior sanitizer.

## A forced family of large rows

Call two points close if their distance is at most $d$, also relating every point to itself. This is an equivalence relation because $2d\le24$ and there are no intermediate distances. Write the class sizes as an integer partition $p=(h_1,\dots,h_g)$ of $n$.

For two points $x,y$ form the member $M_{xy}$ which is the union of all members omitting both. Every point $z$ in a class different from both theirs belongs to $M_{xy}$. This follows from the singleton property if $x,y$ are distant. If they are close, failure would give $\operatorname{supp}(z)\subseteq\operatorname{supp}(x)\cup\operatorname{supp}(y)$ on ordinary rows. Then at most six occurrences of $z$ miss $x$, and the degree difference is at most six. Thus the distance from $z$ to $x$ is at most 18, a contradiction.

Choose one such pair for each pair of distinct classes, and one inside each nonsingleton class. The complements of the resulting rows meet exactly the prescribed class or classes. Hence the chosen rows are distinct. The corresponding lower bounds on rank are $n-h_i-h_j$ and $n-h_i$. For every $s\ge3$ count just the bounds at least $s$. The rows counted are ordinary, with at most one exception. The only possible mark omitting two points is the omission of the unique two-point star. It can be avoided by the choice of an internal pair if its class has more than two points. For safety we remove one internal bound of rank $n-2$ in a comparable case if a class of size two occurs. This proves the tail constraints labelled `cll`.

For a class of size $h\ge2$, each ordinary row splitting it separates at least $h-1$ unordered pairs. The class contributes at most $d\binom h2$ separations. Thus at most $\lfloor hd/2\rfloor$ ordinary rows split it. Summing gives a bound $V$ on all nonuniform rows. For each rank $a$, a uniform row is a union of whole classes, so there are at most $[z^a]\prod_i(1+z^{h_i})$ possibilities. We discard a partition only if these capacities on ranks 3 through $n-2$, plus $V$, fall short of $L$.

Mode 2 uses the large-row argument for $g\ge8$. Mode 1 covers $g\le7$ and records additional counts. A unit selector for the actual partition justifies taking all the bounds with the same partition. The nonuniform rank variables have total at most $L$.

### Four-point rows cannot split a class

Suppose $A$ is a four-point row with $x\in A$ and $y\notin A$ close. At most six ordinary rows contain $x$ and omit $y$. At most two marks omit $y$. Let $q\le8$ count all rows containing $x$ and omitting $y$. For each row $B$ omitting both, $A\cup B$ is one of the $q$ rows. Given the union, $B$ is determined outside $A$ and has at most eight possibilities inside it since it omits $x$. The number missing $y$ is therefore at most $9q\le72$, contradicting the required 87.

Classify each four-point row by the partition $t$ of four formed by its classes. Its count $Z_t$ is bounded by the product of binomial choices from the size multiplicities in $p$. Let $J_{t,i}$ count ordered ordinary pairs with first row of type $t$ and intersection of size $i$. Their rank totals come from $Y$. For each $t$ the mass is $LZ_t$ and the intersection sum is at most $4kZ_t$. If $i$ is not a subset sum of the parts of $t$, the second row splits one of those classes. The combined count of such pairs is at most $V_tZ_t$, where $V_t$ is the corresponding sum of split bounds over $t$. If $t$ has $s$ singleton parts, then
$$
 J_{t,1}+sJ_{t,4}\le(sk+V_t)Z_t.
$$
Indeed each singleton point supplies at most $k$ ordinary partners per anchor, including all partners containing the anchor, and a singleton intersection elsewhere must split a class.

For a positive-rank trace inequality with coefficients $w_1,\ldots,w_4$, apply the exterior trace argument to **all nonempty partners**, then sum over exteriors. For each anchor the marks contribute $(n-3)w_4+4w_3$ unless the anchor contains the two-point star. In that case they contribute $(n-3)w_4+3w_3+w_2$. The smaller of these two expressions can safely be added per anchor to the ordinary sum. In particular no union closure of the ordinary rows alone is assumed.

The new dual rounding bounds are one for partition selectors, $m$ each for nonuniform rows and four-point type counts, and $m^2$ for the intersection counts. All are nonnegative.

## Excluding a one-point intersection at 235

Two shared points are already excluded here by the earlier overlap proof. Suppose that two triples meet in exactly one point. Project off their five-point union. Each exterior row has a fibre of traces on the five points. The weight of the row is the number of traces. A pure row has the empty trace. Use the notation and cube argument in `rank-products.md`. In this section $D(H)$ denotes the score of a fibre, with 41 for the common point, 25 for each other point and a deduction of 69 per trace. Denote the weight of the empty exterior row by $w$. The score budget for all other fibres is
$$
 B=141\cdot117-69\cdot235-47-25\max(0,w-4)=235-25\max(0,w-4).
$$
Every score is nonnegative. At most three nonbase fibres are impure since each costs at least 69. The $b$ exceptional fibres of weight one have score 72 each. For every other nonbase fibre of weight $a$ we have $D(H)+19(a-6)\ge0$.

Choose a maximal exterior column $x$ with pure omission row $M_x$ if possible. Write $\mathcal Q$ for the nonempty projected rows avoiding $x$, with weights adjusted to at least six. Its adjusted total $M$ is at least $118-w$. For any other maximal exterior column $y$ there are at least nine shared rows, since the number of exterior points is at least ten. The cube witness rows among them have combined $D(H)+19(a-6)$ at least 323. Charge the actual degree of $y$ plus the nonexceptional nonbase scores divided by 19. This covers the adjusted weights containing $y$ in $\mathcal Q$, six per shared row and a further 17 for the cube witnesses, up to a shortfall of five per exceptional fibre containing $y$. Hence a degree cap for $\mathcal Q$ is
$$
 C=117-54-17+5b+\lfloor(B-72b)/19\rfloor.
$$
Every column occurring there is dominated by a maximal exterior column other than $x$.

The capacity calculation of the earlier proof, replayed in `over235.py`, leaves only $w=3,4$ and either $b=2,C=60$ or $b=3,C=62$. Thus $M\ge114$. The upper bound with at most two maximal columns after merging is $\max(C,\min(96,2C-6),2C-12)\le112$. If every maximal omission were impure there would be at most three exterior maximal columns and at most two left in $\mathcal Q$. Consequently a choice with pure $M_x$ exists. The argument applies to every such choice. Its adjusted weight $v$ is largest since union with the empty trace at $M_x$ carries each smaller fibre into that fibre.

**Two exceptions.** At cap 60 the total capacity is at most 115. An impure row of $\mathcal Q$ of weight at most four would increase the adjusted lower bound by at least two. An impure row of weight at least five would improve every degree cap. If it contains $y$, it pays at least $69/19$ in score for at most one unit of adjustment. If it misses $y$, its entire score can be discarded from the budget for $y$. It is distinct from all shared witnesses. Thus the cap drops to at most
$$
117-54-17+10+\lfloor(91-69+19)/19\rfloor=58,
$$
whose capacity is below 114. Therefore all rows in $\mathcal Q$ are pure and weights are nondecreasing under inclusion.

After merging equal columns let $u,j,h$ count columns, maximal columns and singleton signatures as in the preceding proof. The only tuples $(v,u,j,h)$ left are
$$
(24,3,3,3),\quad (8,5,5,3),\quad (9,5,5,3),\quad (6,6,6,3).
$$
The five- and six-column arguments at 233 in `rank-products.md` give bounds of 105 and 108 respectively, without any restriction on weight seven. We treat three columns below.

**Three exceptions.** All other nonbase fibres together have score at most 19. They are pure and have weights at most 23. If the common point occurs $i$ times in a fibre put $z=2a-3i$. The enumeration of 808,154 fibres verifies that for $D(H)\le19$,
$$
 z\le2D(H)+25\mathbf 1_{a=23}.
$$
Each exception has $z=-1$ and the base has $z\le0$ for $w\le4$. The sum over all fibres is at least $2\cdot235-3\cdot117=119$. Since $2\cdot19+3\cdot25<119$, at least four exterior rows have weight 23.

If any such row avoids a maximal column $x$ with pure omission, use that $x$. Then $v=23$ and at cap 62 the only possible parameters are $u=j=h=3$ with capacity strictly below 119. An exceptional row in $\mathcal Q$ would add five to its lower bound and is impossible. Again its rows are all pure.

**Three columns in either case.** All three singletons occur and generate the nonempty three-cube. For each point, union with its singleton injects the rows missing it into rows containing it with at least the same weight, leaving the singleton unmatched. Thus each singleton weighs at most $2C-M$. Writing $S$ for their total, the sum of the three degrees is $2M-S+v$. For both $(v,C)=(24,60)$ and $(23,62)$ this gives
$$
 228\le2M\le3C+3(2C-114)-v<228.
$$

It remains in the three-exception case that every row of weight 23 contains every maximal point with pure omission. Fix one such point $x$. If another maximal point $y$ has pure omission too, at least four of their shared rows weigh 23. Use the surplus $4(23-6)$ in place of the cube surplus. The cap at $y$ is then at most $117-54+15-68+\lfloor19/19\rfloor=11$. If $M_y$ is impure it is one of the three exceptions. It misses $y$, so only two shortfalls are needed in the original cube calculation, giving a cap of 57. By domination the entire avoiding family has cap 57, whose capacity is below 114. This finishes the one-point overlap exclusion.

## Coverage and verification

At 173, `check.py` expands 1,490 small-star orders with triple counts and checks ten large-star branches on 16 through 25 columns. The alternatives in `cases.py` use modes 0, 1 and 2 together where the new score tests apply. Mode 9 uses the preceding system. At 235 on fifteen columns it checks the large-star case and all small-star orders with zero through five disjoint triples, using mode 9 throughout. The checker follows all three children of every recorded rank-product subdivision.

For 173 the unsharded prefix run covers 26 through 86 columns. In the earlier array bounds the ordinary population plus one is at most 146, the initial cell is at most 86, the product at most 7,396, a full cell at most 173, the largest odd diagonal bin at most 171 and the largest setup logarithm argument at most 291. The run uses the undefined-behavior sanitizer. The checker also regenerates 1,522 seven-point profiles and the crossed trace lists of lengths 71, 681 and 11,981.

From the archive root on Linux with Python 3.10 or newer, GNU C++17 and the undefined-behavior sanitizer, run

```sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB check.py -j 10
```

Use fewer workers if necessary. The replay requires no optimizer or network connection. MOSEK was used to search for duals. The integer replay of 168 leaves at 173 and 66 at 235 passed. The least positive numerator was $619271528015511639578957101759100000000000000000$ at denominator $10^{48}$, in a two-triple comparable case at 235. The supplied log records every leaf. Replay checks the specified finite calculations. The reduction to the constraints, the arguments for the remaining overlap cases and the upstream results still require mathematical review.
