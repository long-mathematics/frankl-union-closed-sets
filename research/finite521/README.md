# A four-coordinate argument for a 521-set lower bound

Computer-assisted research draft for independent review, 16 December 2026

**Claim.** Every finite union-closed family of distinct sets with nonempty union in which every element occurs in strictly fewer than half the members has at least **521 members**, counting the empty set if present.

## Reduction and proof map

Assume a failure through 520. Minimize size and then ground size. Deleting a minimal member excludes even size. Replace a minimal member by the empty set if necessary. Adjoining a singleton injects omissions into occurrences. For a pair the same map injects rows containing neither point into those containing both. Thus neither type of member occurs. By the [fourteen-point theorem](../../entropy/finite/fourteen/README.md) and the distinct maximal omissions in the [normalization](../finite401/manuscript/main.tex), we need only $15\le n\le(m-1)/2\le259$ distinct columns and odd $31\le m\le519$. Each direction has at least five complete edges by the projection lemma in that normalization.

This calculation covers the whole range directly. It needs no earlier numerical bound on the number of members. The [master inequality](../finite401/manuscript/main.tex) uses the following changes.

* Use the tilt below with the [fixed-length avoidance tests](../finite501/stages/433/README.md) as well as the nineteen exponential tests. Use all $n$ distinct maximal omissions. The [dimension adjustment and attenuated comparisons](../finite511/README.md) now allow 244 extra columns above 15. The extra cost is affine in the number of columns, so the worse endpoint suffices.
* Use the projected comparisons and the signed comparisons, including [Gram corrections](../finite501/Frankl-gram-triangles.md). The initial list $I$ has at most three distinct points. All estimates below hold for every such list before averaging.
* Replace the last-coordinate estimate by the four-coordinate argument below. For any size interval $[a,M]$ use its endpoints independently wherever an upper or lower bound for size is needed.

