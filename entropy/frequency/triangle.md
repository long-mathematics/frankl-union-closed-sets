# A weighted triangle bound for the second moment of a union

Let $X,Y$ be independent copies under the tilted input law. Let $w$ be a probability vector on the active columns. Every active bit has mean $p$ under the input law. Assume $0<p\le 1/2$, write $S(X)=\sum_iw_i X_i$, and put
```math
m=p(1-p),\qquad V=\mathop{\mathrm{Var}}\nolimits S(X),\qquad
a=\mathbb E (S(X)-p)_+.
```
Here $`m`$ denotes a Bernoulli variance. For any lower bound $`r\ge 0`$ on all active pair probabilities $`q_{ij}=\Pr(X_i=X_j=1)`$, put $d=p-r$. Repeated indices are allowed. If $1/3\le d\le p$, define
```math
\beta=\frac{(3d-1)(2m-d)}d,\qquad
g=\max(3d-1,d/5),\qquad
C=\min\left(d,\frac{2d(m+a)+2ga}{2(m+a)+\beta}\right).
```
For $d<1/3$ use $C=d$. Then
```math
\mathbb E\big(S(X\cup Y)-p\big)^2
\le C(m-V)+2(1-p)V. \tag{1}
```
Any upper bound on $a$ can be substituted because the fraction defining $C$ is increasing in $a$. For an upper bound on $V$ use $2(1-p)\ge C$.

## Proof

Draw active indices $i,j,k$ independently from $w$. Set
```math
x=p-q_{ij},\qquad y=p-q_{ik},\qquad z=p-q_{jk}.
```
These are half the corresponding probabilities of disagreement. They lie in $[0,d]$, satisfy the triangle inequalities and have $x+y+z\le1$, because each binary triple has either zero or two disagreeing pairs. In particular
```math
\mathbb E x=m-V,\qquad
\mathbb E(x\mid i)=m-\mathbb E[X_i(S(X)-p)]\in[m-a,m+a].
```
Indeed the positive and negative parts of $S(X)-p$ both have expectation $a$.

Let $K=\sum_i w_i X_iY_i$. Then $\mathbb E K^2=\mathbb E_{i,j}q_{ij}^2$ and $\mathbb E[K\mid X]=pS(X)$. Expanding the square of $S(X)+S(Y)-K-p$ gives the identity
```math
\mathbb E\big(S(X\cup Y)-p\big)^2=\mathbb E x^2+2(1-p)V.
```
The trivial bound $`\mathbb E x^2\le d\,\mathbb E x`$ proves the $d<1/3$ case and the first term of the minimum.

For $d\ge1/3$, let $D(t)=t(d-t)$ and $T=y+z$. We show that for each fixed $x$ there is an affine lower bound $L_x(T)$ on $D(y)+D(z)$ with
```math
L_x(2m)\ge \beta x,\qquad |L_x'|\le g. \tag{2}
```
For fixed $x$ the polygon of possible $(y,z)$ is cut out by $0\le y,z\le d$, $|y-z|\le x$ and $x\le y+z\le1-x$. Up to interchange of $y,z$, its vertices are
```math
(x,0),\quad(d,d-x),\quad(d,\min(d,1-x-d)).
```
The corresponding values of $T$ are $x,2d-x,\min(2d,1-x)$. At each of the first two vertices $D(y)+D(z)=A=x(d-x)$. At the third it is $0$ if $x\le1-2d$ and otherwise $B=(1-x-d)(2d+x-1)$. By concavity it suffices to check any affine lower bound at these vertices. In the case $d=1/2$ we may simply use $L_x=0$ since $p=1/2$ implies $2m=d$.

**First range.** For $0\le x\le 1-2d$ take
```math
L_x(T)=A\frac{2d-T}{2d-x}.
```
This decreases from $A$ to zero at the extreme vertices. Its absolute slope is bounded by $d/5$ since $5x(d-x)\le d(2d-x)$. The ratio $(d-x)/(2d-x)$ decreases with $x$, giving
```math
L_x(2m)\ge x(3d-1)\frac{2(d-m)}{4d-1}\ge \beta x.
```
For the last inequality, $2d(d-m)-(4d-1)(2m-d)$ decreases with $m$ and equals $(3d-1)(4d-1)/2$ at $m=1/4$.

**Middle range.** For $1-2d\le x\le(1-d)/2$, use the line joining $(x,A)$ to $(1-x,B)$. Since $B-A=(1-2d)(d+2x-1)\le0$, it also lies below $A$ at $2d-x$. The absolute slope is at most $(1-2d)(3d-1)/(4d-1)\le3d-1$, by monotonicity of $(1-d-2x)/(1-2x)$. As $m$ increases the line at $2m$ decreases and $\beta x$ increases. At $m=1/4$ their difference is
```math
\frac{(d-x)(-2d^2+2dx+3d-1)}{2d}\ge0,
```
where the parenthesis is at least $(1-2d)(3d-1)$ by $x\ge1-2d$.

**Last range.** For $(1-d)/2\le x\le d$ take
```math
L_x(T)=A+(2x+d-1)(T-2d+x).
```
This line joins the last two vertices in the $(T,D(y)+D(z))$ plane and has slope between $0$ and $3d-1$. At the first vertex it is at most $A$. Factoring gives
```math
L_x(2m)-\beta x=(x-d)\left(x-\frac{2(1-d)(d-m)}d\right)\ge0,
```
since $2(1-d)(d-m)-d^2\ge (3d-1)(1-2d)/2$ by $m\le1/4$. This proves (2).

Condition on the first two indices. As $|\mathbb E(T\mid i,j)-2m|\le2a$, (2) gives
```math
\mathbb E[D(y)+D(z)\mid i,j]\ge\beta x-2ga.
```
Multiply by $x$ and average. Conditional on $i$, $x$ and $y$ are independent, so $\mathbb E[x D(y)]\le(m+a)\mathbb E D(y)$, and similarly for $z$ by conditioning on $j$. Therefore
```math
2(m+a)\big(d\,\mathbb E x-\mathbb E x^2\big)
\ge\beta\mathbb E x^2-2ga\,\mathbb E x.
```
Solving for $\mathbb E x^2$ proves (1).

## Pair entropy in the same argument

If $r$ is the minimum joint probability, expose an attaining pair first. Write $h_4(s,t)$ for the entropy of $(t,s-t,s-t,1-2s+t)$ with $0\log0=0$, and put $\lambda=\tfrac{1+\sqrt5}{2}(1-p)$. Independent copies yield the exact extra term
```math
H(X\cup Y)\ge\lambda H(X)+
 h_4((1-p)^2,(1-2p+r)^2)-\lambda h_4(p,r).
```
Indeed both output absence probabilities are $(1-p)^2$ and their joint probability is $(1-2p+r)^2$. Use the usual independent entropy bound on the remaining coordinates with both input histories exposed, retaining their unconditional marginal bounds. A repeated column simply contributes the entropy of a single bit. For an arbitrary lower bound on $r$, one must minimize the displayed gain over possible attaining values or omit the gain.
