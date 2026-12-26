# Joint comparison of the marked and unmarked forecasts

Computer-assisted research draft · 23 December 2026 · [Improved bound above 0.40421009919](bands/) · [Previous argument](../README.md) · [Research log](../../../ongoing.md)

For a finite union-closed family of distinct sets with nonempty union, the proposed bound on the largest point frequency is
$$
 p_* \ge \frac{15947421997}{39453612680} > 0.40420688787.
$$
This improves the [previous fraction](../README.md) by more than $0.00000172632$. It depends on the mathematical argument and [certificate](https://github.com/Puniru01/frankl-4042/tree/89ce975f63f5c2d6680535bca9ca1281b4c7088a) of [Shao and Zhou, v1](https://aixiv.online/html/2612.04396v1) (SZ), together with the earlier labelled extension and moment bounds. The additional numerical checks passed. The proof needs independent review. The unrestricted $0.425$ target remains open.

## Why a joint calculation helps

In SZ §5 the marked experiment and the unmarked experiment give separate lower bounds. Minimizing each of these over the possible forecast laws allows two different worst cases. But one draw from either resampling experiment has the **same** distribution of ordinary histories and current symbols. We can average the two integrands first and require only one set of multipliers. This works even if the templates use different grids. It does not require a common distribution of *two* returns.

More generally, suppose for a fixed coordinate and order that finitely many scores obey
$S_j\ge\mathbb E L_j(X,Y)+b_j e$, where $X,Y$ have the same joint law in each comparison and $e=\mathbb E h(X)$. For fixed convex weights $\lambda_j$, the same inequality holds for the weighted score with integrand $\sum_j\lambda_j L_j$ and coefficient $\sum_j\lambda_j b_j$. If each $L_j$ is separately affine on its grid rectangles, the weighted integrand is separately affine on their common refinement. Any valid independent-forecast multipliers can be applied to the sum. This preserves the original weights in the entropy upper bound.

## Applying the comparison to the middle coordinates

Use the [notation and equalization in §§1–2](../README.md) of the previous argument. Keep the full SZ experiment, marks, and order. We replace the proof of (3.8) only on $M$ for $.575\le e\le .58$. At a shared endpoint use either certified choice, fixed before sampling. The two rows of the marked sheet M-b05 and the single row of plain-s07 cover this range. Put
$$
 s=.5958,\qquad B=.765,\qquad \gamma=.124,\qquad
 1-w=\gamma/.13626373627,\qquad c=.1316.
$$
For independent ordinary omission forecasts $x,y$ with mean $s$ and mean entropy $e$ in nats, write $P=(xy,x(1-y),(1-x)y,(1-x)(1-y))$. For each sheet let $L^a$ be the four-vector of the original template including its row offset, with $a=m,0$ for marked and unmarked. In each experiment, (5.1) and the conditional square argument of SZ give
$$
 S^a_i\ge\mathbb E[L^a\cdot P]+(3B-1)e.
$$
Here the averaging of the linear term uses one return, whose unconditional law given the signals is the original pair law. Integrating the signals gives independent forecasts, also for the labelled version. In particular the vectors can be evaluated at the same $x,y$.

Both marked rows use the common mask with $t=.67$. Its inequality (4.6) is $\widehat K_i\le\mathbb E W(x)$ with
$$
 W(x)=.04725529043+.06152650334\min(x,1-x)
 -.01932672526\max\left(0,\min\left(\frac{x-.5}{.17},\frac{1-x}{.33}\right)\right).
$$
Set $T=\gamma W$, $b=3B-1+\gamma c$, and $L=(1-w)L^m+wL^0$ locally. Thus $\bar S_i+\gamma(ce-\widehat K_i)$ is at least the expectation of
$$
 L\cdot P+\tfrac12\big[b(h(x)+h(y))-T(x)-T(y)\big].
$$
In particular the charge is taken just once. Neither the old plain affine price nor the old marked strip minimum appears here.

Partition the range at $.575,.57625,.576875,.5775,.57875,.58$. On each successive interval $[l,r]$, use the corresponding row of [multipliers](multipliers.txt). The row gives $g,A,C$ in that order, each at the 108 sorted distinct knots of the two grids, with entries divided by $10^{11}$ and interpolated linearly. They satisfy $g,C\ge0$ and $0\le A\le b$. Put
$$
 D(x,y)=g(x)(y-s)+A(x)(h(y)-l)+C(x)(r-h(y)).
$$
By independence $\mathbb E D(x,y)\ge0$. The [exact checks](checked.txt) establish at every rectangle corner
$$
 L\cdot P+\frac{b(h(x)+h(y))-T(x)-T(y)-D(x,y)-D(y,x)}{2}
 \ \ge\ .00002770\,r .
$$
Indeed the coefficient of $h(x)$ in the numerator is $b-A(y)+C(y)\ge0$, and likewise for $h(y)$. Downward entropy rounding is safe. The grid contains $1/2$ and $W$ is convex on either half. Thus the left side is separately concave on the rectangle and the same bound holds throughout. Index the two cells in increasing order, interchanging the arms if needed. Each refinement cell uses the containing cell of each sheet, retaining the same arm order on coarse diagonal squares. Both orders there are allowed by the arm exchange symmetry of (5.1). The checks include the entire diagonal squares and adjacent boundary values.

Taking expectations proves (3.8) with rate $.00002770$ on these five intervals. The other 75 middle strips pass at this rate with their original comparisons. No new ten-atom inequalities are needed since none of the original vectors, marks or offsets have changed.

## From the local rate to a frequency

Keep the [previous §§3–4](../README.md) with $r_M=.00002770$, $r_R=.00002842$. In the small-moment argument for $z<.0000018$, replace the reserve $.000024$ by $.000030$. The verifier repeats both inequalities on $C_*$ and the upstream small-end checks. The 637 other bands are unchanged. With $K=1.389$ and $\rho=.000002$, set
$$
 \alpha=\frac{r_M-\rho}{.1916+.03562}=\frac{257}{2272200}<.000332.
$$
Then
$$
 \rho+.1916\alpha=r_M-.03562\alpha
 \le \min(r_R,.000030)-.035976\alpha .
$$
Consequently the earlier labelled inequality $(1+\delta)L\le (1-\nu)J+\nu Z$ holds at pooled frequency at most $.4042$ with
$$
 \delta=\frac{\rho+.1916\alpha}{K+\alpha}=\frac{16808}{986357125},
 \qquad \nu=1-\frac{.5}{K+\alpha}=\frac{5050607}{7890857}.
$$
Here $L$ again denotes the conditional entropy of a uniform input given its family label. For a deterministic family with at least two members, $J=L>0$ and $Z\le J$ rule out $p_*\le .4042$. Mix this family with the singleton containing the empty set, using the original family with probability $t=.4042/p_*$. Now $J=(2-t)L$, so $1+\delta\le 2-t$. This gives the stated $.4042/(1-\delta)$. A family with one member and nonempty union has $p_*=1$.

## Replay

First run the [parent replay](../replay.md), including the original template tests, using the pinned archive. With the same archive and the same precautions, from this directory run

~~~sh
set -eu
out=$(mktemp)
python3 -IBS verify_joint_grid.py "$archive" > "$out"
diff -u checked.txt "$out"
~~~

The [verifier](verify_joint_grid.py) uses exact fractions and the pinned entropy lower bounds. It checks 115,560 new corners, the other middle strips, the small-moment reserve and the final arithmetic. A floating-point linear program found the multipliers by maximizing a common lower bound at the corners of each strip. Reproduction of the proof uses only the integer witnesses. The mathematical reductions, including the original SZ argument and the labelled extension, remain separate from these computations.
