# Narrower weighted triangle comparisons and a proposed 461-set bound

[501-set proof and replay guide](../../README.md) · [Stage log](replay.txt)

Computer-assisted research draft for independent review, 13 December 2026

**Theorem.** A finite union-closed family of distinct sets with nonempty union in which every element belongs to strictly fewer than half the members has at least **461 members**. Count the empty set when present.

The [451-set argument](../451/README.md) and its prerequisites give the starting point. Assume a counterexample of size at most 460, choose one of minimum size $m$, then minimize its number of distinct ground points. Deleting a minimal member at even size preserves strict failure. Thus $m$ is odd and $451\le m\le459$. As before, normalize to include the empty set. The fourteen-point theorem and the second tree in the [425-set argument](../425/README.md) give at least fifteen and at most eighteen points. We retain fifteen distinct maximal omission witnesses and five complete edges per direction. The witnesses are the unions of all members omitting a given point.

We keep the notation and proof of the 451-set argument except for the changes below. The [original price comparison](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401) and the [power moment estimate](../433/README.md) are also prerequisites.

## 1. New comparisons

Under the tilt $F(s)=\exp(-1.45s-3.5s^2)$ let $p$ be the mean of the score $s$, $W$ its second moment, $r=p-W$, and $X,Y$ independent tilted inputs. All positively weighted columns have marginal $p$. Write $d_{ij}=\Pr(X_i\ne X_j)/2$. Under independent sampling of indices with the optimizing weights, $E d_{ij}=r$. For $\lambda=\phi(1-p)$, set $G=H(X\cup Y)-\lambda H(X)$, with natural logarithms and golden ratio $\phi$. We need
$$
 G+a(p)\ge B(E d_{ij}^2-Cr).
$$
As in the [weighted triangle calculation, §3](../../../finite401/README.md#3-entropy-gains-and-the-projected-triangle-test), we may replace $G$ on the left by the largest gain on an ordered prefix of up to three active columns.

Each of 23 new comparisons uses a $p$ interval of length .001 and a separate interval $[r_0,r_1]$ for the mean distance. This allows two improvements at once. A higher $r_0$ narrows the range of possible distances to a third column. A lower $r_1$ reduces the allowance needed when passing from a triangle to the whole family. Both endpoint tests are required, using the entire parameter box. We also choose the correction for nearly repeated columns separately for different ranges.

Here are the exact checks. Each new entry in lines.json is encoded as $(l,h,b,c,t,u,v,j,k,z)$. Divide $l,h,b,j,k$ by $10^3$ to get the endpoints of the $p$ interval, $B,r_0,r_1$ respectively. Put $C=c/10^5$, $\tau=t/100$, $\epsilon=z/10^6$, and interpolate $a(p)$ linearly between $u/10^8$ and $v/10^8$.

For three sampled indices put $d,e,f$ equal to their three distances, allowing repeated indices. Let $G_3$ be the gain on this prefix, $x=(G_3+a(p))/B$, $V=p_+(1-p_+)$ at the upper endpoint, and
$$
 L_d=2V-\sqrt{(4V-2d)(V-r_0)},\quad
 g_d=d(d-C)_+,\quad R_d(x)=(2-\tau r_1)xg_d+\tau d x^2 .
$$
Since $p_+<2r_0$, the difference $L_d-d$ is positive. The checker weighted.py proves over all feasible three-bit laws
$$
 \sum_{\rm cyc}\left[g_d(g_e+g_f)-R_d(x)+
 \frac{[g_d(g_d+\epsilon)-R_d(x)]_+}{L_d-d}(e+f-L_d)\right]\le0 .
$$
The verification uses the affine entropy lower bound in tangent.py and directed integer bounds on the remaining terms. The endpoint .411 in weighted.py enlarges the allowed range of input parameters. Every box is checked anew for the added lines. The old lines are matched exactly to the 401-set data. The separate Decimal diagnostic computes the output law directly by unions.

For completeness, each summand is nonincreasing in $x\ge0$. In the positive-part regime the coefficient on $-R_d(x)$ is $(e+f-d)/(L_d-d)\ge0$. Otherwise it is one. Replace $x$ everywhere by the maximum prefix value $x_*$. Conditional on the first two indices, $E(e+f)\ge L_d$ by the score covariance bound of the weighted triangle calculation. Thus the correction averages to a nonnegative quantity. Putting $M=E g_d$, Jensen gives $E(g_dg_e)\ge M^2$. We obtain
$$
 2M^2\le (2-\tau r_1)x_* M+\tau r_1 x_*^2,
 \qquad (M-x_*)(2M+\tau r_1x_*)\le0 .
$$
Since $M\ge E d_{ij}^2-Cr$, this proves the desired comparison.

## 2. Remaining changes in the finite calculation

* Use $N=18$ in the power moment estimate. The correction denominator becomes 17. For the empty output use $1/(451h_-^2)$ as the upper bound on $1/(mh^2)$, where now $h$ is the input normalizer as in the 451-set argument. Use the upper endpoint 459 in the final division of positive credits.
* For the one-bit test use $.370\le p\le.416$. Throughout this range $.658<H_2(p)<.679$ and $\log459<6.130$. After the chosen prefix $I$, some one of twelve remaining points has fully conditioned entropy $b_i$ and weight $w_i$ satisfying
$$
 b_i+4.5w_i\le(6.130-.658+4.5)/12<.832 .
$$
  We use an active point first even if only the zero gain bound is required. For a repeated prefix the entropy still exceeds .658. Use $q_i\ge.584$, $w_i<.187$ and the unchanged threshold .0040. The scalar endpoint checks in single.py use these constants.
* When $p\ge.400$ in the general or central selection argument of the 451-set proof, $H(X_I)\ge H_2(p)\ge H_2(.400)>.673$. Thus the respective upper limits 5.938 and 5.920 on $H(X)$ may be raised by .015, leaving the same entropy budgets 5.280 and 5.262 after the prefix. The assertion at the start of edge.test checks the endpoint. The earlier test requiring 5.878 is unchanged.

The price tree covers the full real size interval $[451,459]$ in one calculation. Each leaf uses the minimum of the same analytic function of size as in the earlier argument. The tree has 3,193 tested leaves including 1,696 on the half grid, and 100 empty boxes. Of the tested leaves, 546 use one of the new comparisons. No coefficient is extrapolated beyond its certified range. Since 460 reduces to 459, the conclusion follows.

## 3. Verification

From this directory, run the following with Bash and Python 3.10 or later. Leave assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 8 | diff -u replay.txt -
~~~

The [reference log](replay.txt) includes the integer checks for each new comparison and the final tree counts. The checker uses the standard library. The numerical search used SciPy and HiGHS to select candidate prices. The normalization, entropy inequalities, inherited results and translation to the integer tests still require independent review.
