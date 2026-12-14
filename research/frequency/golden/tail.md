# More information at predictable coordinates

[Golden-ratio information bound](README.md) · [Rational checker](tail.py) · [Output](tail.txt) · [Research log](../../ongoing.md)

**Research draft for independent review, 13 December 2026.** Let $A,B$ be independent random sets, $G=A\cup B$. Encode omission by one, so $G_i=A_iB_i$. Use natural logarithms. In a fixed order let $x,y$ be the two probabilities of omitting point $i$ given the respective earlier bits. Set $q_A=\mathbb E x$, $e_A=\mathbb E h(x)$, and define $q_B,e_B$ likewise. Here $h$ denotes binary entropy.

The information contribution at this step satisfies
$$
\begin{aligned}
 I_i&=H(G_i\mid G_{<i})
     -\tfrac12\big(H(G_i\mid A,G_{<i})+H(G_i\mid B,G_{<i})\big),\\
 I_i&\ge \boxed{\displaystyle 0.846\,\frac{q_Ae_B+q_Be_A}{2}-15 e_Ae_B}.
\end{aligned} \tag{1}
$$
In the iid case, use this together with the [golden-ratio bound](README.md#2-a-conditional-comparison) to get
$$
 I(A;G)\ \ge\ \sum_i e_i\max\{(\sqrt5-1)q_i/2,\ 0.846 q_i-15e_i\}.
$$
For example at $q_i=0.598$ the second estimate is better for $0<e_i\le0.009$ nats. For uniform counting on a family of $m$ sets, the last coordinate has $e_i=2j(\ln 2)/m$ if exactly $j$ pairs of rows differ only there. This follows by conditioning on the other coordinates. At $m=401$, $q_i\ge201/401$ and $j=1$ or $2$, (1) strictly improves the golden-ratio estimate for that coordinate. In fact the following refinement improves that estimate for all $1\le j\le54$ at these same parameters.

**A smaller loss.** Put $k=0.846$, $C=15$ and
$$
 \psi(x)=
 \begin{cases}
 kx & 0\le x<0.99,\\
 C h(x) & 0.99\le x\le 0.9998,\\
 0 & 0.9998<x\le1 .
 \end{cases}
$$
Then $\psi(x)\le C h(x)$ throughout, and
$$
 I_i\ge\tfrac12\big[(kq_A-\mathbb E\psi(x))e_B+
                          (kq_B-\mathbb E\psi(y))e_A\big].           \tag{1a}
$$
For the last bit under uniform counting each forecast is $0,1/2$ or $1$. The fair value occurs with probability $2j/m$, giving $I_i\ge k(q_i-j/m)e_i$ in the iid case. The claimed range follows from $0.846(201-54)>0.6181(201)$ and $(\sqrt5-1)/2<0.6181$. These are bounds for information. They do not by themselves establish a new universal frequency.

## 1. A pointwise bound

Condition on the union past and write $w=\mathbb E[xy\mid G_{<i}]$ and $s=-\ln(1-w)$. The cases $w=0,1$ give zero on both sides of the conditional version with expectations of $x h(y),y h(x),h(x)h(y)$. For $0<w<1$, [formula (6)](README.md#2-a-conditional-comparison) bounds twice the conditional information contribution from below by the conditional expectation of
$$
 J=\big(2(1-xy)-x(1-y)\lambda(x)-y(1-x)\lambda(y)\big)s+
 xy\big(l_{\lambda(x)}(s)+l_{\lambda(y)}(s)\big),\qquad
 l_b(s)=\ln\frac{1-e^{-bs}}{1-e^{-s}} .
$$
The predictor may depend on $s$. We prove
$$
             J\ge k\big(xh(y)+yh(x)\big)-\psi(x)h(y)-\psi(y)h(x).                  \tag{2}
$$
Average over the union past, then use independence of $x,y$ to obtain (1a) and hence (1). In a reading order chosen from the union past, (2) still gives a bound using the joint expectation of the right side, since the conditional argument is unchanged.

Call $x$ high if $x\ge0.99$. Take $\lambda(0)=1$. For $x>0$ take $\lambda(x)=1/x+\delta(x)$ with $\delta(x)=1$ on low forecasts and $\delta(x)=d$ on high ones, where

| Range of $s$ | $d$ |
| --- | ---: |
| $[0,0.215]$ | $0.44$ |
| $[0.215,0.36]$ | $0.33$ |
| $[0.36,0.65]$ | $0.21$ |
| $[0.65,2.5]$ | $0.18$ |
| $[2.5,\infty)$ | $(\ln2)/s$ |

Either rule works at a shared endpoint. If either forecast is zero then (2) follows from $x\lambda(x)\le2$ and its counterpart. Otherwise put
$$
 r=(1-x)/x,\quad t=(1-y)/y,\quad M(r)=(1+r)\ln(1+r)-r\ln r=h(x)/x
$$
with $M(0)=0$. High forecasts have $r\le R=1/99$. Dividing (2) by $xy$ gives the goal
$$
 \begin{aligned}
 &s\big((1-\delta(y))r+(1-\delta(x))t\big)
        +l_{1+r+\delta(x)}(s)+l_{1+t+\delta(y)}(s)\\
 &\hspace{30mm}\ge k(M(r)+M(t))-\frac{\psi(x)}x M(t)-\frac{\psi(y)}y M(r).
 \end{aligned} \tag{3}
$$
Since $M$ is increasing and $C M(R)>k$, $\psi(x)\le C h(x)$ as claimed. If both forecasts are low the right side is zero. If $x$ is low and $y$ high, the $M(t)$ terms cancel. Keeping **both** logarithms, it suffices to prove
$$
             (1-d)rs+l_{2+r}(s)+l_{1+d}(s)\ge k M(r),\quad r\ge R.   \tag{4}
$$
With two high forecasts we can use the quadratic correction when their entropies are comparable.

## 2. The four bounded intervals

Let $[a,b]$ be one of the first four intervals. For two high forecasts, it suffices separately for $0\le r\le R$ to show
$$
                   (1-d)rs+l_{1+d}(s)\ge kM(r).
$$
The difference is smallest at $R$, since $k M'(R)=k\ln100>2.5$. There it is convex in $s$, with negative derivative and positive value at $b$. See the [derivative formulas](scalar.md#1-derivatives-and-tails) and the [rational checks](tail.py).

For (4), subtract the right side and write the result as $F(r,s)$. It is convex in $s$ with derivative at zero $(1-d)r-(1+r+d)/2$. For $r\ge16$ and any fixed $s\ge0$ it increases with $r$. Indeed
$$
 F_r=(1-d)s+\frac{s}{e^{(2+r)s}-1}-k\ln(1+1/r)
       \ge (1/2-d)s+\frac1{2+r}-\frac{k}{r}>0,
$$
using $\coth u\ge1/u$ for $u>0$ and continuity at zero.

On $[R,16]$ the function $F+kM$ is concave in $r$. For each interval $[u,v]$ take the smaller lower bound at its two endpoints, then subtract $k(v-u)^2/(8u(1+u))$ for the interpolation error in $kM$. Each endpoint lower bound uses the minimum over $[a,b]$ of a supporting line in $s$. The [replay](tail.txt) covers the range with 57 intervals across the four rules.

## 3. Large $s$

Write $L=\ln2$. For $b\ge1$ we have
$$
                        l_b(s)\ge(1-e^{-(b-1)s})e^{-s}
$$
by $\ln(1+v)\ge v/(1+v)$. For $s\ge2.5$ the two logarithms in (4) therefore total at least $(1.5-e^{-s})e^{-s}\ge1.4e^{-s}$. For any $r\ge0$,
$$
            k M(r)-(s-L)r\le -k\ln(1-e^{-(s-L)/k})\le1.4e^{-s}.
$$
The first inequality maximizes the left side in $r$. For the second, use $-\ln(1-u)\le u/(1-u)$ and check
$$
       k\exp((L-(1-k)s)/k)\le1.4\big(1-\exp(-(s-L)/k)\big)
$$
at $2.5$, since the left side decreases and the right side increases. This proves (4).

For two high forecasts put $z=r+t\le 2R$. The case $z=0$ is immediate. Otherwise the left side of (3) is at least
$$
            (s-L)z+e^{-s}\ge z(1-\ln z-L).
$$
Put $p=r/z$ and $D=1-\ln z$. Since $r(1-\ln r)\le M(r)\le r(1-\ln r)+r^2/2$, we have
$$
 M(r)+M(t)\le z(D+h(p)+z/2),\qquad M(r)M(t)\ge z^2p(1-p)D^2.
$$
For $z\ge1/2000$, at least one forecast is at most $0.9998$. Otherwise $z<2/4999<1/2000$. Thus the terms subtracted on the right of (3) total at least $C M(r)M(t)$ in this range. It suffices to check
$$
         (1-k)D-L-kz/2\ge k h(p)-CzD^2p(1-p).
$$
For $z\le1/2000$ we directly bound the right side by $kL$, omitting the quadratic term altogether. This passes at $1/2000$ and improves as $z$ decreases. Otherwise use $h(p)\le 2L\sqrt{p(1-p)}$ as in the [mark calculation](../resampling/marks/#2-revealing-all-the-marks), and complete the square to bound the right side by $k^2 L^2/(CzD^2)$. On 372 successive intervals $[u,v]$, beginning at $1/2000$ with $v=\min(1.01u,2/99)$, use $z=u$ in the denominator, $z=v$ on the left and $D=1-\ln v$ throughout. All comparisons pass. This completes (3).

## 4. Replay

Run with Python 3.10 or later from this directory

~~~sh
python3 -IB tail.py | diff -u tail.txt -
~~~

The checker uses the [rational log and exponential bounds](scalar.md#4-reproduction) from the earlier proof. Floating point proposes the locations of tangents. All checks, including signs of slopes and the bounds throughout the intervals, use rational arithmetic.
