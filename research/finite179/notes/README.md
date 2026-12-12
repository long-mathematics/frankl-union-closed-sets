# Counting pairs inside principal ideals and a proposed 179-member bound

Research draft for independent review · 12 December 2026

**Claim.** In a union-closed family of at most 178 distinct finite sets with nonempty union, some point belongs to at least half the sets. The empty set counts if present. The claim uses the earlier computer-assisted bounds and the exact calculations below.

## 1. Inputs

Suppose a smallest strict counterexample has at most 178 members. The preceding [177-member argument](five.md) and the [marked-output correction](MARKED-OUTPUTS.md) leave 177 and 178. An even minimum is impossible, since deleting a minimal member preserves union closure and strict failure. Minimize the number $n$ of distinct nonzero columns after minimizing family size. Apply the normalization, stable compression and projection results of [the rank argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md) and its references. Use the earlier fifteen-column exclusion in [columns.md](columns.md) with the same correction. All upstream mathematical dependencies and separate certificate packages remain necessary.

Here $m=177$, $D=88$. Remove the empty set, the top and the $n$ maximal omissions. The top and omissions are called marks. The $L=m-n-2$ remaining ordinary rows form $R$, with ordinary degrees $2\le d_i\le t=D-n$. In particular $16\le n\le86$. The degree bound for a nonmaximal column also follows by domination by a maximal column, which occurs in exactly $n$ marks. The disjointness and isolation results for triples in [crossed-splits.md](crossed-splits.md) apply. A center with five leaves would require $5(2^5-1)+n-5>D$. Four leaves require $75+n-4\le88$, possible only for $n\le17$ here. For the large stars this package uses the corrected marked terms in `finite159/cuts.py` and `finite159/bundle.py` directly.

Keep the score alternatives of [columns.md](columns.md) and the five-element argument of [five.md](five.md). The table checks are run anew. In particular 89 members missing a point exceed the upper bounds 72, 85 and 86 in the corresponding four- and five-element arguments. The same indexed collections of triple counts and column orders suffice.

## 2. An exact counting identity

Give each member of $R$ weight one and the empty set weight $c$ as in the preceding entropy calculation. For each nonempty output $B$ let $w_B$ be the weighted number of ordered pairs with union $B$. This includes the possible marked outputs. Put
$$
 T_U=|\{A\in R:A\subseteq U\}|,\qquad Q=L-t.
$$
For each ordinary $U$,
$$
 \sum_{\emptyset\ne B\subseteq U} w_B=T_U^2+2cT_U. \tag{1}
$$
Both inputs must be contained in $U$, and the pair of empty inputs is excluded. The nonempty outputs belong to the family by closure.

Fix a cutoff $b\ge8$. Call the ordinary rows $U$ of size at least $b$ upper rows and write $H$ for an upper bound on their number. If $u=|U|$ and $s=n-u$, define
$$
 g_j(U)=|\{A\in R:|A\setminus U|=j\}|,\qquad
 \delta_U=st-\sum_j jg_j(U)=\sum_{i\notin U}(t-d_i)\ge0.
$$
In particular $g_0(U)=T_U$. Since the set of ordinary rows contained in $U$ avoids every one of the $s$ outside points, $s(T_U-Q)\le\delta_U$. All first moments needed here are rank counts. In the notation $Y_{a,u,v}$ for ordered ordinary pairs of ranks $a,u$ with union rank $v$,
$$
 \sum_{|U|=u}g_j(U)=\sum_aY_{a,u,u+j}
$$
where the left sum is over ordinary rows.

### A quadratic bound

Let $1\le K\le Q$ and write $T=T_U$. For $1\le d\le s$ put $q=dL-st$ and $E=\sum_{j>d}(j-d)g_j(U)$. Then
$$
 dT^2\le(q+dK)T-qK+(L-K)\delta_U+(Q-K)E+(q-d)_+(K-T)_+. \tag{2}
$$
Indeed $dT-q\le\delta_U+E$, by bounding each positive gap $j$ by $d+(j-d)_+$. For $1\le T<K$, the product $(dT-q)(T-K)$ is at most $(q-d)_+(K-T)$. For $K\le T\le Q$ the product is at most $(Q-K)(\delta_U+E)$. For $T>Q$ split $T-K=(Q-K)+(T-Q)$ and use $dT-q\le st$ and $s(T-Q)\le\delta_U$ on the second term. This proves (2).

