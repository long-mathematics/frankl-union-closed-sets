# The two entropy estimates for mixtures

[Universal order law](README.md) · [Trace consequences](traces.md) · [Rational checker](check.py) · [Output](checked.txt)

Write $h$ for binary entropy in nats, $D_2$ for binary relative entropy, $g(t)=e^t h(e^{-t})$ and $b_s=2(1-2^{1-s})$. Let $\beta$ be any probability on integers $s\ge2$ with mean at most $5/2$. Fix a frequency $f$, put $q=1-f$, $z_s=1-q^s$ and take $0\le t\le-\ln q$.

* If $0\le f\le1/3$, then
  $$
       \sum_s\beta_s q^s g(st)\ge1.001\,qg(t).                       \tag{1}
  $$
* For $1/3<f\le0.382$, take $r$ from the table below, using either value at shared endpoints. For any $u_s\in[0,1]$,
  $$
      \sum_s\beta_s\left[D_2(z_s\Vert u_s)+b_s r(u_s-1/2)
                     +q^s g(st)-qg(t)\right]\ge r/200.              \tag{2}
  $$

| Lower endpoint | Upper endpoint | $r$ |
|---:|---:|---:|
| $1/3$ | 0.34 | 0.30 |
| 0.34 | 0.35 | 0.35 |
| 0.35 | 0.36 | 0.40 |
| 0.36 | 0.37 | 0.50 |
| 0.37 | 0.375 | 0.55 |
| 0.375 | 0.38 | 0.60 |
| 0.38 | 0.382 | 0.60 |

## Reduction to finitely many comparisons

Every admissible law is a convex combination of the pure pair and the laws
$$
        (1-\eta)\delta_2+\eta\delta_s,\qquad
        \eta=\frac{1}{2(s-2)},\quad s\ge3 .
$$
Use weight $2(s-2)\beta_s$ on the displayed law for each $s$. The weights sum to at most one. For the pure pair set $s=2,\eta=0$.

Consider an interval $[l,h_0]$ from the table or $[0,1/3]$. Put $q_0=1-h_0$. In the table case, Pinsker's inequality and minimization of a quadratic give
$$
   D_2(z_j\Vert u_j)+b_j r(u_j-1/2)
       \ge r b_j(1/2-(1-l)^j)-(r b_j)^2/8=:P_j .
$$
Set $C=(1-\eta)P_2+\eta P_s$. We verify $C>r/200$ and take $T=1-(C-r/200)/0.694$. In the low case take $T=1.001$. It suffices to verify
$$
          (1-\eta) q_0g(2t)+\eta q_0^{s-1}g(st)\ge T g(t)           \tag{3}
$$
for $0\le x=1-e^{-t}\le h_0$. Indeed $q\ge q_0$, and in the table case $qg(t)\le h(f)\le\ln2<0.694$.

For $s\ge16$ drop the second positive term in (3). In the table case use the linear term in $P_{16}$ and replace $b_{16}$ in its quadratic term by 2. This is a common lower bound for $P_s$ in the tail since $1/2-(1-l)^{16}>0$. Checking this relaxed comparison at $\eta=1/28$ and the pure pair at $\eta=0$ suffices by linearity in $\eta$.

## Rational verification of (3)

For $0<x\le x_0=1/4096$, write $g(jt)=M((1-x)^{-j}-1)$ where $M(y)=(1+y)\ln(1+y)-y\ln y$ is increasing. Then $g(jt)\ge M(jx)\ge jx(1-\ln(jx))$ and $g(t)\le x(1-\ln x)/(1-x)$. Thus for $2\le j\le16$ we may use
$$
               g(jt)/g(t)\ge j(1-x_0)
                 \left(1-\frac{\ln j}{1+12\ln2}\right).
$$
At $x=0$ equation (3) holds by continuity.

Starting at $x_0$ the checker increases the endpoint by 3 percent, rounding down to a multiple of $10^{-7}$ and stopping at $h_0$. On a resulting interval $[x,y]$ the length in the variable $t$ is at most $(y-x)/(1-y)$. Since $g'(t)=-e^t\ln(1-e^{-t})$ is decreasing and positive, $0\le-g''(t)=1/(1-e^{-t})-g'(t)\le1/x$ there. The two positive terms of (3) are above their chords in $t$. It suffices that the gap at both endpoints exceed the maximum chord error for the right side,
$$
                       \frac{T(y-x)^2}{8x(1-y)^2}.
$$

All logarithm arguments are at least one. Remove powers of two to reduce to $[1,2]$, round down to a multiple of $2^{-72}$ and charge the rounding distance as a log error. At the rounded value $v$ sum $2\sum_{j=1,3,\ldots,33}z^j/j$ with $z=(v-1)/(v+1)$, bounding the remainder by $2z^{35}/(35(1-z^2))$. The further dyadic roundings in the checker are outward. Run `python3 -IB check.py` in this directory to reproduce [the interval counts](checked.txt). The code uses only the standard library.
