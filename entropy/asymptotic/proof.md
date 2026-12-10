# A conditional asymptotic bound of 12.29 for union-closed families

Let $\mathcal F$ be a finite union-closed family of $m$ distinct sets with union $[n]$ and distinct incidence columns. Suppose every column occurs in fewer than $m/2$ sets. Put

```math
M_i=\bigcup_{A\in\mathcal F,\ i\notin A} A,\qquad
 \mathcal S=\{[n]\}\cup\{M_i:i\in[n]\},\qquad
 \mathcal E=\mathcal F\setminus\mathcal S .
```

An $i$-edge consists of two members differing exactly at $i$. Let $r_i$ count all $i$-edges and $s_i$ those with both endpoints in $\mathcal E$.

**Theorem.** For any sequence as above with $n\to\infty$, $r_i\ge5$ and $s_i\ge2$ in every direction,

$$
 \liminf\frac{m}{n}>12.29.
$$

Appendix C of [the manuscript](../frankl_entropy.pdf) proves these edge conditions for a counterexample minimizing first $m$ and then $n$. Here we impose them separately on every family in a sequence. It gives no explicit finite cutoff. In particular it does not increase a finite lower bound on the size of a smallest counterexample.

We use three ideas. We count rows near the largest members by graph distance, splitting off vertices of high degree. We apply the entropy estimate separately to two conditional input laws. A convex function of the incidence probabilities then allows the full tournament score inequality to replace a second-moment bound.

All logarithms are base two unless written $\ln$. All decimals denote exact rationals. The accompanying Python verifier uses only the standard library. We use the diagonal Chase–Lovett binary entropy inequality $h(t^2)\ge\Phi t h(t)$ with $\Phi=(1+\sqrt5)/2$.

## 1. Entropy estimates for the conditional laws

For binary entropy $h$ in bits, put

$$
 K(t)_j=\frac{t(1-t^j)}{\sqrt{j(j+1)\ln 2}},\quad j\ge1.
$$

The expansion of $h(t)/t$ gives, by continuity also at the endpoints,

$$
 h(rs)=s h(r)+r h(s)-\langle K(r),K(s)\rangle.
$$

We use two bounds on the diagonal,

```math
\|K(t)\|^2=2t h(t)-h(t^2)
 \le \min\{(2-\Phi)t,\gamma\}h(t),\qquad \gamma=.305. \tag{1}
```

The first is Chase–Lovett. A short certificate for the second appears below.

For any random member $W$ and fixed reveal order write $R_i$ for the conditional absence probability of $i$ given the preceding bits, $q_i=\mathbb E R_i$ and $e_i=\mathbb E h(R_i)$. Let $U(W)$ denote the concatenation over $i$ of the vectors $\mathbb E K(R_i)$. Coordinates of this vector are grouped into blocks indexed by $i$. For an independent copy $W'$ we condition the union bit on both past input histories. These determine the past union bits, so the chain rule gives

```math
D:=\log m\ \ge H(W\cup W')\ge 2\sum_i q_i e_i - \|U(W)\|^2 .
```

Cauchy–Schwarz and (1) give the block bounds

```math
\|U_i(W)\|^2\le (2-\Phi) q_i e_i,
 \qquad \|U_i(W)\|^2\le\gamma e_i .
```

It follows that

```math
\sum_i q_i e_i\le D/\Phi,
 \qquad \|U(W)\|^2\le(\sqrt5-2)D\le\lambda D,
 \qquad \lambda=.236068. \tag{2}
```

The crucial point is that the last bound applies independently to each conditional input law on the family, in any reveal order.

## 2. Counting rows near the largest members

