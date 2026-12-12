# Crossed splits and two finite bounds for Frankl’s conjecture

> **Correction, 12 December 2026.** Use this draft with the supplement `MARKED-OUTPUTS.md` and its separate verification archive `Frankl-marked-outputs-and-341-verification.zip`. That calculation supersedes the indicated star cases on 15 through 17 columns, including the corresponding repository cases. Apply the remaining certificates only after those exclusions, when the omitted marked terms vanish. Historical replay counts include superseded cases.

Research draft for independent review · 12 December 2026

**Proposed result.** A finite union-closed family with nonempty union in which every point belongs to strictly fewer than half the members must have at least **171 distinct members**. On at most fifteen distinct nonzero incidence columns it must have at least **229 members**. In particular, through size 228 a counterexample needs at least 16 distinct elements. Count the empty set if present.

The second statement is conditional on family size when used to bound the ground. The unrestricted fifteen-point problem and the 201-member goal remain open. The proof below extends the repository’s earlier computer-assisted bounds. Its mathematical reductions and implementation need independent review.

## Inputs and proof order

Use the [repository at 855edc6](https://github.com/long-mathematics/frankl-union-closed-sets/tree/855edc6123cb7e6ece6f678cb31e49380284e1de). The following are inputs, together with their mathematical dependencies.

* The [161-member bound](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite161/README.md), the [fifteen-column bound of 199](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/fifteen199/README.md) and the [fourteen-point theorem](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen/README.md).
* The [rank, entropy, pair test and Gram proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md) and its local capacity, avoidance, projection and enumeration inputs. We use the seven-point profiles and empty-weight refinement from the 161-member argument and the triple occupancy and fibre inequalities from the fifteen-column argument.
* [Triple disjointness through 230 members](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen/context/frankl_restrictions.md), [triple isolation after stable compression](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/feedback/triple-support.md) and [four-point avoidance](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fifteen/avoidance/README.md).

First minimize the number of rows and then the number of distinct nonzero columns among counterexamples on at most fifteen columns. The reductions preserve that upper bound. Identifying repeated columns preserves all distinct rows. A minimum has odd size $m=2D+1$ since removing a minimal row at even size preserves closure and the strict degree bound. The top survives. As in the earlier proof we can include the empty row and stabilize under column compression. The only new sizes are the odd integers from 199 to 227 on exactly fifteen columns.

For the unrestricted proof minimize in the same order without a ground restriction. The first calculation and the 161-member theorem leave the odd sizes 161 to 169 and at least 16 columns. Write $n$ for the column count. The top and the $n$ maximal omissions are the marks. The $L=m-n-2$ other nonempty rows have degrees between 2 and $k=D-n$, using the directional projection lemma. Hence $n\le D-2$. The extended prefix calculation below covers $n\ge25$. All smaller remaining grounds are covered by integer duals.

## The main counting lemma

Fix a member $U$ of size $u$. A split is an unordered pair of nonempty disjoint members with union $U$. A side $A$ of a split is **crossed** if some split $C,D$ meets $A$ in two nonempty parts. Otherwise call it uncrossed. Distinct uncrossed sides are disjoint, even across different sizes. Indeed, if they meet, each must be contained in the other by applying the split of the other.

For any member $A\subset U$ of size $a$, form the trace family

$$
G(A,U)=\{X\subseteq A:(U\setminus A)\cup X\in\mathcal F\}.
$$

It is union-closed and contains $A$. It contains the empty trace exactly when $A$ is a split side. If $A$ is crossed, adjoining $U\setminus A$ to $C,D$ shows that $G$ contains two nonempty complementary traces. This last condition is stronger than knowing that $G$ is union-closed.

Write $g_i$ for the number of traces of size $i$ and $s$ for the indicator of two nonempty complementary traces. For instance on four points

$$
3g_1+g_2-5g_3+5s\le 7.
$$

Thus two singleton traces, one pair and no triples can occur on a four-point side only if it is uncrossed. This is where a local restriction becomes useful globally, since an output of size eight can have at most two such sides.

For $a=4,5,6$, the file `facets2.json` supplies integer inequalities $\sum_{i=1}^{a-1}w_i g_i+t s\le v$ with $t\ge0$. The verifier checks them all. Let $P_{abu}$ count **ordered** pairs of nonempty rows of ranks $a,b$ with union of rank $u$, including marks. For fixed $u$ let $C_u$ count members of that rank, and $E_a$ count uncrossed sides of rank $a$ over all those outputs. Use $4\le a\le\min(6,u-4)$. Summing over anchors $A$ gives

$$
\sum_{i=1}^{a-1} w_i P_{a,u-a+i,u}
+t(P_{a,u-a,u}-E_a)\le v P_{a,u,u}.
$$

Every partner producing $U$ has the prescribed exterior. Each crossed split side contributes at least one unit of the indicator, even if other traces contribute too. We impose $0\le E_a\le P_{a,u-a,u}$, $E_a\le\lfloor u/a\rfloor C_u$ and $\sum_a aE_a\le uC_u$ in `full.py`. The first anchor is always ordinary in these applications.

### Sharing the proper subrows

For the uncrossed anchors of size $a$, let $I_{a,j}$ count all traces missing $j$ points of $A$ for $1\le j<a$, and set $I_{a,a}=E_a$. For a fixed output the row $V$ of such a trace determines the nonempty set $U\setminus V$. It lies in only one uncrossed side since these sides are disjoint. Consequently

$$
\sum_{a\ge j}I_{a,j}\le P_{u-j,u,u}.
$$

The sum is over the selected side sizes. The code in `share.py` applies the ordinary trace inequalities separately to uncrossed anchors and all other anchors by subtraction, with one top per anchor. All crossed anchors remain in the second group, so the new inequalities apply there with the entire crossed count. Full pair counts include both mixed orientations and the marked pairs calculated from the chosen order. In the rounding correction $\sum E_a\le10m$ across all outputs and $\sum I_{a,j}\le m^2$ for the new variables by the same injection.

### Exhausting the trace inequalities

The enumerator `refine.cpp` starts with the top and chooses masks by decreasing size. Unions with previously selected larger masks must already be present. At a common rank every pair must have its union present in a higher rank. Rank decisions can finish when the vector of point degrees in successive chosen ranks is in lexicographic order, since some permutation has that order. A failed ordering test does not prune later additions at the same rank. The base 16 encoding suffices since a point occurs in at most ten masks at any rank on six points.

The remaining allowed singleton masks form a graph, with an edge when the corresponding pair is selected. Every clique, including the empty one, is visited. Complementary pairs above rank one are counted twice and divided by two. Each selected singleton adds one if its complement is present. The maximum count per rank profile suffices since $t$ is nonnegative. Dropping the empty trace never affects this calculation. There are 71, 681 and 11,981 profiles, respectively, and 5, 37 and 213 tested inequalities. Finding all facets is unnecessary for validity.

## Four lifts of a disjoint pair

Fix a triple member $S$. Let $H_S$ consist of the nonempty members disjoint from it and put $d=n-3$. Write $h=|H_S|$. These rows are ordinary by isolation. With

$$
K=\max(14,\lceil(22d+30)/23\rceil)
$$

the earlier avoidance inequality gives at least $K$ omissions at every exterior point. The smaller family $H_S\cup\{\varnothing\}$ satisfies Frankl by minimality, hence $h\ge2K+1$. Also $h+1\le D$ by adjoining $S$.

Let $f_a$ count rank-$a$ rows of $H_S$ and $Y^S_{abu}$ its ordered pairs with the indicated sizes. The model sums over the exact number $T$ of triples. Then $\sum_S f_a=P_{3,a,a+3}$. For each pair $X,Y$ of $H_S$, independently adjoining $S$ to either operand gives four pairs with sizes

$$
(a+i,b+j,u+\max(i,j)),\qquad i,j\in\{0,3\}.
$$

For fixed $S$ the images are distinct and recover the original pair by deleting $S$. The combined charges to a bin are at most $T P_{abu}$ at its destination indices. In particular these are joint charges from all four choices. The variables for these ordered pairs have total at most $5m^2$ in the cases used.

The remaining rows in `pure.py` use the diagonal identity, the bounds on $h$ multiplied by $f_a$, ordinary exterior trace inequalities inside $H_S$, and at most $\binom a{a+b-u}$ partners for a fixed anchor and union. The number of ordered pairs in any chosen group of ranks of size $z$ is $z^2\ge(2j+1)z-j(j+1)$ for integral $j$. These inequalities apply separately before summing over triples.

In `p2.py`, fixing an anchor $X$ of size $a$, the other row $Y$ omits $u-b$ points of $X$ and $d-u$ points outside it. Summing these counts gives at least $Ka$ and $K(d-a)$, respectively. Superset counts are bounded by the exterior binomial and subset counts by the interior binomial or the earlier local caps for fours. The ordinary shadow inequality for the filter above $X$ holds on all $d-a$ exterior bits. Each absent $(j+1)$-set can have at most one present immediate subset.

**Support matters.** The union of $H_S$ can be a proper subset of the exterior. An audit on generated families exposed this in a preliminary version. The final filter test in `tops.py` adjoins the full exterior to the filter if absent, which preserves closure and changes only the top bin. Therefore use $f_a$ as the top count across these filters, regardless of how many already had that top. This test is used only at 227 members with one triple and one leaf.

The existing cube variable of rank $w$ records the actual maximal disjoint row $\bigcup H_S$ of size $w$, from the full cube above that row. It counts one rank-$w$ member, bounds $f_a$ by $\binom wa$ and supplies a strict superset for every other member. The total omissions are at least $Kw+(d-w)(2K+1)$. On the $d-w$ unused points every row omits the point. These are the other inequalities of `tops.py`.

## Order types, entropy and case coverage

The case tuple is $(n,m,T,\mathrm{branch},c,\lambda,v)$. The last integer is a pair threshold in the strong and weak antichain tests. It also selects optional inequalities in `systems.py`. The exact code reconstructs all rows from this tuple. The integer certifier checks the dual multipliers and the harmonic Gram directions as in the earlier rank proof, with denominator $10^{48}$. All inequality decisions in replay use integers.

The stable order is a disjoint union of stars, with isolated points allowed. We do not extrapolate the three-vertex star theorem past its range. A center with $h$ leaves has at least five full edges. Each promotes to all $2^h$ leaf choices. Nonfull choices alone give $5(2^h-1)$ rows at the center, and the top and exterior omissions add $n-h$ full choices. Thus $h\le4$, with four leaves possible only if $D\ge75+n-4$. The branch `broad` uses this cap directly, allowing every star. Otherwise `big` covers $h\ge3$ and all remaining branches impose stars with at most two leaves.

For a large star, the center exceeds each leaf by at least $5\cdot2^{h-1}-1\ge19$ in ordinary degree. The earlier two-bit lower score can use that pair. For parameter 518, choose two leaves instead. Each has ordinary degree at most $k-19$. Among the five promoted cubes at least $5\cdot2^{h-1}$ rows distinguish the leaves. Only the two omissions of individual leaves among the marks distinguish them. Thus the ordinary distance is at least 18. Minimize the two-bit score over degrees from 2 to $k-19$ and intersections with that distance. Use the correction with two reserved bits including the empty-weight refinement from the 161-member proof.

The branch `all` covers every small-star order. Otherwise `cmp` covers comparable columns, and either `anti` or both `strong` and `weak` cover the antichain. Threshold pairs have the same empty weight and threshold. In a few fifteen-point comparable cases, the final parameters 1001 or 1111 require exactly one leaf and 1002 requires at least two. The two-leaf entropy calculation is the [different-star distance argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/fifteen199/README.md#two-leaves-give-a-stronger-entropy-bound). With a three-vertex star the two degrees are at most $k-9$ with distance at least two. Otherwise take two leaves of different stars, of degrees at most $k-4$ and distance at least three. These estimates use the five full edges and the two ordinary edges, independently of the numerical family size.

The checker expands triple counts from zero through $\lfloor n/3\rfloor$. The code $-1$ allows every count, 9 means at least two and 8 means at least three. All other codes specify exact counts. A comparable order requires at least two points outside the isolated triples. For $n\le22$ we include the seven-point and balanced eight-point profiles and the sampled split rows up to the smaller of 13 and the minimum allowed mark size. The occupancy and same-fibre counts from the fifteen-column proof work in any dimension by using $n-3T$ unrestricted exterior points. We apply them for $1\le T\le4$ and for the indicated five-triple cases.

| Ground | Odd sizes | Dual certificates |
| --- | --- | ---: |
| 16–24 | 161, 163, 165, 167, 169 | 20, 33, 46, 60, 62 |
| 15 | 199–217 | 7 at each size |
| 15 | 219, 221, 223, 225, 227 | 8, 9, 10, 12, 13 |

For larger grounds `prefix.cpp` is the preceding [prefix enumeration](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md#7-prefix-range-audit) with expanded arrays and input limits. Its inequalities and pruning are unchanged. Here $N'=m-n-1\le143$, $D\le84$ and the largest initial cell has at most 84 rows. The pair product is at most 7056, the full cell has at most 169 rows and the largest odd diagonal bin is at most 167. The setup logarithms need arguments through 285 for these sizes, within the series routine's limit. The actual capacity and offset assertions run with the undefined-behavior sanitizer. Both runs are unsharded and include the whole possible ground interval from 25 upwards.

## Replay

The accompanying archive has a `research` directory with this extension in `crossed` and the Python and C++ inputs it imports in sibling directories. It can be extracted independently. The extension alone can also be placed at `research/crossed` in the pinned checkout. The original proofs and their larger verification packages are upstream inputs, with links above. The archive verifies the new part, including the inequalities specific to this extension.

From the archive root, use a Linux environment with Python 3.10 or newer, GNU C++17 and the undefined-behavior sanitizer. The replay needs no solver, numerical libraries, network or credentials.

```sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB check.py -j 8
python3 -IB audit.py
python3 -IB case_audit.py
```

Reduce the worker count for lower memory use. The independent case audit lists 7,310 combinations of small stars and triples and checks 60 large-star obligations. The main run regenerates the trace and seven-point tables and the prefix exclusions, checks the coverage and replays the compressed duals. The separate diagnostic constructs 40 union-closed families with disjoint triples and tests 394,560 constraints on actual counts, including 519 uncrossed sides and 642 proper nonempty traces over them. It omits inequalities that require the counterexample hypotheses or local capacity exclusions. The diagnostic checks the encoding and does not replace the proofs. The duals were found with MOSEK Fusion. All reported conclusions are based on exact replay under the declared inputs. The research and code were developed with AI assistance.

The final replay accepted all 343 duals. The smallest positive margin was approximately 0.0909381 in entropy units, at 227 members with one triple and one leaf. Its exact numerator is 90938106559816408029183271972130000000000000000 at denominator $10^{48}$. A second pass using the packaged Python inputs and regenerated seven-point data returned the same integer margin for every certificate.

## Consequences and remaining cases

For maximum degree $D\le84$, a family with nonempty union has at most $2D$ members, by trimming minimal rows down to $2D+1$ if necessary. For at most fifteen columns this works through $D=113$. The [two-column deletion argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite161/README.md#feedback) therefore gives third-largest distinct column degree at least **85** in any counterexample and at least **114** on fifteen columns.

The next unrestricted size is 171. To reach 201 by the same induction one needs all odd sizes through 199 and a corresponding large-ground calculation. For fifteen columns the next size is 229. Exploratory optimizations at that size left the one-triple and two-triple cases with a single leaf as priorities, together with the one-triple antichain. There is no claim of certified coverage at 229. The input proving disjointness of triples only through 230 would also need replacement or additional cases for a larger fixed-ground search.