The twelve leaves listed in `gap.json` use (2) with the last four available values of $d$ or all values if fewer. They use a common nonnegative variable `tsq` at each upper rank, the sum of $T_U^2$. The other leaves with rank intervals use the simpler consequence for $d=s$,
$$
 T^2\le(Q+K)T-QK+\lceil L/s\rceil\delta_U+(Q-1)(K-T)_+. \tag{3}
$$

## 3. Coupling (1) to entropy

Let $h_B$ count upper rows containing an ordinary output $B$ of rank $a$. We can take
$$
 h_B\le h=\min\left(H,t+a-1,\sum_{u\ge\max(a,b)}^{n-2}\binom{n-a}{u-a}\right).
$$
The middle bound follows even with $t$ since each such row contains a fixed point of $B$. The last bound counts possible supersets. The package uses a positive $H$, increasing a zero upper bound to one if needed.

Sum (1) over the upper rows and drop all marked terms from the left. For $a<7$ use $w_B\ge1+2c$ for ordinary outputs by the diagonal and empty partners. For each ordinary output of rank $a\ge7$, place a fraction $h_B/h$ of its population and mass into a first group and the rest into a second group. A marked output at the same rank goes wholly to the second group. The first population and mass are
$$
 p_a=h^{-1}\sum_{u\ge\max(a,b)}Y_{a,u,u},\qquad
 y_a=h^{-1}\sum_{B\in R,\ |B|=a} h_B w_B.
$$
Consequently the lower bound on the left of the summed identity is
$$
 (1+2c)\sum_{a<7,\ u\ge b}Y_{a,u,u}+\sum_{a\ge7} h y_a.
$$
On the right, sum the rank bounds from (2) or (3) and add $2c\sum T_U$. This yields the inequality `utot` in `ideals.py`.

At each upper rank refine both groups once more, separating ordinary $B$ with $T_B<K$ from all other outputs. For one such small part let $f,v,z$ be its population, mass and sum of $K-T_B$, all with the same fractions. Together the two $z$ variables at a rank count exactly the deficit sum required by (2) and (3). The bounds used in the simpler version are
$$
 (1+2c)f\le v\le K(K+2c)f-(K+1+2c)z.
$$
The upper bound follows from $w_B\le T_B^2+2cT_B$ and the chord between 1 and $K$. For (2) subtract at least $1+2c$ for each of the $T_B-1$ proper ordinary submembers in (1). The resulting bound $w_B\le T_B^2-T_B+1+2c$ gives $v\le(K(K-1)+1+2c)f-Kz$.

Each fractional group of population $p$ and mass $y$ contributes a lower bound $y\log(y/(Lp))$ to the sum of $w_B\log(w_B/L)$ by convexity, with zero contribution for an empty group. The fractions of each output sum to one, so the original entropy argument applies. For directed rounding, all first masses combined, all small masses combined and all auxiliary copies of residual masses combined are each at most $(L+c)^2$. The analogous population sums are each at most $m$. Thus the aggregate limits for `um` and `up` are $3m^2$ and $3m$. For `rem` use $KL\le m^2$, and for `tsq` use $L^3\le m^3$.

## 4. Coverage and replay

The first 88 cases give 124 roots as in the preceding calculation. Of these, 81 need no further split. The other 43 use `ranges.json` with $b=n-6$ and $K=15$. For each such root, the intervals partition every integer from 0 to $L$ for the number $J$ of upper rows. An interval $[l,H]$ implies $(J-l)(J-H)\le0$. Expand $J^2$ using $F_aF_u=\sum_vY_{a,u,v}$. The same identity justifies the additional weighted subdivisions of [rank-products.md](rank-products.md). The 195 intervals and 12 ternary subdivisions give 300 leaves in total, with at most four ternary subdivisions on one path. There are 105 high-score leaves, 50 and 18 in the two low-score modes, and 127 without this score alternative.

Above 25 columns the prefix check uses `26 88 177 177 5`. The ordinary population plus one is at most 150. The initial cell is at most 88, the pair product at most 7,744, a full cell at most 177, the largest odd diagonal bin at most 175 and the largest setup logarithm argument at most 299. The C++ programs run with undefined-behavior checking.

From the extracted root use Linux, GNU C++17 and Python 3.10 or later.

```sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB check.py -j 10
```

The replay needs no network or optimizer. MOSEK was used to discover candidate duals. The checker uses integer arithmetic and directed logarithm bounds. Independent mathematical review remains necessary for the reductions, the reconstruction of the finite systems and the inherited results.

**Recorded run.** All 300 leaves passed. The smallest numerator was $23141349823744543220881743400040000000000000000$ at denominator $10^{48}$ in the 22-column, two-triple branch without the additional score alternatives.