Pass to a subsequence realizing a finite lower limit $c$ of $m/n$. Order columns by inclusion of supports, and let $D_i$ be the downset of $i$ in this order. Then $M_i=[n]\setminus D_i$. Thus $|\mathcal S|=n+1$, and each maximal column occurs in exactly $n$ of its rows. All other columns are dominated by maximal ones. In particular $m>2n$. For the uniform law on $\mathcal E$, every occurrence probability is at most $(m/2-n)/(m-n-1)$. Since $H=\log n+O(1)$, (2) gives $c\ge3+\sqrt5$.

The distinguished $i$-edge has lower endpoint $M_i$ and exists by taking unions with $M_i$. Every other $i$-edge has lower endpoint in $\mathcal E$ and upper endpoint in $\mathcal E$ or equal to $M_z$ for some $z\ne i$. Indeed, an edge starting at $M_z$ with $z\ne i$ would produce a larger member missing $z$, and one ending at $[n]$ starts at $M_i$.

In each direction select four nondistinguished edges, at least two entirely in $\mathcal E$. Consider the undirected graph on their endpoints. Let $d_0=\lceil\log n\rceil$ and $r=\lfloor\sqrt{\log n}\rfloor$. Call a vertex of degree exceeding $d_0$ a hub. There are $O(n/d_0)=o(n)$ hubs. In the graph induced by nonhubs measure distance to the set of all nonhub vertices $M_z$. Unreachable vertices have infinite distance.

Choose an integer $j\in[r,2r]$ so that only $O(n/r)=o(n)$ nonhub edges cross from distance $\le j$ to distance $`>j`$. Such a choice exists since each edge crosses at most one of these cuts. Call the two groups near and far. Discard every direction having a crossing edge, losing $o(n)$ directions. Assign each remaining edge with a nonhub endpoint to that endpoint's group and assign edges between hubs to the far group. A hub can occur in both vertex counts, at a total cost of $o(n)$.

**Near rows have a uniform incidence estimate.** For any maximal column $a$, a near nonhub row missing $a$ is reachable in at most $2r$ steps from $M_a$ or from an endpoint of one of the at most four selected $a$-edges. Indeed only $M_a$ among the sources can miss $a$, and only an $a$-edge changes this bit. In the nonhub graph these balls have size $O((d_0+1)^{2r+1})=o(n)$ uniformly in $a$. Consequently any collection of near nonhub rows loses at most $o(n)$ occurrences of each maximal column relative to full incidence.

We record the elementary compression bound used for counting. A vertex set with $j_i\le4$ specified edges in direction $i$ has cardinality at least $\sum_i f(j_i)$, where

$$
 (f(0),f(1),f(2),f(3),f(4))=(0,1,3/2,2,7/3).
$$

To see this, compress each coordinate down until a downset is reached. In its own direction a compression preserves the number of edges. For another direction the edge count between two fibres is their intersection size, which cannot decrease when both fibres become initial segments. In the downset count each nonempty set $S$ with weight $1/|S|$ on each of its points. A point on at least $j$ edges belongs to at least $j$ sets. For $j\le3$ the singleton and the required pairs give the bound. For $j=4$ use either three pairs or a triple and two pairs, in addition to the singleton.

For a retained direction let $k$ count its far edges, $u$ its near edges entirely in $\mathcal E$, and $t$ its near edges ending at some $M_z$. Thus $k+u+t=4$ and $0\le t\le2$. Pass to subsequences on which their empirical joint law converges, with expectation denoted by $`\mathbb E_*`$, and let $`b=\mathbb E_* f(k)`$. Let the number of near nonhub rows in $\mathcal E$ divided by $n$ tend to $d$. Compressing each group separately and ignoring the $o(n)$ hubs shows

```math
d\ge\mathbb E_* f(u),\qquad
 \#\{\text{far nonhub endpoints in }\mathcal E\}\ge (b-o(1))n.
```

Here every nonhub endpoint outside $\mathcal E$ is near by definition.

