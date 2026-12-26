# A free seven or many members on twelve points give a 601-set bound

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** Every finite union-closed family of distinct finite sets with nonempty union and every point in strictly fewer than half the members has at least **601 members**, counting the empty member if present. By [trimming](../finite501/stages/425/README.md#5-consequences-without-minimality), the third largest degree among distinct nonzero columns is at least 300.

Suppose a failure exists through 600. Minimize the number of members and then the ground size. By the [591-member bound](../finite551/multiple/README.md) and the [exclusion of larger grounds](../finite551/boundary/README.md), the normalized minimum has exactly fifteen distinct nonzero columns and odd size $591\le m\le599$. This note uses both proofs and their prerequisites. It excludes all five remaining sizes in a single interval. It makes no inference from excluding size 599 alone.

This leaves the sixteen-element question open. For a minimum taken **within families on at most fifteen points**, the [paired-input calculation](paired/README.md) now goes from the [six-pattern ceiling](../fifteen/reductions/six-patterns/README.md) of 1,415 to 633 in six calculations. This leaves 17 odd sizes from 601 through 633 under the inherited reductions. That ceiling does not hold by this argument for an unrestricted minimum.

## What the comparison needs

Use the normalization, [master inequality and signed comparison](../finite521/manuscript/main.tex), and [five-coordinate notation](../finite551/README.md#scope-and-dependencies). For simplex score $s$, put $F(s)=\exp(-1.78s-3.27s^2)$, $h=\mathbb E_U F(s)$ under the uniform law, and draw $X$ with law $\nu(A)=F(s(A))/(mh)$. Let $Z$ be the union of two independent draws. All active marginals equal $p$. Write $W=\mathbb E_\nu s^2$, $\lambda=\phi(1-p)$ and $M=599$.

For a list $I$ of up to three active points, $G_I=H(Z_I)-\lambda H(X_I)$. Write $G$ for the same difference on all points, and $G^\#=G+R+D_J$ including the reference divergence and row-price slack. The comparison normally reserves $\delta$ by checking $G^\#-G_I\ge\delta$ for every list. In [run.py](run.py) the earlier tests through code 48 still do this. They follow the 591 calculation on the new size interval, keeping the conservative denominator 587 in the additional witness bounds. The inherited boundary enumeration already includes all odd sizes through 599.

**Only code 49 changes the list requirement.** Each of its [143 boxes](panel.json) uses a signed comparison, possibly with a Gram correction or an extended interval. Write $C$ for its distance threshold, the fourth entry of the comparison row divided by $10^5$. It suffices to verify the reserve for the empty list and for lists containing a pair of distance $d>C$, where $d=\Pr_\nu(X_i\ne X_j)/2$.

Indeed the empty list gives $\Gamma=G^\#-\delta\ge0$. In the signed inequality of the 521 proof use the common $x_*=(\Gamma+a(p))/B$, with the original comparison coefficient even for extensions. For a triple with any distance above $C$, the checked reserve gives $x_*\ge(G_I+a(p))/B$, so monotonicity applies. Otherwise all three $g_d=d(d-C)_+$ vanish. Each cyclic term becomes $-R_d(x_*)-k_*x_*n_d\le0$ and $h_d=R_d(x_*)$. In descending distance order $d,e,f$, the Gram correction is nonpositive for $f>V$, and otherwise at most $.98(h_d+h_e)$. Thus the same inequality holds directly. Averaging at this common value and the extension argument are unchanged.

Subtract the inherited empty-output credit from the required reserve and denote the remaining target by $\gamma$. Choose the last coordinates outside $I$. For input and output conditional entropies $b,b'$ given preceding coordinates, their contribution is $\Delta=b'-\lambda b$. Other increments are nonnegative. A free set contains no nonempty member, so the empty history on preceding coordinates forces omission throughout a free final block.

## When a free seven is available outside the list

This always applies to the empty list by the [fourteen-point lemma](../finite551/seventeen/free-seven.md). Take any such seven. Build the suffix backwards by selecting a lightest eligible bit, eligible meaning $b<.018$ given all other coordinates except those already selected. Stop when none is eligible. Put the unselected bits immediately before this suffix. They each give at least the [improved high-bit bound](../finite551/six/README.md#high-bits-and-the-last-bit) $H$ at threshold .018. Removing conditioning can only increase conditional entropy, so selected weights are nondecreasing.

For $n>0$ selections the common target is
$$
 A_n=\max\{H,(\gamma-(7-n)H)/n\}.
$$
Add the following adjustments in units of $1/(1000M)$ in selection order, zero in all other cases. Round targets and adjustments upwards.

| $n$ | Adjustments |
|---|---|
| 5 | 35, 30, 30, 25, −120 |
| 6 | 60, 60, 50, 40, 20, −230 |
| 7 | 100, 90, 80, 60, 20, −40, −310 |

Each row sums to zero. At position $j$ starting with 1, with weight bin upper endpoint $u$, the cumulative weight is at most $\min(ju,j/n)$. The average of the first $j$ is at most the overall average. Use this cap and $j-1$ previous selections in the [direct or slope test](../finite551/six/README.md#selecting-the-bits-charged-to-edges).

For the bits that need an edge estimate take nine tenths of their slope estimates and one tenth of the exact increments. The input coefficients are checked positive. Apply the [joint payment](../finite551/six/README.md#joint-payment-for-any-subset) to just these bits. Use the discount $\sum_{i=0}^{n-1}.933^i/n$ and a share $1/n$ of ordinary slack, valid for any smaller charged subset. The [ordered four-base estimate](../finite551/sixedges/README.md#four-ordinary-bases) spends at most $3/8$ of the weighted degree deficit in each direction. The replay requires the price coefficient $t\ge21/8$ for seven directions. [seven.py](seven.py) retains the tenth-coefficient norm drop, lower chords and directed rounding of the [dense calculation](../finite551/dense/ten.py).

Two cases need the [multiple-witness estimates](../finite551/multiple/README.md#more-unpaired-omissions).

* With no selection, if a weight is at least .400, take its mark credit. Otherwise apply the six-witness estimate on any six of the seven and put its chosen direction last. The extra high bit retains its baseline. As before, take the smaller of the middle surplus and the witness payment.
* With one selection of weight at most .500, take six of the seven including this direction. For five through ten edges the projection supplies another direction with a nonempty unpaired omission. If the combined weight is at most .667, put that direction immediately before the low bit and use the projected middle or one-witness estimate. The [collapse identity](../finite551/collapsed/README.md#the-divergence-retained-by-collapsing-a-block) now has exponent $10/9$ in its reference norm, still at least either lift reference. If the combined weight exceeds .667, the other direction weighs more than .167, so use its mark credit instead. Its mark cannot be an ordinary base of the selected direction. The checker takes the minimum over these alternatives. For at least eleven edges use the selected mark and ten ordinary bases alone. Above weight .500 use just the ordinary ordered estimate for any edge count.

For two or more selections no witness supplement is used.

## When there is no free seven outside the list

Now $I$ contains a pair of distance $d>C$. Take twelve points $V$ outside $I$ and let $\mathcal P$ be the nonempty members contained in $V$. The [integer counting lemma](count.md) gives $|\mathcal P|\ge189$. We use only 188. Set $x=1-p_- -C$ with the box lower endpoint $p_-$. The probability of avoiding both columns is $1-p-d\le x$. Thus
$$
 \nu(\mathcal P)\le x-1/(mh),\qquad \Pr(Z\in\mathcal P)\le x^2 .
$$
The first inequality removes the empty member. The second requires both independent draws to avoid both columns.

Let $y_A=Y_0(s(A))/m$ be the positive reference of the master inequality and $z_A=\Pr(Z=A)$. For $D(z,y)=z\log(z/y)-z+y$ use on $\mathcal P$ only
$$
 D(z,y)=D(z,e^{-1/4}y)+(1-e^{-1/4})y-z/4 .
$$
This leaves the empty credit unchanged. For $e=.44,.46,\ldots,.90$ take a lower bound $L_e$ on $Y_0(s)+eF(s)/h_+$ for $0\le s\le1$. Then
$$
 \sum_{A\in\mathcal P}Y_0(s(A))
 \ge 188 L_e-e(Mx-1/h_+).
$$
Indeed the sum of $F/h_+$ is at most $m\nu(\mathcal P)$. Use the largest resulting lower bound $Z_0$. The checker uses intervals of width .0005, the smaller endpoint of the concave quadratic in the exponent of $Y_0$, and right endpoints for the decreasing terms. In units of $m$ times the gain the reserve is at least
$$
 P=.221 Z_0-Mx^2/4
$$
with the checker rounding down and verifying nonnegativity.

The remaining divergences have references at least $.77 y_A$. For the joint payment the norm drop $\sum v_i-\|v\|_{10/9}$ is homogeneous and coordinatewise nondecreasing by the triangle inequality. Thus using $.77$ times each original reference in the edge table is safe. This step uses monotonicity of the norm drop only. The row-price slack and the input law are unchanged.

Choose a [free six among the twelve](../finite551/six/README.md#finding-six-coordinates). Use the preceding low-bit selection with six positions, common target $a=.8/M$ rounded up, cumulative weight bounded by one, at most five previous selections and no witness supplements. The checker requires $H\ge a$, the reduced-reference payment at least $Ma$ in scaled units for every charged bit, and $P+6Ma\ge M\gamma$. Since $P\ge0$ and $m\le M$, the total gain is at least $6a+P/m\ge\gamma$. This completes the signed comparison in the second case.

## Verification

Use the [591-member replay](../finite551/multiple/README.md#replay) and [sixteen-column replay](../finite551/boundary/README.md#replay) with their prerequisites. This extension checks the new counting certificate and the interval 591 through 599. It imports pinned earlier routines and relies on the previously verified comparisons. The [partition update](patch.json) changes ten leaf certificates and divides one more box into three. The [two additional Gram rows](extra.json) are verified here. The [panel](panel.json) specifies where to use code 49. The verifier checks the box and mode, and requires every leaf to pass.

Run from this directory with Python 3.10 or newer, assertions enabled. The final argument is the worker count. No solver or third-party Python package is required for these two replays.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB interior.py | diff -u interior.txt -
python3 -IB run.py ../finite551/frontier 12 | diff -u replay.txt -
~~~

The [count replay](interior.txt) uses 152 nonzero integer multipliers. The [interval replay](replay.txt) covers 1,797 leaves. The older methods handle 1,654, and both cases of the new test pass on the remaining 143. Each leaf represents a parameter box that can cover many families. The checks certify the numerical inequalities subject to the mathematical reductions above and the cited inputs. Independent mathematical review is still needed.
