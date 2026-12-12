# A shifted variance estimate and a further tilt identity

Research draft for independent review · 12 December 2026

For a union-closed family of $m$ distinct finite sets with nonempty union, let $f$ denote the largest number of sets containing one point. The calculation gives

| Range | Proposed conclusion |
|---|---|
| $178\le m\le492$ | $f>0.4800m$ |
| $493\le m\le1000$ | $f>0.4777m$ |

This estimate alone gives **$f\ge97$ at 201 and $f\ge478$ at 1,000**. The [203-set result](../README.md) improves the first guarantee to 101 of 201. For smaller sizes use the [earlier theorem through 179](https://github.com/long-mathematics/frankl-union-closed-sets/tree/62d5593e19d0b20367ea43753314adff1bd528ea/research/finite179). The two intervals themselves do not need that theorem, a bound on the ground set, or the empty member.

## Setup

We adapt the [weighted-pair proof, pages 2–4](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/entropy/frankl_entropy.tex) and its [integer verifier](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/entropy/frequency/verify.py). Use natural logarithms. Suppose $f/m\le P$. Let $U$ be uniform on the family, $H=\log m$ and $L>0$. For nonnegative weights summing to one, write $S(A)=\sum_{i\in A}w_i$. Minimize $E_U e^{-LS}$ on this simplex and tilt $U$ in proportion to $e^{-LS}$ to obtain $\nu$. Write $p=E_\nu S$, $x=S-p$, $d=D(\nu\Vert U)$ and $M=p(1-p)$. Differentiating toward each vertex shows all point marginals under $\nu$ are at most $p$, with equality on the support of $w$. From $\nu/U=e^{d-Lx}$ and the reverse divergence,
$$
 0\le d\le LE_U x\le L(P-p),\qquad
 E_\nu e^{Lx}=e^d,\qquad E_U e^{-Lx}=e^{-d},\qquad E_U x e^{-Lx}=0.
$$

Take $X,Y$ independently from $\nu$ and put $Z=X\cup Y$. Then $E x(Z)=M$. Let $r$ be the minimum joint inclusion probability under $\nu$ of two positive-weight points, allowing repetition. Let $h_4(a,b)$ be the entropy of $(b,a-b,a-b,1-2a+b)$ and $\lambda=\frac{1+\sqrt5}{2}(1-p)$. Write
$$
 g=\max\{0,h_4((1-p)^2,(1-2p+r)^2)-\lambda h_4(p,r)\}.
$$
The entropy of $Z$ is at least $\lambda(H-d)+g$. Reveal an attaining pair first and compute the two entropies exactly. For each remaining coordinate condition the output on both input histories. The conditional absence probabilities are independent and identically distributed with mean at least $1-p$. Apply the Chase–Lovett binary entropy inequality $h(ab)\ge (1+\sqrt5)(b h(a)+a h(b))/4$ and average. Applying this argument throughout also gives the bound with zero gain.

Set $V=E_\nu x^2$. For independent indices $i,j$ of law $w$ put $T=p-\Pr_\nu(i,j\in X)$. Then $ET=M-V$ and
$$
 Q=E x(Z)^2=ET^2+2(1-p)V\le (p-r)(M-V)+2(1-p)V .
$$
Indeed, in $S(Z)=S(X)+S(Y)-K$, $K=S(X\cap Y)$ has conditional mean $pS(X)$ given $X$, and $EK^2=E(p-T)^2$. Expand and use $0\le T\le p-r$.

Relative entropy against the distribution proportional to $e^{Ax-Bx^2}U$ now gives the necessary inequality
$$
 \exp((\lambda-1)H-\lambda d+g+AM-BQ)\le E_U e^{Ax-Bx^2}. \tag{1}
$$

## Two improvements

**Shift the variance estimate.** The function $G(t)=(e^t-1-t)/t^2$ with $G(0)=1/2$ is increasing since it equals $\int_0^1(1-u)e^{ut}\,du$. If $p\le q$, use $t=Lx-w\ge-Lq-w$ and average under $\nu$ to get
$$
 G(-Lq-w)(L^2V+w^2)\le e^{d-w}-1+w.
$$
Take the best of $V\le M$ and the 50 bounds with $w=0.02,0.04,\ldots,1$.

**Use the tilted first moment in the comparison.** Bound the right side of (1) using
$$
 e^{Ax-Bx^2}\le c+t x+(z+u x)e^{-Lx},\qquad -0.48\le x\le1,\quad t\ge0.
$$
Taking uniform expectations gives at most $c+t(P-p)+ze^{-d}$. The free coefficient $u$ changes the quality of the pointwise bound while its entire contribution vanishes after averaging.

Each JSON row encodes the integers $[A,B,1000t,1000z,1000u]$. The verifier recomputes $c$ by bounding the maximum of the difference after removing the three nonconstant terms. It uses a grid of step $1/1000$ including both endpoints, then adds $D/(8\cdot10^6)$ for interpolation, where
$$
 D=2B e^{A^2/(4B)}+e^{0.48L}\left(L^2(|z|+|u|)+2L|u|\right).
$$
The second derivative of the difference is at least $-D$, so adding $Dx^2/2$ gives a convex function bounded above by its chords. Grid squares and products with $L$ are exact at the chosen scale. The search used floating point linear programming to suggest coefficients. Verification needs only the integers.

## Exhaustion and replay

The checker also uses (5) of the earlier proof. For $s\ge0$, $b=Lq+s$ and $k=b(1-e^{-b})/(e^{-b}-1+b)$, a necessary condition is
$$
 0\le e^{d-s}(L(P-p)-s-k)+k-(k-1)s .
$$
Indeed $v(e^v-1)/(e^v-1-v)$ is increasing by $2|\sinh(v/2)|\ge |v|$, with removable value 2. Bound this ratio below by $k$ for $v=Lx-s$ and average after clearing the denominator under $\nu$. Any smaller $k$ works too.

| Interval of $H$ | $P$ | $L$ |
|---|---:|---:|
| $[5.180,5.600]$ | 0.4800 | 3.5 |
| $[5.600,6.200]$ | 0.4800 | 3.8 |
| $[6.200,6.908]$ | 0.4777 | 4.0 |

Bisect the rectangle $0\le p\le P$, $0\le d\le LP$ and truncate using $d\le L(P-p)$. The zero test uses $\lambda(H-d)\le H$. For the remaining boxes cover all $r\in[0,p]$, discarding the bonus above 0.1. With an upper endpoint $q$ for $p$ and lower endpoint $r_0$ for $r$, use $D'=q-r_0$ and $Q\le D'M(q)+(2(1-p)-D')V$ with outward rounding. This is valid because $V\le M(p)$ before substitution. Each retained subinterval must violate (1) strictly for at least one test or the calculation fails.

Extract the verification archive, run `sha256sum -c SHA256SUMS`, then `python3 -IB check.py` with Python 3.10 or later. The integer scale is $10^{16}$. The exponential and entropy enclosures follow the earlier verifier. Exponentials use the degree-18 Taylor sum on $[0,1]$, remainder below $3/19!$, ten squarings and reciprocals. Logarithm lower bounds use the positive odd series through degree 35 for twice the inverse hyperbolic tangent after reduction to $[1,2]$. The entropy upper endpoint padding of $10^{-12}$ covers fixed point rounding and series tails as detailed in the earlier proof. The counts in `replay.txt` are visited boxes and pair intervals, independent of family labels.

In particular a family with maximum degree $D\le236$ has at most $\lceil D/0.48\rceil-1$ members. Otherwise, if needed, delete minimal members until 492 remain and use the first interval or the earlier small-family theorem. The same reasoning gives $\lceil D/0.4777\rceil-1$ for $D\le477$ using both intervals. These conclusions alone do not exclude a first failure at an odd size from 183 to 199.
