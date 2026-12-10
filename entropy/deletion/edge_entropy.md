# Linear bounds from directional edges and conditional entropy

Let $\mathcal F$ be a union-closed family of $m$ sets with ground set $U=[n]$. Assume its incidence columns are distinct and nonzero and every point occurs in fewer than $m/2$ members. Let
```math
M_i=\bigcup\{A\in\mathcal F:i\notin A\},\qquad
 E=\mathcal F\setminus\bigl(\{U\}\cup\{M_i:i\in U\}\bigr).
```
An $i$-edge consists of two members differing just at $i$. Write $r_i$ for the number of such edges and $s_i$ for the number with both endpoints in $E$.

**Theorem.** For every sequence of these families with $n\to\infty$ satisfying the indicated lower bounds in every direction, the following strict inequalities hold.

| $r_i$ at least | $s_i$ at least | $\liminf m/n$ exceeds |
|---:|---:|---:|
| 5 | 2 | 12.295 |
| 5 | 0 | 11.850 |
| 4 | 0 | 10.283 |
| 3 | 0 | 8.377 |
| 2 | 0 | 6.981 |

The zeroes in the second column mean that no residual-edge hypothesis is required. All statements are asymptotic. The first line uses the two conditions proved separately under simultaneous size and ground-set minimality.

We use base-two logarithms and binary entropy $h_2$. For any random row $W$ and fixed coordinate order, write $q_W(i)=\Pr(i\notin W)$ and $e_W(i)$ for the conditional entropy of the bit at $i$ given the preceding bits. For independent copies $W,W'$,
```math
\log m\ge H(W\cup W')\ge\Phi\sum_i q_W(i)e_W(i),
 \qquad \Phi=(1+\sqrt5)/2. \tag{1}
```
This follows by conditioning on both input histories at each coordinate and applying [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689). The inputs can be supported on arbitrary subfamilies of $\mathcal F$.

## Choosing and removing rows

Pass to a subsequence along which $m/n$ tends to a finite lower limit $c$. The case of infinite lower limit is immediate. Order points by inclusion of incidence columns, and let $D_i$ be the principal down-set of $i$. We have $M_i=U\setminus D_i$. These $n$ members are distinct, and a maximal point is present in all but one of the $n+1$ removed rows. Thus $m>2n$, and by domination every point occurs in at most $m/2-n$ members of $E$. Applying (1) to the uniform law on $E$ and using $H(W)=\log n+O(1)$ gives
```math
c\ge 3+\sqrt5.
```

Fix a line of the theorem with hypotheses $r_i\ge r$, $s_i\ge s$ and set $k=r-1$. In each direction there is a distinguished edge starting at $M_i$, obtained by taking unions with any $i$-edge. Every other $i$-edge has lower endpoint in $E$, and an upper endpoint outside $E$ must equal some $M_z$ with $z\ne i$. Indeed a lower endpoint $M_z$ for $z\ne i$ would have a strict extension still missing $z$, and an edge ending at $U$ starts at $M_i$.

Choose $k$ nondistinguished edges in each direction, including at least $s$ internal to $E$. Temporarily discard each chosen edge ending at an $M_z$ incident to at most $\sqrt n$ chosen edges of this kind. The retained edges have only $O(\sqrt n)$ endpoints outside $E$. Write $h_i$ for the number discarded in direction $i$. Pass to a further subsequence with $n^{-1}\sum_i h_i\to h\in[0,k-s]$.

The discarded lower endpoints $`B_{i,z}=M_z\setminus\{i\}`$ have multiplicity at most two. In a collision
```math
D_z\cup\{i\}=D_w\cup\{j\},\qquad i\notin D_z,\quad j\notin D_w,
```
distinct edges require $i\ne j$ and $z\ne w$. We have $j\in D_z$. If $z\ne j$, then $z\in D_w$, giving $D_z\subseteq D_w$ and contradicting $j\notin D_w$. Hence $z=j$ and likewise $w=i$. Select $\lfloor\sum_i h_i/2\rfloor$ distinct such rows and call the resulting set $P$. A maximal point $a$ can be absent from $B_{i,z}$ only if $a=i$ or $a=z$, hence from at most $k+\sqrt n$ of these rows. By domination, every point occurs in at most
```math
m/2-yn+o(n)\quad\text{members of }E\setminus P,\qquad y=1+h/2. \tag{2}
```
In particular (1) on $E\setminus P$ gives $c\ge(3+\sqrt5)y$, since $y\le 3<c$.

