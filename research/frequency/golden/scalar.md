# The scalar inequality for the information bound

[Theorem](README.md) · [Rational checks](check.py) · [Checked values](checked.txt)

Let $c=(\sqrt5-1)/2$, $b=2-c$ and $M(r)=(1+r)\ln(1+r)-r\ln r$, with $M(0)=0$. Put $r=(1-x)/x$ for $0<x\le1$. Dividing [inequality (7)](README.md#2-a-conditional-comparison) by $x$ reduces it to
$$
 F(r,s)=\ln\frac{1-e^{-(r+b)s}}{1-e^{-s}}+c r s-c M(r)
                        \ \ge\ 0,\qquad r,s\ge0 .                     \tag{1}
$$
The omitted case $x=0$ in (7) is immediate. Use the continuous extension $\ln(r+b)$ for the log quotient at $s=0$. This note proves (1) with 44 rational intervals and an additional rectangle around the equality point.

## 1. Derivatives and tails

Write $\lambda=r+b$, $B(t)=1/(e^t-1)$ and $D(t)=B(t)(1+B(t))$. Then
$$
 \begin{aligned}
 F_s&=\lambda B(\lambda s)-B(s)+cr,\\
 F_{ss}&=D(s)-\lambda^2D(\lambda s)>0,\\
 F_{rs}&=c+B(\lambda s)-\lambda sD(\lambda s)>0,\\
 F_{rr}&=c/(r(1+r))-s^2D(\lambda s).
 \end{aligned}
$$
Indeed $D(t)=1/(4\sinh^2(t/2))$, so $t^2D(t)$ decreases from one. Also $B(t)-tD(t)$ increases from $-1/2$, with derivative $D(t)(t\coth(t/2)-2)>0$. These formulas give strict convexity in $s$ for every $\lambda>1$, including the convexity of the function $l_\lambda$ used in the theorem. Write $m(r)=\inf_{s\ge0}F(r,s)$.

* If $0\le r\le1/100$, put $t=e^{-s}$. For $0<t\le1/16$ we have $t^{b-1}\le(1/16)^{3/8}<1-c$ and
$$
            1-t^{r+b}\ge1-(1-c)t\ge(1-t)^{1-c}.
$$
  Thus $F(r,s)\ge c(-\ln(1-t)-r\ln t-M(r))\ge0$ by binary cross entropy. For $t\ge1/16$ the log quotient increases with $t$, since $(1-t^\lambda)/(1-t)$ is a secant slope of a convex function. It is at least $-c\ln(15/16)$, larger than $c M(1/100)$.
* If $r\ge13/8$, the derivative $F_s(r,0)=cr-(\lambda-1)/2$ is positive, so $m(r)=\ln(r+b)-c M(r)$. This is increasing there. Indeed $c(r+b)\ln(1+1/r)<1$ at $13/8$, and the left side decreases because $\ln(1+1/r)<1/r$ and $b>1$. The value at $13/8$ is checked below.
* Throughout the remaining range $1/100\le r\le13/8$, the derivative at $s=6$ is positive since $B(6)<c/100$. It suffices to minimize on $[0,6]$.

## 2. The intervals outside the equality box

For any fixed $s$, $F(r,s)+cM(r)$ is concave in $r$. On $[u,v]$ with $u>0$, the difference of $cM$ from its linear interpolant is at most $c(v-u)^2/(8u(1+u))$ by the second derivative. Therefore at every point of the interval
$$
          m(r)\ge\min(m(u),m(v))-\frac{c(v-u)^2}{8u(1+u)} .           \tag{2}
$$
At each rational endpoint $r$ the [checker](check.py) bounds $m(r)$ from below by $F(r,t)-6|F_s(r,t)|$ for one proposed $0<t<6$. This is the tangent inequality in $s$. If the initial derivative is certified nonnegative, use $F(r,0)$ directly. No accuracy assertion about the proposed minimizer is needed.

Starting with $[1/100,617/1000]$ and $[619/1000,13/8]$, bisect whenever (2) does not give a strict positive bound. The [output](checked.txt) records 24 and 20 terminal intervals respectively. All lower bounds are positive.

## 3. The equality point

Consider
$$
        0.617\le r\le0.619,\qquad0.479\le s\le0.483.
$$
At the bottom right $F_s<0$, and at the top left $F_s>0$. Since $F_{rs}>0$ the minimum at each such $r$ occurs inside this rectangle. The Hessian is positive definite there by
$$
             F_{rr}>0.36,\qquad F_{ss}>0.22,\qquad 0<F_{rs}<0.28 .
$$
To check the bounds, use $s^2D(\lambda s)\le1/\lambda^2$ and the increase of $B(t)-tD(t)$. For $F_{ss}$ use the smallest $\lambda$ in the negative term since $t^2D(t)$ decreases. Divide the $s$ range into 32 equal intervals and use the upper $s$ endpoint for the positive term and the lower one for the negative term since $D$ decreases.

At $r=c,\ s=-\ln c$, inside the rectangle, $\lambda=2$, $B(s)=1/c$, $B(2s)=c$ and $M(c)=(1+2c)s$. Substitution gives $F=F_s=F_r=0$, using $F_r=s(B(\lambda s)+c)-c\ln(1+1/r)$. This is the minimum. This establishes (1) also at equality.

## 4. Reproduction

From this directory run with Python 3.10 or later

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The checker bounds $c$ by integer square root. For $\exp(t)$ with $0\le t\le32$, divide by 32, sum the Taylor series through degree 26 and allow $2/27!$ for the tail. Square five times rounding outwards in multiples of $10^{-22}$. For a log, remove powers of two and use the first 28 terms of the series for $2\operatorname{atanh}((v-1)/(v+1))$ on $1\le v\le2$. Rounding down costs at most 28 such units, and the geometric tail costs less than one. The only floating point evaluation proposes the location of a tangent. All acceptance tests are rational.
