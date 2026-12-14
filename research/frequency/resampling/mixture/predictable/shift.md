# A smaller omission mean with the same pointwise certificate

[Base certificate and replay](README.md) · [Labels](labels.md) · [Additional checker](shift.py) · [Output](shifted.txt) · [Research log](../../../../ongoing.md)

**Computer-assisted research draft for independent review, 13 December 2026.** For every finite union-closed family of distinct finite sets with nonempty union, the largest uniform frequency satisfies
$$
             \boxed{\displaystyle
                   p>\frac{13049022663}{32474999500}>0.40181748618.}
$$
The increase over the [unshifted certificate](README.md) is about $0.00000327844$. The target $0.425$ remains open.

We apply the change of mean from the [weighted projection investigation](../../../../weighted-projections-20261213/weighted-revised.txt) and its [rational envelope check](../../../../weighted-projections-20261213/checks/mean_audit.py) to the new predictable-coordinate comparison. We need only one plane per interval and a single additional entropy multiplier on one of the 34 higher-entropy intervals.

## 1. Two different means

Use the [same integer table](weights.txt.gz) throughout. The pointwise polynomials and rescalings stay centred at $q_0=0.598196$. For the actual random inputs take
$$
 q=0.59818252,\quad \delta=q_0-q=0.00001348,\quad
 \epsilon=0.00000002,\quad D=1.8636,\quad C=1.299 .
$$
Keep the coefficients $\kappa_0,\kappa_1,s,t$ of the base certificate. As before, let $\mu$ be the pooled law of the omission forecast and $e=\int h(x)\,d\mu(x)$. Its mean is now $q$. We prove the same local comparison
$$
                   S_0+s S_1+t S_*\ge(D+\epsilon)e .                \tag{1}
$$

The [integer checker](../check.cpp) at $q_0$ establishes pointwise inequalities on forecast rectangles with fixed functions. These hold independently of which forecast law we subsequently average against. In particular the terms containing $y-q_0$ or $x-q_0$ in the polynomials must **keep their original centre**. Their expectations change, and are explicitly included below. The positive semidefinite transfer, the fixed-parent kernel and the signal comparisons are pointwise or apply to every pooled law. For the low-entropy linearization of the feature square the denominator is the actual probability of a nonzero label, as in [§4 of the two-experiment proof](../proof.md#4-the-two-comparisons-on-rectangles). After linearization (8) there has no mean parameter.

The [additional checker](shift.py) verifies coverage at the new mean by $h(q)\le\ln2-2(q-1/2)^2<0.674$ and $0.9(0.366)+0.1q\le0.39$. Up to $e_0=1/8000$, the [tiny calculation](check.py) is rerun with $q,\epsilon$ as above. The surplus per unit of positive entropy is at least $2727465943/2500000000000$.

## 2. Recomputing the expected polynomials

For the six base coefficients of an interval set
$$
 P(e)=c_0+2c_1 q+c_2 q^2+2e(c_3+c_4 q)+c_5e^2 .
$$
This is the expected base polynomial for independent forecasts. The checker requires $c_5\le0$. For a piecewise linear function $v$ on the forecast mesh, write $M(v)$ for the value at $q$ of a supporting affine minorant. The checker finds a candidate from the lower convex hull, then separately checks the affine inequality at **every** mesh node. Thus $\mathbb E_\mu v\ge M(v)$.

**From $e_0$ to $0.366$.** The original correction $v(x)(y-q_0)+v(y)(x-q_0)$ has expectation $-2\delta\,\mathbb E_\mu v$. Put $r=\int\sigma\,d\mu$. Retaining the four additional coefficients $a,b,d,f$ of the low plane, the test becomes
$$
 P(e)+2r(a+bq+de)+fr^2 + M(-2\delta v)+t W(e,r)
                       \ge(D+\epsilon)e .
$$
Here $W=(2.846q-9r)e$ on intervals ending at or below $0.015$, $W=2.618qe$ on the other intervals starting below $0.18$, and $W=0$ when the full fixed-parent kernel is already included in the pointwise comparison. The proof of these alternatives is unchanged, using the actual mean in the elementary estimate. As $f\le0$, the difference is separately concave. All 100 endpoint comparisons pass with surplus above $0.00046$ per unit.

**From $0.366$ to $0.674$.** On a plane for $e\in[l,r]$, let $w,v_+,v_-$ be the three original piecewise linear functions. The expected correction to $P(e)$ is the mean under $\mu$ of
$$
         f_e(x)=2[(e-l)v_+(x)+(r-e)v_-(x)-\delta w(x)] .
$$
Let $h_-$ be the piecewise linear interpolation of rational lower bounds on $h$ at the nodes. Entropy is concave, so $h_-\le h$. Choose $u=0.0000425$ on $[0.620,0.625]$ and zero for the other planes. At each endpoint check
$$
               P(e)+M(f_e+u h_-)-u e\ge(D+\epsilon)e .
$$
Indeed $\mathbb E_\mu h_-\le e$. Between the endpoints interpolate the two affine minorants. They remain minorants because $f_e+u h_-$ is affine in $e$ on this interval. The value of $P$ is at least its chord. Thus the two endpoint tests cover the whole interval even when the supporting lines differ. Every coordinate uses the complete signal rule of its chosen plane before sampling. All 68 endpoint comparisons pass with surplus above $4.3\cdot10^{-9}$ per unit, with the smallest certified margin at $e=5/8$.

The checker uses the positive series for $\ln x$ in powers of $(x-1)/(x+1)$ after scaling by two, with a geometric bound when an upper estimate is needed. All numerical tests use integers or fractions.

## 3. Conclusion and reproduction

Equation (1) and the [label argument](labels.md) give the strict threshold $(1-q)C/(C-\epsilon)$ displayed above. In particular the trace inequality there, the [two-draw lift](../../../../../tensor/amplification/descent/rate/lift.md#4-when-two-draws-suffice) and the [joint rank test](../../../../../tensor/filtered-tables/union.md#2-an-entropy-bound-from-several-ranks) may all use this new baseline, since their coefficients other than $b$ are unchanged.

First run the [base certificate](README.md#3-replay) exactly as written. Its larger pointwise checks are reused. Then, from this directory with Python 3.10 or later, run

~~~sh
python3 -IB shift.py | diff -u shifted.txt -
~~~

The additional script pins the uncompressed table by SHA-256. It checks the change of mean and does not repeat the rectangle or norm tests. The underlying proof of the score comparisons and the label argument remain analytic dependencies.