Write $V$ for all endpoints of all chosen edges, before discarding. Put
```math
f(0)=0,\quad f(1)=1,\quad f(2)=3/2,\quad f(3)=2,\quad f(4)=7/3,
 \qquad \rho=\max_{1\le j\le k-s}\frac{f(k)-f(k-j)}j.
```
For any set of cube vertices containing at least $a_i\le4$ edges in each direction $i$, its size is at least $\sum_i f(a_i)$. Compress it downwards one coordinate at a time until stable. Such a compression preserves size and the number of edges parallel to its direction. It cannot reduce other edge counts, since two adjacent fibres are replaced by initial segments of their respective sizes, maximizing their intersection. The process terminates by decreasing total set size. In the resulting down-set the number of $i$-edges equals the number of sets containing $i$. Each such set $S$ contributes $1/|S|$ to $i$. With one, two or three such sets the total contribution is at least $1,3/2,2$ respectively. With four, there are either three pairs through $i$ or a triple with its two pairs through $i$, in addition to the singleton. This gives at least $7/3$.

Apply this count to all chosen edges and then just the retained ones. The former have at most $n$ endpoints outside $E$, the latter only $o(n)$. Consequently
```math
\frac{|V\cap E|}{n}\ge f(k)-\min(\rho h,1)-o(1).
```
Set
```math
b=f(k)-\min(\rho h,1)-h/2,\qquad L=c-y-b.
```
When $b\le0$, the bound $c\ge(3+\sqrt5)y$ already suffices, as checked below. Otherwise choose $\mathcal A\subseteq(V\cap E)\setminus P$ of size $(b+o(1))n$ and write $\mathcal Y=E\setminus(P\cup\mathcal A)$. Since $y+b\le 10/3$, we have $L>0$ and $|\mathcal Y|=(L+o(1))n$. For each row $T\in\mathcal A$, choose a direction $v(T)$ of a chosen edge incident to it. No direction is assigned more than $2k$ times.

## Projections and tournament scores

Take $T$ uniform on $\mathcal A$ and $Y$ independently uniform on $\mathcal Y$. Set
```math
p_i=\Pr(i\in T),\quad H=H(Y),\quad
 x_T=H^{-1}\sum_{i\notin T} e_Y(i),\quad x=\mathbb E_T x_T,\quad
 \pi_T=\Pr_Y(v(T)\in Y).
```
Put
```math
B=b/L,\quad Q_0=\frac12+\frac{y+b}{2L},\qquad X=\frac12-\frac{y}{2L}.
```
By (2), uniformly in $i$ and $T$,
```math
q_Y(i)\ge Q_0-B(1-p_i)-o(1),\qquad
 \pi_T\le X+B/2-Bp_{v(T)}+o(1). \tag{3}
```

For a fixed $T$, abbreviate $v=v(T)$. Conditional on $v\notin Y$, the projection of $Y$ outside $T$ has at most $r_v$ values. Taking unions with $Y$ preserves the chosen edge, so $Y\cup T$ is one of at most $r_v$ endpoints of the prescribed orientation. Hence
```math
x_T H\le H(Y\cup T)\le 1+\log r_v+\pi_T\log m. \tag{4}
```
The first inequality follows by conditioning on fewer preceding bits outside $T$.

