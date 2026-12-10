# A quadratic test for unions

All section and equation references in this chapter are to the [paper on entropy and coordinate deletion](frankl_general.pdf), unless specified otherwise. We extend the bounds in its Sections 1 and 2 by including the second moment of the union's score in the test function. In the frequency problem take $E=\mathcal F$, with no restriction on the ground set, and suppose the maximum frequency fraction is at most $P$. In the linear bound take $E$ as in Section 2 and suppose a separating counterexample satisfies $m\le6n+1$. The maximum residual frequency fraction is then at most $.4$. In either case set $N=|E|$ and $H=\ln N$.

We exclude all three intervals below in the frequency problem. The linear bound uses only the last interval, with $P=.4001$ as a common upper bound. The parameters $L,\Gamma$ are fixed on each interval.

```math
\begin{array}{c|c|c|c|r}
P & H & L & \Gamma & \text{final boxes}\\ \hline
.41 &[45,53]&23&21.5&1265\\[0pt]
.405 &[60,75]&35&13.5&2128\\[0pt]
.4001 &[90,105]&60&7.6&3513
\end{array}
```

The key extra information is the second moment of the overlap of two independent inputs. A small overlap moment improves the quadratic test. A large moment forces two active columns to occur together infrequently, which improves the entropy estimate when these columns are revealed first.

### A pair of columns

Use the notation and tilted law of Section 1, with the indicated $L$. Thus $X,X'$ are independent with law $\nu$, $Z=X\cup X'$, $S(A)=\sum_{i\in A}w_i$, $x=S-p$, $\mathbb E_\nu x=0$, and every column with $w_i>0$ has marginal $p$. Call these columns active. As before $d=D(\nu\Vert U_0)\le L(P-p)$, with $U_0$ uniform on $E$. Use $c=.38196$, $u=1-c$.

In all ranges $p>.35$. Otherwise let $H_0$ be the lower endpoint of the interval and take $f=0$ in (1.3). We get

$$
u\ln\left(\frac{|\mathcal F|}{N}\right)\ge H(c-p)-(1-p)d
\ge H_0(c-p)-L(1-p)(P-p)
\ge H_0(c-.35)-.65 L(P-.35).
$$

The quadratic in the middle decreases on $[0,.35]$ in each case. The last expression is positive in the first two ranges, whereas $|\mathcal F|/N=1$. In the last range it exceeds $1.1u$, whereas $|\mathcal F|/N\le 2+1/N<3$.

Write $d_{ij}=\Pr(i,j\in X)$ and $\tau=\min_{i,j}d_{ij}$ over active indices, allowing equal indices. Choose a minimizing pair, put $s=1-2p+\tau$ and $q=1-p$. The distributions of the two input bits and the two output bits in the order $00,01,10,11$ are

$$
a=(s,p-\tau,p-\tau,\tau),
\qquad
b=(s^2,q^2-s^2,q^2-s^2,1-2q^2+s^2).
$$

If the indices coincide, the two-bit observation simply repeats one bit. Revealing this pair first, and applying the conditional chain rule argument for (1.1) on all other coordinates, gives

$$
\mathcal H(Z)\ge \frac{1-p}{u}(H-d)+\Delta,
\qquad
\Delta=\mathcal H(b)-\frac{1-p}{u}\mathcal H(a)\ge0.
$$

The last inequality follows by applying (1.1) to the pair alone. Thus we may add $\Delta$ to the exponent on the left of (1.3).

### The overlap moment

