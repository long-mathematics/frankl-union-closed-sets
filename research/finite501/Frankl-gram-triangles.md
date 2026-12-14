# A Gram matrix correction to the signed triangle bound

Research draft for independent review, 13 December 2026

The [signed triangle argument](stages/471/README.md) tests all three-bit distributions separately. A distribution that is difficult for that test may occur only rarely among the triples of a single family. This note uses a positive semidefinite matrix to account for that restriction. The correction is useful when all three distances exceed the Bernoulli variance.

## The inequality

Use the tilted input and active columns of the [461-member calculation](stages/461/README.md). Write $p$ for their common mean, $p\le p_+<1/2$, and put $V=p_+(1-p_+)$. Draw indices independently with the optimizing weights. For two columns let $d_{ij}=p-E(X_iX_j)$. On a sampled triangle write $d\ge e\ge f$ for its three distances. Use the notation of the signed calculation, with $C\ge V$, and put
$$
 U_d=g_d(g_d+\epsilon)-R_d(x),\quad h_d=(-U_d)_+,\quad
 D_d=(e+f-d)/(L_d-d).
$$
Move the payment for negative terms to the left. The old expression to be bounded above by zero is
$$
 T=\sum_{\rm cyc}\big[g_d(g_e+g_f-g_d-\epsilon)
       +D_d(U_d)_+-h_d-(2+\tau r_1)x n_d\big].
$$
Use $\alpha=98/100$, or any $0\le\alpha\le1$. It suffices to verify $T+J\le0$ at $x=(G_3+a(p))/B$, where
$$
 J=\begin{cases}
 \alpha(1-f/V)(h_d+h_e),& f\le V,\\[3pt]
 -\dfrac{2\alpha}{V^2}\displaystyle\sum_{\rm cyc}
   \sqrt{h_d h_e}\,[V(f-V)+(d-V)(e-V)],& f>V .
 \end{cases}
$$
The conclusion is the same bound $E d^2-C E d\le x_*$ with the common maximum prefix value $x_*$ used there. Either type of test can be chosen separately for each parameter box.

## Proof

The matrix $K_{ij}=V-d_{ij}$ is positive semidefinite. It is the covariance matrix of the columns plus the constant matrix with entries $V-p(1-p)\ge0$. For a fixed index $i$, project the Gram vectors orthogonally off the vector of $i$. The resulting inner product at $j,k$ is
$$
 K^{(i)}_{jk}= V-f-(V-d)(V-e)/V,
 \qquad (d,e,f)=(d_{ij},d_{ik},d_{jk}).
$$
Here the edge names need not be sorted. At a **common** value of $x$ put $w(d)=1_{d>V}\sqrt{h_d}$. Conditional on $i$, the mean of $w(d)w(e)K^{(i)}_{jk}$ over $j,k$ is the squared norm of a weighted vector sum. Thus $2\alpha/V$ times the sum of the three vertex contributions has nonnegative mean.

When all distances exceed $V$, that sum with its factor equals $J$. Otherwise, in sorted order, only the vertex incident with $d,e$ can contribute. When both exceed $V$ its inner product is at most $V-f$. The inequality $2\sqrt{h_dh_e}\le h_d+h_e$ gives the first branch of $J$. If fewer than two distances exceed $V$, the sum is zero and the same bound holds.

In the first branch the remaining coefficients on $-h_d,-h_e$ are nonnegative. In the second branch $J$ is nonincreasing in $x$, since each $h$ is nondecreasing. Therefore $T+J$ is nonincreasing in $x$ in both branches. The common maximum may replace the individual values before taking expectations. If none of the distances exceeds $C$, all the $g$ terms vanish and $T+J\le0$ at any nonnegative value. This also permits the [separated prefix](Frankl-separated-prefix.md). As $E J\ge0$ at the common value, the signed averaging argument applies unchanged.

## Integer test

Use the ten integer parameters and scales of the 461-member calculation. On a box with shortest distance bounded below by $l\le V$, use a lower bound on $1-\alpha(1-l/V)$ for the two coefficients on the negative parts. This is safe even when the box crosses $V$. The upper affine estimate for $U$ then uses the two slopes given by that coefficient and the upper bound on $D$. For an upward kink use the secant across the affine range when the range crosses zero. For a downward kink either supporting line suffices.

If the whole box has $f>V$, bound $h_d$ below by the negative part of the interval upper bound on $U_d$. Take the integer square root of the product of the two lower bounds. Multiply by the lower endpoint bound on the bracket in the second branch and round the resulting payment down. The payment is valid in both the direct and affine tests.

## The correction can change the outcome

Take three bits of marginal .3885 with all three distances .274 and probability .022 that all are one. Use the row $(388,389,4682,25565,315,69930,100261,214,220,475)$ from gram.json. The input distribution gives .156 to the empty trace, .1815 to each singleton, .0925 to each doubleton and .022 to the full trace. With the interpolated price at the midpoint, the old signed expression is **positive**, between .000014136526 and .000014136527. The new expression is **negative**, between −.000004694865 and −.000004694864.

In the [501-set directory](README.md), run `python3 -IB example.py` and compare with example.txt. This test forms the output distribution by all 64 unions and encloses the logarithms with rational series bounds. It distinguishes the two pointwise tests at the same coefficients. It does not assert that this distribution extends to a counterexample.