Also $d\ge\mathbb E_* t/2$. Indeed a lower endpoint of an edge ending at $M_z$ has the form $`M_z\setminus\{i\}`$, and it occurs at most twice among all such edges. If two descriptions coincide then $`D_z\cup\{i\}=D_w\cup\{j\}`$ with $i\ne j$, $z\ne w$, $i\notin D_z$, $j\notin D_w$. Now $j\in D_z$, and if $z\ne j$ then $z\in D_w$, forcing $D_z\subseteq D_w$, a contradiction. Thus $z=j$, and likewise $w=i$, giving at most one partner. The lower endpoints which are hubs account for $o(n)$ distinct rows.

For all twelve possible profiles the following inequalities hold by direct substitution,

$$
 f(k)+f(u)\ge3/2,\qquad 6 f(k)+6 f(u)+(5/2)t\ge14.
$$

Consequently $1+d\ge y$, where

```math
y=\max\left\{\frac52-b,\frac{25-6b}{11}\right\},
 \qquad 0\le b\le\frac73. \tag{3}
```

Remove $\mathcal S$ together with $(y-1+o(1))n$ near nonhub rows of $\mathcal E$. The incidence estimate and domination show that every column has at most $(c/2-y+o(1))n$ occurrences in the remaining rows, uniformly. Take $\mathcal A$ to consist of $(b+o(1))n$ far nonhub endpoints in $\mathcal E$. Write $\mathcal Y$ for all remaining rows outside $\mathcal A$ and $L=c-y-b$. Then $|\mathcal Y|=(L+o(1))n$ and $L>0$ since $y+b\le10/3$.

If $b=0$, take $\mathcal A$ empty. Applying (2) to uniform $Y$ on $\mathcal Y$ gives $c\ge (3+\sqrt5)y>12.29$. Suppose henceforth that $b>0$.

## 3. Projection and the distribution of tournament scores

Choose one incident retained far edge for each $T\in\mathcal A$, writing $v(T)$ for its direction. Each direction is assigned at most eight times. Take $T$ uniform on $\mathcal A$, independent of $Y$ uniform on $\mathcal Y$. In a fixed order let $e_i$ be the conditional entropies of $Y$. Use the notation

$$
 B=b/L,\quad X=\tfrac12-y/(2L),\quad R=\tfrac12+(y+b)/(2L),\quad
 p_i=\Pr(i\in T),\quad \pi_T=\Pr_Y(v(T)\in Y).
$$

The remaining incidence bound gives

$$
 q_i:=\Pr(i\notin Y)\ge R-B(1-p_i)-o(1),\qquad
 \pi_T\le X+B/2-Bp_{v(T)}+o(1). \tag{4}
$$

Put $x_T=\sum_{i\notin T} e_i/D$ and take a subsequence with $\mathbb E_T x_T\to x$. The chain rule gives $D x_T\le H(Y\setminus T)$. When $v=v(T)$ is absent from $Y$, taking unions with $Y$ preserves the chosen edge. Hence $Y\cup T$, equivalently $Y\setminus T$ for fixed $T$, has at most $r_v$ possible values on this event. Consequently

$$
 D x_T\le 1+\log r_v+\pi_T D. \tag{5}
$$

A family of $s$ cube vertices has at most $s\log s/2$ internal edges. For a uniform vertex the sum of the entropies of each bit given every other bit equals twice the edge count divided by $s$, and is at most $\log s$ by the chain rule. Thus $\sum_i r_i\le m\log m/2$, implying $\mathbb E_T\log r_v=O(\log\log n)$. Squares using direction $i$ correspond to edges among the $r_i$ lower endpoints. The number of squares is therefore at most $\tfrac14\sum_i r_i\log r_i=O(n\log^2 n)$.

