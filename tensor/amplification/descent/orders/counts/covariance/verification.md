# Scalar inequality and verification of the coefficient

[Covariance argument](README.md) · [Rational checker](check.py) · [Output](checked.txt)

## 1. A linear comparison at fixed mean

Let $Z_1,\ldots,Z_s$ be independent copies of a $[0,1]$-valued $Z$ with mean $q\in(0,1)$, for integer $s\ge2$. Use $A(r)=-\ln(1-r)$ and
$$
 b=\max\left\{\frac{s A(q^s)}{A(q)},\frac{h(q^s)}{h(q)}\right\}.
$$
Then
$$
 \mathbb E h(Z_1\cdots Z_s)\ge h(q^s)-b(h(q)-\mathbb E h(Z)).       \tag{1}
$$
This is the **smallest** possible slope $b$ at the constant law. It keeps the entropy saving in the additive comparison when $b<1$.

Use the [fixed entropy inequality](../../../../../../research/weighted-projections-20261213/audit.txt) to reduce to a variable taking just $0,r$ with probability $q/r$ at $r$, where $q\le r\le1$ and $\mathbb E h(Z)=q h(r)/r$. For completeness, tilt the law by $Z/q$, let $T=-\ln Z$ under this tilt and $g(t)=e^t h(e^{-t})$. The two entropy expectations, divided by $q$ and $q^s$ respectively, are the tilted expectations of $g(T)$ and $g(T_1+\cdots+T_s)$. Since
$g'(t)=\sum_{n\ge0}e^{-nt}/(n+1)$
is log-convex, $g'(t+a)/g'(t)$ is nondecreasing for each $a\ge0$. Thus $g(g^{-1}(y)+a)$ is convex, including the endpoint by continuity. Jensen in the separate variables $g(T_i)$ replaces each $T_i$ by the constant $-\ln r$. The choice of $r$ exists by entropy concavity and monotonicity of $g$.

It remains to show the minimum on $[q,1]$ of
$$
 f(r)=(q/r)^s h(r^s)-b(q/r)h(r)
$$
is at $q$. Since $f(1)=0\ge f(q)$ it suffices that the derivative has no change from negative to positive in the interior of this interval. Its sign on $(0,1)$ is that of
$$
 G(r)=b r^{s-1} A(r)-s q^{s-1} A(r^s).
$$
We have $G(0)=0$ and $G(q)\ge0$. Multiplication of $G'(r)$ by $(1-r^s)/r^{s-1}$ gives
$$
 b\left[\sum_{j=0}^{s-1} r^j+(s-1)\frac{(1-r^s)A(r)}r\right]
                         -s^2 q^{s-1}.
$$
The bracket increases and then decreases. Its power series coefficients are positive through degree $s-1$ and strictly negative thereafter, since the coefficient from the second term at $j\ge s$ is $(s-1)(1/(j+1)-1/(j+1-s))$. Divide the derivative of the bracket by $r^{s-2}$ to obtain a strictly decreasing function. Thus the positive set of $G'$ is an interval. Starting from zero, $G$ can first decrease, then increase, then decrease, allowing empty pieces. Consequently the nonnegative set of $G$ inside $(0,1)$ is an interval containing $q$. This proves the claim about $f$. Necessity of the two slope bounds follows from $f'(q)\ge0$ and $f(q)\le f(1)$, by taking the same two-point laws.

## 2. The interval test

Use the notation of the [main argument](README.md). To protect the limit $c\uparrow1/2$, put
$$
 F=\frac{cq\ln(q/c)}x,\qquad D=D_2(z_2\Vert c)=xF+h(c)-h(z_2).
$$
The continuous extension has value $1/2$ at $c=1/2$. For the pair compute the difference $e=A_2-xF\le0$ by adding $2(1-b_2)u$ to the divergence bound minus $D$, then taking the minimum with zero. In particular use the exact tangent $t=\ln((2-c)/q)$, where $a=D$, in (7). Its contribution $B_2(t,u)-D$ is
$$
 -\tfrac12\left(\sqrt{(R-D)^2+t^2u^2}-(R-D)\right).
$$
This is exactly zero at $u=0$ since $D<R$ here. For all other tilts we may use an upper bound on $D$ when subtracting it.

The checker covers $0.4\le c\le0.5$ by intervals $[a,b]$ of width $10^{-4}$ and $0\le u\le1/4$ by 160 equal intervals. For $s=2$ it adds tilts $0.35,0.42,\ldots,1.05$. For $3\le s\le6$ use $0.4,0.5,\ldots,1.6$, and for $7\le s\le21$ use $0.5,0.8$. For each fixed tilt and each of the two bounds in (7), the resulting function including the entropy term is concave in $u$, since the square root is a Euclidean norm. Use the smaller endpoint lower bound **before** maximizing over choices. The resulting bound holds throughout the bin even when the maximizing tilt changes between bins.

Here are details of the rational enclosures.

* With $l=1-b$, $h_0=1-a$, $x_-=1-2b$ and $x_+=1-2a$, use $F\ge a h_0(2+2x_-^2/3+2x_-^4/5)$ and $D\le h(b)-h(l^2)+b l\ln(h_0/a)$. Both follow from the formulas above. The pair tangent has slope at most $\ln((2-a)/l)$.
* Upper-bound $b_s$ by using $q^s\le h_0^s<1/2$ in both numerators and the lower endpoints of the denominators, taking positive logarithms of reciprocals. Upper-bound $T_s$ termwise using $q\le h_0$ and $cq\le b l$. In (7) the first bound increases with the affine mean and decreases with variance. The second uses $\min(sb,1)$ and $z_s\ge1-h_0^s$.
* Test $v=cF+ce/x-R\lambda\ge1/25$ and, for each $3\le s\le21$,
$$
 (c(s-2)-x)F+(c(s-2)/x-1)e+A_s-(s-2)R\lambda>0.
$$
The coefficient of $F$ is positive, so the same lower bound for $F$ is used in both terms after expansion. The lower bound for $e$ is always nonpositive. Use $b/x_-$ for the multiplier $c/x$ if the error bound is negative. The final interval touching one half must certify $e=0$ throughout.
* At scale $N=6\cdot10^{10}$ round lower bounds down and upper bounds up. For $1\le y\le2$ put $z=(y-1)/(y+1)$ and sum $2z^j/j$ over odd $j\le31$. At scale $N^2$ the power recurrence loses less than two units per power since $z^2\le1/9$. The total rounding loss is below $100/N^2$. Adding the tail $2/(33\cdot3^{33}(1-1/9))$ gives less than $1/N$. Reduce larger arguments by powers of two. The positive exponential series through degree 20 uses the first omitted term times $1/(1-t/21)$ for its tail. Square roots use integer square root rounded outwards.

Run from this directory with Python 3.10 or later.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The checker covers the numerical step and the tail comparison. The probabilistic inequalities and limiting argument are mathematical proofs for review.

The separate [finite diagnostics](examples.py) directly compute mean sampled entropy for every nonempty binary support on three points under uniform counting, three sampling laws and lengths through 40. They also check (1) on a grid of two-point laws. These [floating-point comparisons](examples.txt) use tolerance $10^{-12}$ and are independent of the rational certificate.