Write $D=p(1-p)$, $T=S(X\cap X')$, $a_+=\mathbb E_\nu\max(x,0)$ and $v=\mathbb E_\nu x^2$. Then $\mathbb E T=p^2$. Two estimates for $\mathbb E T^2$ will be combined. First, $\tau\le d_{ij}\le p$ gives $d_{ij}^2\le(p+\tau)d_{ij}-p\tau$ on the active indices. Consequently

$$
\mathbb E T^2=\sum_{i,j}w_iw_jd_{ij}^2
\le p^3-\tau D.
\tag{C.1}
$$

For the second estimate let $k=p^2-\tau$ and define

$$
R(p,\tau)=p^3-2\tau p^2+\tau^2-2(p^2-\tau)^2-(p-2p^2+\tau)^2.
$$

We need the second estimate only when $\tau\le.08$, so assume this and note $k>0$. The matrix $H_0=(d_{ij}-\tau)$ on the active indices is entrywise nonnegative and positive semidefinite. Indeed it is the covariance matrix of the input bits plus $k$ times the all-ones matrix. Write

```math
u_i=\sum_j w_j(d_{ij}-\tau)
=k+\mathbb E[\mathbf1_{\{i\in X\}}x(X)].
```

Set $\theta_i=1$ if $u_i\le k$ and $\theta_i=k/u_i$ otherwise. Form $K$ by multiplying the $`i`$ th row and column of $H_0$ by $\sqrt{w_i\theta_i}$ for each $`i`$. Then $K$ is positive semidefinite and each eigenvalue is at most $k$. To see the upper bound use the positive vector $z_i=\sqrt{w_i/\theta_i}$. We have $(Kz)_i/z_i=\theta_i u_i\le k$, so conjugation by the diagonal matrix of $z$ gives a nonnegative matrix with row sums at most $k$. Its eigenvalues have modulus at most $k$.

The trace of $K$ is at most $p-\tau$. Since $p-\tau\ge2k$, the sum of squares of the eigenvalues is at most $2k^2+(p-\tau-2k)^2$. Indeed the vector with entries $k,k,p-\tau-2k$ in decreasing order has its first and first two partial sums at least as large as those for the eigenvalues, and its total dominates their total. Apply convexity of the square under weak majorization, padding either list by zeros.

We can undo the scaling in the sum of squares. Since $1-\theta_i\theta_j\le(1-\theta_i)+(1-\theta_j)$ and $0\le d_{ij}-\tau\le p$, we have

```math
\begin{aligned}
\sum_{i,j}w_iw_j(d_{ij}-\tau)^2-\mathop{\mathrm{tr}}\nolimits K^2
&\le2p\sum_i w_i(1-\theta_i)u_i\\[0pt]
&=2p\sum_i w_i(u_i-k)_+\\[0pt]
&\le2p\,\mathbb E[S(X)\max(x(X),0)]\\[0pt]
&\le2p(pa_++v).
\end{aligned}
```

Using $\sum_{i,j}w_iw_jd_{ij}=p^2$ now yields

$$
\mathbb E T^2\le p^3-R(p,\tau)+2p(pa_++v).
\tag{C.2}
$$

We use the elementary estimate

```math
\Delta+30\max\{\tau p(1-p),R(p,\tau)\}\ge 4.9p-1.592
\qquad(.35\le p\le.41,\ 0\le\tau\le p).
\tag{C.3}
```

For $\tau\ge.08$ the first term in the maximum alone suffices, since $30\cdot.08\cdot.35\cdot.65>4.9\cdot.41-1.592$. The remaining rectangle is verified below.

As $\mathbb E[T\mid X]=pS(X)$ and $x(Z)=p+x(X)+x(X')-T$, we obtain

$$
\mathbb E x(Z)=D,
\qquad
\mathbb E x(Z)^2=p^2-2p^3+(2-4p)v+\mathbb E T^2 .
$$

Use the quadratic $f_0=25x-30x^2$. By (C.1), (C.2) and (C.3), $\Delta+30(p^3-\mathbb E T^2)$ is at least $4.9p-1.592-60p(pa_++v)$. When $\tau\ge.08$, (C.1) suffices by itself. This quantity $\Delta+30(p^3-\mathbb E T^2)$ is also nonnegative by (C.1). Consequently

$$
\Delta+\mathbb E f_0(Z)\ge
(25-30p)D-30(2-4p)v+\bigl(4.9p-1.592-60p(pa_++v)\bigr)_+ .
\tag{C.4}
$$

### Bounding the terms of the test

For $V=Lx(X)$ we have $\mathbb EV=0$ and $\mathbb E e^V=e^d$. The following bounds use only these identities and the range of $x$,

```math
a_+\le A=\frac1L\min\big\{d+1,5(e^d-1+.006)\big\},
\qquad
v\le B=\min\left\{A,\frac{p^2(e^d-1)}{Lp-1}\right\}.
\tag{C.5}
```

Indeed $\Pr(V>z)\le\min(1,e^{d-z})$ for $z\ge0$. Integration gives the first bound on $a_+$. The second follows from $.1|z|\le e^z-1-z+.006$ and $\mathbb E|V|=2\mathbb E V_+$. The scalar estimate follows by maximizing on each half-line, giving the values $1.1\ln(1.1)-.1$ and $.9\ln(.9)+.1$, both below $.006$ by the cubic upper bounds for the logarithms. Next, $-p\le x\le1-p$ and $\mathbb E_\nu x=0$ give $v\le(1-p)a_++pa_+$. Finally $(e^z-1-z)/z^2$ increases by its integral representation in Section 1. Evaluating it at $-Lp$ and discarding $e^{-Lp}$ in the numerator gives the other bound on $v$.

For $-.41\le x\le.65$ we use

$$
e^{25x-30x^2}\le 1+25x+\Gamma(e^{-Lx}-1+Lx).
\tag{C.6}
$$

Put $x_0=.05$ for $L=23,35$ and $x_0=.02$ for $L=60$. For $x\le x_0$ it suffices to bound $e^{25x}$ on the left. The ratio of the exponential remainders is at most $25^2 e^{(25+L)x_0}/L^2$ by the same integral representation. For $x_0\le x\le.65$ the checker discards the positive term $\Gamma e^{-Lx}$ and checks the inequality on intervals of length $1/5000$. The quadratic is maximized at the closest point to $25/60$ in each interval, enclosed by rounding that point in both directions.

In the frequency problem use $f=f_0$. In the residual problem, where $L=60$, change $f$ to $-8$ only on the removed rows with $S\ge.99$. Their output probability is at most

$$
\exp(2d-60(.99-2p))\le\exp(-60(.99-2P))<1/70000
$$

by Markov applied to $\exp(60(x(X)+x(X')))$. Since $f_0\le6$, the loss in (C.4) is below $.001$. At most $100$ removed rows have $S<.99$, by the weight sum as in Section 2. Thus all removed rows contribute at most $(1+e^{-90})e^{-8}+100e^{6-90}<.001$ to the right of (1.3).

It follows from (C.6), $\mathbb E_{U_0}x\le P-p$ and $\mathbb E_{U_0}e^{-Lx}=e^{-d}$ that in either case a necessary inequality is

$$
\begin{aligned}
\exp\bigg(&\frac{H(c-p)-(1-p)d}{u}
 +(25-30p)D-30(2-4p)B-.001\\
&+\bigl(4.9p-1.592-60p(pA+B)\bigr)_+\bigg)\\
&\le1+25(P-p)+\Gamma\bigl(L(P-p)-1+e^{-d}\bigr)+.001.
\end{aligned}
\tag{C.7}
$$

### Verification

Run `python3 -IB verify_quadratic.py` with Python 3.10 or later. The checker uses only standard-library integer arithmetic, at scale $10^{18}$. It verifies (C.3) in 31,827 boxes, verifies (C.6) and the numerical constants, and refutes (C.7) in the box counts of the table above. The final calculation covers $.35\le p\le P$, $0\le d\le L(P-p)$ and the indicated $H$ interval simultaneously. In bounding $H(c-p)$ from below it takes the smaller value at the two endpoints of the $H$ interval.

For (C.3), bound each contribution $-y\ln y$ of the output from below at the endpoints of its interval by concavity. Bound each input contribution from above by its tangent at a grid point near the interval midpoint. In the spectral expression $R(p,\tau)$, $p^2-\tau$ is positive on the tested rectangle and $p-2p^2+\tau$ decreases with $p$. All zero probabilities use the continuous value. The routine for $-\ln y$ reduces the argument by powers of two to $[1/2,1]$, then sums the first twenty terms of $2\sum_{j\ge0} t^{2j+1}/(2j+1)$ with $t=(1-y)/(1+y)$. For $t\le1/3$ the tail is less than one unit at the working scale. Rounding down $t$ and its square costs at most one and two units respectively. The recurrence for odd powers keeps the error below three units because $1+2/3+3/9<3$. Each doubled term after division loses at most eight units. Combining at most thirty series therefore loses less than 5,000 units. The exponential routine is the one used in Section 2.

For (C.7) write $[p_1,p_2]$ and $[d_1,d_2]$ for a box. The bounds for $A,B$ in (C.5) use $d_2$, with $p_2$ in the numerator of the variance term and $p_1$ in its denominator. In (C.4) use that $p(1-p)$ increases throughout this range. All remaining terms take outward bounds at the appropriate endpoints. The check stops only at a strict exclusion or an empty box.

Combined with the earlier ranges in Sections 1–2 and Appendices A–B, this gives $`p_*>.41`$ through $`e^{53}`$ members, $`p_*>.405`$ through $e^{75}$, and $p_*>.4001$ through $e^{105}>10^{45}$. The residual bound $m>6n+1$ extends through $N\le e^{105}$.