For any $d$ cube vertices there are at most $d\log d/2$ internal edges. Indeed for a uniform vertex the entropy of one bit conditioned on all others is twice the corresponding number of edges divided by $d$. Their sum is at most $\log d$. In particular $\mathbb E_T r_v=O(\log n)$ and $\mathbb E_T\log r_v=O(\log\log n)$. The number of squares in $\mathcal F$ is at most
```math
\frac14\sum_i r_i\log r_i\le\frac m8(\log m)^2=o(n^2),
```
by applying the same bound to lower endpoints in each direction and counting each square twice. If $v(T)\ne v(T')$ and neither assigned direction belongs to the opposite row, the four unions of endpoints give a square in those directions. The bounded number of assignments implies at most $o(n^2)$ exceptional row pairs, including those with equal directions.

Orient each pair of rows from $T$ toward $T'$ when $v(T)\in T'$, choosing arbitrarily if both or neither direction is available. Let $D_T$ be the resulting outdegree divided by $|\mathcal A|$. Then $\mathbb E_T(D_T-p_{v(T)})_+=o(1)$ and $\mathbb E_T D_T=1/2+o(1)$. Equations (3) and (4) imply $x\le X+o(1)$. Using (1) and (3) now gives
```math
1/\Phi\ge Q_0-BX,\qquad
 (\sqrt5-2)L^2\ge y(L+b).
```
Thus $L>4y$, and the interval $[X-B/2,X+B/2]$ is contained in $(0,1)$ since $y+b\le10/3$.

For every fixed increasing convex function $V$ on $[0,1]$ with bounded derivative we have the stronger estimate
```math
\mathbb E_T V(\pi_T)\le\int_0^1 V(X+B/2-Bt)\,dt+o(1). \tag{5}
```
Indeed replacing $p_{v(T)}$ by $D_T$ in the upper bound costs $o(1)$ on average. In any tournament on $a$ vertices the $j$ highest outdegrees sum to at most $j(a-j)+\binom j2$, the sum of the $j$ highest degrees in a transitive tournament. Equality holds for $j=a$. By convexity and majorization, the average of the convex function $t\mapsto V(X+B/2-Bt)$ on the normalized degrees is at most its average on $0,1/a,\ldots,(a-1)/a$. Take the limit of these Riemann sums.

## Conditioning the entropy kernel on the assigned direction

Use the constants
```math
d=\sqrt5-2,\qquad D=.236068>d,\qquad G=.305.
```
For $0<r<1$ set $\kappa(r)=2r-h_2(r^2)/h_2(r)$ and put $\kappa(0)=\kappa(1)=0$. We need only $\kappa(r)\le G$, verified below. Define a vector
```math
\phi(r)_j=\frac{r(1-r^j)}{\sqrt{j(j+1)\ln2}},\qquad j\ge1 .
```
Expanding the logarithm in the entropy gives
```math
\langle\phi(r),\phi(s)\rangle=r h_2(s)+s h_2(r)-h_2(rs),
 \qquad \|\phi(r)\|^2=\kappa(r)h_2(r).
 \tag{6}
```
These extend to the endpoints by continuity.

For each fixed $T$, reveal $v$ first and retain the reference order on the other coordinates. Let $Y^j$ have the law of $Y$ conditional on $Y_v=j$, for $j=0,1$. We use each law only if its conditioning event has positive probability. For $i\ne v$, let $R_i^j$ denote the posterior probability of absence in this law. Write
```math
q_i^j=\mathbb E R_i^j,\qquad
 e_i^j=\mathbb E h_2(R_i^j)/H,\qquad
 C_i^j=\mathbb E\phi(R_i^j)/\sqrt H .
```
We have $\sum_{i\ne v}e_i^j\le1$ by uniformity of the conditional law on a subset of $\mathcal Y$, and $`\|C_i^j\|^2\le G e_i^j`$ by Jensen. Put $\ell=\log m/H=1+o(1)$. Applying (1) to two independent inputs from the same conditional law gives
```math
\sum_{i\ne v}q_i^j e_i^j\le\ell/\Phi,\qquad
 \sum_{i\ne v}\|C_i^j\|^2
 \le(2-\Phi)\sum_{i\ne v}q_i^j e_i^j\le d\ell. \tag{7}
```
For the second inequality use (6) and the scalar Chase–Lovett inequality with two independent copies of the posterior. This step keeps a smaller loss for the conditional laws than the uniform scalar bound $G$.

Now use one independent input from each conditional law. The same chain rule and (6) give
```math
\sum_{i\ne v}(q_i^0 e_i^1+q_i^1 e_i^0)
 \le\ell+\sum_{i\ne v}\langle C_i^0,C_i^1\rangle. \tag{8}
```
Put $\pi=\pi_T$ and $`z_T=\pi\sum_{i\notin T,\,i\ne v} e_i^1`$, with $z_T=0$ when $\pi=0$. Moving bit $v$ to the front increases its contribution by at most one bit and decreases all others by at most one bit in total. By the projection property the state-zero entropy outside $T$ is at most $\log r_v$ before normalization. It follows that
```math
0\le z_T\le\pi,\qquad
 |z_T-x_T|\le(2+\log r_v)/H. \tag{9}
```
By Cauchy–Schwarz the inner product in (8) is at most $d\ell$. Its part outside $T$ is $O(\sqrt{\log r_v/H})$. Inside $T$, (7) and $`\sum_{i\in T,\,i\ne v} e_i^1\le1-z_T/\pi`$ give the bound
```math
\sqrt{d\ell G}\,\sqrt{1-z_T/\pi}
```
when $\pi>0$. Thus up to an error tending to zero on average the inner product is bounded by
```math
\min\{D,\sqrt{DG}\sqrt{1-z_T/\pi}\}.
```

Multiply the two self-comparisons in (7) by $2(1-\pi)^2,2\pi^2$ respectively and the mixed comparison (8) by $2\pi(1-\pi)$. The left sides combine to twice the average absence probability weighted by normalized input entropies, up to $O(1/H)$ from moving and omitting bit $v$. At $\pi=0,1$ the mixed term has zero weight. Average over $T$ and insert (3) and (9) to obtain
```math
2Q_0-1-D
 \le\mathbb E_T\left[
  2Bz_T-2\pi(1-\pi)\left(D-\sqrt{DG}\sqrt{1-z_T/\pi}\right)_+
 \right]+o(1). \tag{10}
```
Here we may replace $d$ by the slightly larger $D$ in the self-comparisons since both have nonnegative weights.

## Optimization and verification

For $\pi>0$, maximize the integrand in (10) with $0\le z_T/\pi\le1$. With $r=z_T/\pi$ the penalty vanishes up to $r=1-D/G$. Above that threshold the maximum is found by optimizing a quadratic in $\sqrt{1-r}$. Including the boundary value and setting $V_B(0)=0$ gives
```math
V_B(\pi)=2B(1-D/G)\pi+
 \frac{DG}{2B}\,\pi\,(2B/G-1+\pi)_+^2 . \tag{11}
```
Since $`\pi\mapsto \pi(\pi-a)_+^2`$ is convex and increasing for $\pi\ge0$, so is $V_B$. Apply (5). A necessary condition is
```math
\frac{y+b}{L}\le D+
 \frac1B\int_{X-B/2}^{X+B/2} V_B(t)\,dt. \tag{12}
```
This is the only numerical restriction still needed.

The file **verify_linear.py** excludes (12) by rational interval arithmetic. For fixed $t$, $V_B(t)$ is increasing in $B$ by its maximizing definition in (10). The verifier uses the upper endpoints for $B$ and both limits of integration, comparing expectations via common uniform quantiles. For evaluation, put $a=1-2B/G$. An antiderivative of $`t(t-a)_+^2`$ is $`(t-a)_+^4/4+a(t-a)_+^3/3`$.

The value of $h$ at which $b$ first vanishes is the larger of $f(k)/(\rho+1/2)$ and $2(f(k)-1)$. The range above this point is excluded by $c\ge(3+\sqrt5)y$, equivalently $c\ge(1+1/d)y$. In the remaining range bisect $[5,c_{\max}]\times[0,\min(k-s,h_{\rm stop})]$, where $c_{\max}$ is the claimed threshold. On each box $L\ge4y$ is already available, and a positive lower bound for the left-minus-right side of (12) excludes the box. The program returns a strict contradiction throughout the rectangle including the proposed endpoint.

For completeness, the bound $\kappa(r)\le .305$ through $r=.7$ follows from $\kappa(r)\le(2-\Phi)r$. For $r=1-\epsilon\ge.999$ with $r<1$, let $A=1+\ln(1/\epsilon)$. In natural units $h(r)\le\epsilon A$ and $h(r^2)\ge(1+r)\epsilon(A-\ln2-2\epsilon)$. Since $.305A>2(\ln2+2\epsilon)$, the ratio is at least $2r-.305$. On $[.7,.999]$, the function $h(r^2)$ is concave by its second derivative $2\ln((1-r^2)/r^2)-4/(1-r^2)$. So is $(2r-.305)h(r)$ since $h'<0$ and $h''<0$ there. Compare the chord of the first function to the tangent of the second at each midpoint on the mesh of width $.001$. **verify_kernel.py** checks the two endpoints on all 299 intervals, enclosing logarithms by the positive odd-power series in $(z-1)/(z+1)$ after reduction to $1\le z\le2$.

Run both checks with standard Python 3.10 or later.

~~~sh
python3 -IB verify_kernel.py
python3 -IB verify_linear.py
~~~