The [trimming proof](../finite501/stages/425/README.md#5-consequences-without-minimality) then gives third largest degree at least 260 among distinct nonzero columns in every counterexample.

## Four light coordinates

Use the input law $X$ proportional to $F(s)=\exp(-1.78s-3.27s^2)$, with $s$ the score from simplex weights on maximal columns, $h$ the uniform mean of $F$ and $p$ the tilted active marginal. Every point has input marginal at most $p$. Pick the eight lightest among twelve points outside $I$. Their weight is at most $2/3$, and each weight is at most $1/5$ since at least five of the twelve are as heavy as the eighth.

These eight points contain at most four triples and eleven four-sets of the family by the [triple threshold of Pulaj](https://arxiv.org/pdf/1903.02317) and [Pulaj and Wood, Theorem 2.3 and introductory summary](https://arxiv.org/pdf/2301.01331). Smaller supports satisfy the same caps by the corresponding smaller thresholds. These are external inputs. At most $4\cdot5+11=31$ of the 70 four-subsets contain a nonempty member. Among 35 complementary pairs one pair thus avoids every nonempty member on both sides. Take its lighter side $T$. It has weight at most $1/3$.

## Choose a final segment backwards

Write $Z$ for the union of two independent inputs, $\lambda=\phi(1-p)$ for the golden ratio $\phi$ times the marginal absence bound, and $G=H(Z)-\lambda H(X)$ in nats. For a reveal order starting with $I$ and ending in $T$, write $b,b'$ for input and output conditional entropy of a bit given earlier bits of the respective laws, and $d$ for the probability of an input history that forces absence of this bit. In every order, the [conditional entropy inequality](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f63a11318517e830a15ddb0f448e15c08240bad9/research/finite501/stages/425/README.md) gives
$$
\Delta=b'-\lambda b\ge .381d b.
$$
The total of the increments after $I$ is $G-G_I$, independent of order.

Use endpoints $p_+,h_+$ of the box, $Q=1-p_+$ and the size endpoints $a,M$. As in the [joint output proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f63a11318517e830a15ddb0f448e15c08240bad9/research/finite501/stages/451/README.md), let $\gamma$ be the remaining gain requested after applying the empty-output credit. In that credit bound $m\Pr(Z=\varnothing)$ above by $1/(a h_-^2)$. When $\gamma>0$, assume for contradiction
$$
 G-G_I+R_*+D_J<\gamma ,
$$
where $R_*$ is the remaining divergence and $D_J$ the unused row allowance. Both are nonnegative.

For a threshold $\theta$ begin with an empty suffix. If some remaining point of $T$ has input entropy below $\theta$ conditional on all points outside the suffix other than itself, prepend it to the suffix. Repeat until no such point remains. Place the remaining points of $T$ immediately before the chosen suffix in any order. Each of those remaining points has $b\ge\theta$ because its conditioning can only decrease in information. All points in $T$ have $d\ge d_0=1/(Mh_+)$ since the all-zero history forces the whole remaining portion of $T$ to be absent. For each point with $b\ge\theta$ use the [fixed-entropy estimate](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f63a11318517e830a15ddb0f448e15c08240bad9/research/finite501/Frankl-fixed-entropy.md)
$$
 \Delta\ge .381 d_0 b + \frac{b[1.06(Q-d_0)-b]_+^2}{20(Q-d_0)}.
$$
The inherited scalar checker lower-bounds the minimum over $b\ge\theta$. We require this minimum to be at least $\gamma/4$.

## A lower bound on forced absence for the chosen suffix

At any stage after a prepend let $U$ be the current suffix, $i$ its first point, and $H_U=H(X_U\mid X_{\bar U})$. Write $\mathcal H(a,b)=(a+b)\log(a+b)-a\log a-b\log b$. Put
$$
 t=.334,\qquad \rho=\exp(-8.32t+3.27t^2),\qquad F_*=\mathcal H(1,\rho).
$$
Then
$$
 H_U\ \ge\ F_*(Q-d_i).
$$
Indeed in each exterior fibre with both values of $i$, start with all the rows containing $i$. Add the rows missing $i$ one by one. For an added row of mass $a$, the mass already present is at least $\rho a$ by the score range of $U$ and the tilt ratio. Thus unnormalized entropy increases by at least $aF_*$. The missing rows in these ambiguous fibres have total mass at least $Q-d_i$. This works even with many completions of the absent bit.

Every point in this suffix therefore has $d\ge Q-H_U/F_*$, since its own shorter suffix had conditional entropy at most $H_U$ by the chain rule. Summing its increments gives
$$
 \gamma>.381 H_U(Q-H_U/F_*).
$$
Choose $x>0$ for which the right hand side, as a function of $H_U$, exceeds $\gamma$ at both $x$ and $x+\theta$. By concavity the interval between is forbidden. Starting at zero, each prepend increases $H_U$ by less than $\theta$. Hence $H_U<x$ throughout and every chosen bit has $d\ge D=Q-x/F_*$. The checker uses a lower bound for $F_*$, verifies both endpoints and rounds $D$ down to a thousandth. It only needs one successful threshold per box.

## Joint charge on up to four low-entropy bits

For each of the $r$ chosen points, take nine tenths of the forced-absence estimate and one tenth of the exact increment. This gives $\Delta\ge\alpha b+b'/10$ with $\alpha=[9(.381)D-\phi(1-p_-)]/10>0$. Lower-bound the input term by complete edges. If $r>0$, the output terms sum to a tenth of joint output entropy given the preceding bits. The collapse argument of the joint output proof, equation (3), applies through four bits. Indeed after $j$ collapses the norm of a block bounds its sum times $2^{-j/10}$. Superadditivity of the two-vertex norm drop and averaging over collapse orders give edge coefficient
$$
 \frac1r\sum_{j=0}^{r-1}2^{-j/10}\ge (1+.93+.93^2+.93^3)/4>.965\cdot.93 .
$$
Use the last coefficient uniformly, excluding the empty output already used. There is no edge at the empty row. This consumes the remaining divergence at most once.

Use the [five-edge order and row credits](https://github.com/long-mathematics/frankl-union-closed-sets/blob/f63a11318517e830a15ddb0f448e15c08240bad9/research/finite501/Frankl-edge-shape.md), dividing ordinary lower endpoint slack by four. The distinct omission marks keep their individual credits. Each ordinary lower endpoint is charged at most four times. The table in many.py is the 511-set bin calculation with this divisor and an additional factor .93 on its two-direction output discount. Require a payment of at least $M\gamma/4$ in units of $m$ times gain for each chosen bit. Together with the other $4-r$ increments this contradicts the assumed shortfall. If $r=0$ the four scalar estimates suffice.

## Replay

From this directory with Bash, SHA-256 utilities and Python 3.10 or newer, run

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB tables.py 12 | diff -u tables.txt -
python3 -IB replay.py 8 | diff -u replay.txt -
python3 -IB audit.py | diff -u audit.txt -
~~~

The numerical arguments set worker counts and may be reduced to one. Keep assertions enabled. No optimization solver or third-party Python package is needed.

1. [tables.py](tables.py) verifies the 86 base comparisons actually used by [sizes.json](sizes.json), including parents of attenuated rows. It dispatches to tangent.py, weighted.py and gramcheck.py. The outputs in [tables.txt](tables.txt) identify the zero-based parent rows.
2. [replay.py](replay.py) checks the scalar bound, covers the parameter domain and calls [check.py](check.py) on 1,090 leaves. Another 49 boxes violate the moment constraints. The tree reuses the 511-set subdivision with a replacement price vector on the box $[312,343]\times[244,302]\times[125,250]$ in thousandths, in order $p,h,W$. Each vector works over the entire size range. For 63 leaves the verifier subdivides that range into six intervals without changing the vector. [replay.txt](replay.txt) reports the counts. Codes 0 and 1 use the initial bound alone, respectively without or with a tabulated comparison. Code 4 adds empty-output credit and code 9 uses the final four directions.
3. [audit.py](audit.py) tests constants and 1,500 floating-point examples. These are supplementary diagnostics outside the proof.

The reductions, external inputs and directed arithmetic await independent review. Size 521 and the general fifteen-point case remain open.