For two rows $T,T'$ with distinct assigned directions, if $v(T)\notin T'$ and $v(T')\notin T$ the four unions of the two pairs of endpoints form a square. The bounded assignment multiplicity makes the number of such pairs $o(n^2)$. Pairs with equal directions also number $o(n^2)$. Orient the complete graph on $\mathcal A$ from $T$ to $T'$ whenever $v(T)\in T'$, breaking ties and resolving invalid pairs arbitrarily. If $a_T$ is its outdegree divided by $|\mathcal A|$, then $\mathbb E_T(a_T-p_{v(T)})_+=o(1)$. The mean outdegree fraction tends to $1/2$. By (4) and (5),

$$
 0\le x\le X,\qquad
 Q(x):=R-Bx\le\liminf\frac{\sum_i q_i e_i}{D}
 \le 1/\Phi<\rho:=.618034. \tag{6}
$$

Here $H(Y)/D\to1$ and the final upper bound follows from (2). In particular $Q(X)\le\rho$, or $\lambda L^2\ge y(c-y)$. This forces $c>7.5$. In fact $y+b\ge5/2$ and $1\le y\le5/2<c/2$. Were $3+\sqrt5\le c\le7.5$, we would need $\lambda(c-5/2)^2\ge c-1$, which fails on $[5,7.5]$ by convexity and the two endpoint values.

For any increasing convex continuously differentiable $g$ on $[0,1]$ we now have

```math
\limsup\mathbb E_T g(\pi_T)
 \le \int_0^1 g(X+B/2-Bz)\,dz. \tag{7}
```

Indeed $X\pm B/2$ belong to $[0,1]$ since $c>7.5>2(y+b)$. Equation (4) and the mean bound on invalid pairs allow replacement of $\pi_T$ by $X+B/2-Ba_T$ in an upper bound with vanishing error. In a tournament of order $N$ the sum of the largest $j$ outdegrees is at most $j(N-j)+\binom j2$, the sum of the largest $j$ entries of $(0,1,\ldots,N-1)$. The totals agree. By convexity and majorization the average of $g(X+B/2-Ba_T)$ is bounded by the corresponding Riemann sum on these equally spaced scores. This proves (7).

## 4. Using two conditional input laws

For each fixed $T$, reveal $v=v(T)$ first and retain the common order of the other bits. Moving one bit forward changes the sum of the absolute differences of the bit entropies by at most two bits. The moved bit gains at most one and every other bit can only lose.

Write $\pi=\pi_T$ and consider the laws $Y_0,Y_1$ of $Y$ given $Y_v=0,1$ respectively. An empty branch has zero weight and can be omitted. Write $U^0,U^1$ for their vectors in (2), with block $v$ omitted. In the reordered law of $Y$ the vector outside block $v$ is $(1-\pi)U^0+\pi U^1$. Each squared norm is at most $\lambda D$ by (2). Let $E_j(I)$ denote the sum of the bit entropies on a set of coordinates $I$ in the conditional law $Y_j$, in this order, with $v$ omitted. For the complement $T^c$ we have

$$
 E_0(T^c)\le\log r_v,\qquad
 \pi E_1(T)\le (\pi-x_T)D+3+\log r_v .
$$

The first inequality follows by projection. For the second, the reordered entropy outside $T$ and excluding $v$ is at least $Dx_T-3$. Subtract the contribution from branch zero and use $H(Y_1)\le D$.

On $T^c$ the cross inner product is at most $`\sqrt{\gamma\log r_v\,\lambda D}`$ by (1)–(2), with negligible expectation after division by $D$. On $T$ it is at most $`\sqrt{\lambda D\,\gamma E_1(T)}`$. With $\delta_T=(3+\log r_v)/D$, the latter contributes at most

```math
2\sqrt{\lambda\gamma\,\pi(1-\pi)^2(\pi-x_T+\delta_T)}
 \ \le\ a(\pi-x_T+\delta_T)+\frac{\lambda\gamma}{a}\pi(1-\pi)^2
```

to the normalized squared norm, for any $a>0$. The omitted bit costs $O(1/D)$ and $\mathbb E_T\delta_T=o(1)$. Including the two diagonal terms, the averaged normalized loss is at most

$$
 \mathbb E_T g_a(\pi_T)-a\mathbb E_T x_T+o(1),
 \qquad
 g_a(z)=\lambda(1-2z+2z^2)+az+
              (\lambda\gamma/a)z(1-z)^2.
$$

For $a\ge\gamma$, $g_a''(z)=4\lambda+(\lambda\gamma/a)(6z-4)\ge0$ and $g_a'(0)=a-2\lambda+\lambda\gamma/a>0$ by $\gamma>\lambda$. Thus (7) applies. The mean of $1-2z+2z^2$ and that of $z(1-z)^2$ for uniform $z$ on $[X-B/2,X+B/2]$ are

$$
 W=1-2X+2X^2+B^2/6,\qquad
 J=X(1-X)^2+(3X-2)B^2/12 .
$$

Applying the union entropy inequality from Section 1 in each reordered law of $Y$, averaging, then using (4), (6) and (7), gives the necessary condition

$$
 1\ge 2(R-Bx)-\lambda W-a(X-x)-(\lambda\gamma/a)J
 \qquad(a\ge\gamma). \tag{8}
$$

## 5. Exact algebra

Suppose $7.5<c\le12.29$. When $2B\le\gamma$ take $a=\gamma$. The right side of (8) is nondecreasing in $x$, so use $x\ge(R-\rho)/B$ from (6) to obtain

$$
 1\ge G_1=2\rho-\lambda(W+J)-\gamma X+
                 \gamma(R-\rho)/B .
$$

When $2B\ge\gamma$, choose $a=2B$ to cancel $x$. Here $b\ge\gamma(7.5-10/3)/2>5/8$ and

$$
 1\ge G_2=2(R-BX)-\lambda W-\lambda\gamma J/(2B).
$$

The verifier proves the opposite strict inequalities. For $G_1$ it checks positivity of $bL^3(G_1-1)$ on $0\le b\le1/2$ and $1/2\le b\le7/3$ separately, using the two affine formulas (3). For $G_2$ it checks $bL^2(G_2-1)>0$ on $5/8\le b\le7/3$. The $c$ interval is $[7.5,12.29]$ throughout. After cancellation the polynomials have degree at most four in each variable. For the applicable interval $[l,u]$ of $b$, substitute

$$
 b=(l+us)/(1+s),\qquad c=(7.5+12.29t)/(1+t)
$$

and multiply by $(1+s)^4(1+t)^4$. The script recovers the 25 ordinary coefficients by rational interpolation at $s,t=0,1,\dots,4$. Every coefficient is positive on each of the three checks. The leading terms give strict positivity also at the upper edges. This contradiction proves the theorem.

## Scalar certificate for (1)

For $0\le r\le .7$ use $(2-\Phi)r<.4\cdot .7$ away from the trivial endpoint. For $.999\le r<1$, put $\epsilon=1-r$ and $A=1+\ln(1/\epsilon)$. In natural units, $h(r)\le\epsilon A$ and $h(r^2)\ge (1+r)\epsilon(A-\ln2-2\epsilon)$ by $-\ln(1-z)\ge z$ and $1-r^2\le2\epsilon$. As $\gamma A>2(\ln2+2\epsilon)$ this yields $h(r^2)\ge(2r-\gamma)h(r)$.

On $[.7,.999]$, $h(r^2)$ is concave since its second derivative in natural units is $2\ln((1-r^2)/r^2)-4/(1-r^2)<0$. The function $(2r-\gamma)h(r)$ is concave as well. On each interval of length $.001$ the script compares the chord of the first function with the tangent of the second at the midpoint. It certifies strict separation at both endpoints. To enclose logarithms it rescales to $1\le w\le2$ and sums $2\sum_{j=0}^{15}z^{2j+1}/(2j+1)$, $z=(w-1)/(w+1)$, with error at most $2z^{33}/(33(1-z^2))$.

Run `python3 verify.py` with assertions enabled to check every finite calculation.
