# Recovering the discarded part of the weighted triangle estimate

Research note for independent review, 13 December 2026

This strengthens the sufficient three-bit test in [Section 1 of the 461-set argument](stages/461/README.md). It does not require a new assumption on the underlying family. The point is that clipping a negative value in the test creates room in the final comparison.

Keep the notation of that argument. Put $n_d=d(C-d)_+$ and $K=2+\tau r_1$. In place of the previous inequality with right side zero, it suffices to verify
$$
 \sum_{\mathrm{cyc}}\left[
 g_d(g_e+g_f)-R_d(x)
 +\frac{[g_d(g_d+\epsilon)-R_d(x)]_+}{L_d-d}(e+f-L_d)
 \right]\le K x\sum_{\mathrm{cyc}} n_d.
$$
The right side is nondecreasing in $x$. We can therefore replace $x$ by $x_*$ on both sides exactly as before. The [separated prefix argument](Frankl-separated-prefix.md) still applies, since a triple with no long edge has nonpositive left side.

Take expectations for three independently sampled indices. Let $M=E g_d$ and $N=E n_d$. The covariance estimate and Jensen step give
$$
 (M-x_*)(2M+\tau r_1x_*)\le K x_* N.
$$
If $M>x_*+N$, the left side strictly exceeds the right side, including when $x_*=0$. Hence
$$
 E d^2-Cr=M-N\le x_*.
$$
This is exactly the comparison used in the price argument. Equality of two sampled indices causes no difficulty because $n_0=g_0=0$.

For interval verification the minimum of $n_d$ on a closed interval is attained at an endpoint, by concavity before truncation. Use the sum of the three lower bounds multiplied by $K$ and a nonnegative lower bound on $x$. The checker rounds this product down before each of its two upper-bound tests.

For example, the first ten entries of the following line use the encoding of the 461-set proof. The last entry is the number of boxes visited by the integer check.

~~~
388 389 4682 25600 480 182775 216449 216 224 900 70659
~~~

Run the [checker](stages/461/Frankl-signed-triangle.py) in the [461-set directory](stages/461/).

~~~sh
python3 -B Frankl-signed-triangle.py
~~~

This example checks a local inequality only. It is independent of the existing 461-set certificate.
