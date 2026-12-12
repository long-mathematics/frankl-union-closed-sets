# A universal frequency bound from reweighted resampling

[Certificate and replay](README.md) · [Research log](../../ongoing.md)

**Research draft, 12 December 2026.** Let $\mathcal F$ be a finite union-closed family of distinct finite sets with nonempty union. Some element belongs to a fraction of its members strictly greater than

```math
(1-q)\frac{1+\kappa+\epsilon}{1+\kappa}
=\frac{10039}{25000}\,\frac{1763003}{1763000}
>0.4015606,\qquad
q=\frac{14961}{25000},\quad \kappa=\frac{763}{1000},\quad \epsilon=3\cdot10^{-6}.
```

This calculation builds on Mira's [*A frequency bound above 0.401 for union-closed families*](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex) (hereafter M). M gives $>0.4010002$. We use M's conditional resampling, signal, entropy comparison, small-entropy lemmas and common-mask argument. We change the price of the first union **inside** the entropy comparison and refit the dual inequalities, including the ones at small entropy. The generalized constants and finite certificate are given below. The argument relies on the analytic lemmas identified in §3. It awaits independent review.

## 1. The entropy statement and its consequence

For a random subset $X$ with omission probability $q$ at each coordinate, we will construct two random unions $G,U$ of copies of $X$, possibly dependent, satisfying

```math
 H(U)+\kappa H(G)\ge (1+\kappa+\epsilon)H(X). \tag{1}
```

All entropies use natural logarithms. Write $h$ for binary entropy. To obtain the family result, adjoin the empty set if necessary, an operation that cannot increase the largest frequency. Let the resulting family have $N\ge2$ rows on $n$ points. Suppose the displayed frequency bound fails. Choose a uniform row with probability $r=(1+\kappa)/(1+\kappa+\epsilon)$ and the empty set otherwise. The resulting $X$ satisfies $H(X)>r\log N$ by strict concavity and has omission probabilities $q_i\ge q$.

Use $m$ independent copies of this row, and independently draw a common array of bits $B_{ij}$ with zero probabilities $q/q_i$ and independent entries, for $j=1,\ldots,k$. Set $Y_{\ell i j}=X_{\ell i}\vee B_{ij}$. This has the common omission probability $q$. The image of the full product of the family and mask spaces is union-closed, with at most $N^m2^{nk}$ members. Given the mask, the rows are recoverable whenever each $i$ has at least one zero mask entry. Thus

```math
 H(Y)\ge H(Y\mid B)\ge (1-n(1-q)^k)mH(X).
```

Apply (1) to $Y$ and bound each output entropy by $m\log N+nk\log2$. Divide by $m$, then send $m$ and finally $k$ to infinity. This gives $(1+\kappa)\log N\ge (1+\kappa+\epsilon)H(X)$, a contradiction.

## 2. Four histories

Take independent $A,B$ with law $X$ and union $G$. In a fixed order of coordinates let $x,y$ be their probabilities of omitting the current point given their respective histories. These are independent with mean $q$. Write $e=\mathbb E h(x)$. The four labels $0,1,2,3$ of the pair denote omissions by both, by $A$ alone, by $B$ alone, and by neither. The vector of probabilities given the histories is

```math
 \pi=(g,x(1-y),(1-x)y,(1-x)(1-y)),\qquad g=xy.
```

For each coordinate $i$ draw a signal $M_i$ according to the two forecasts and label. Signals are independent given the two rows. Use densities $\ell_j$ with respect to a uniform distribution on $D_i$ symbols, as specified below. Given $Z=(G,M)$ take an independent repeat $(C,D)$ of the pair from the posterior given $Z$. Its marginal is again the independent-pair law. The two pairs need not be independent without conditioning on $Z$. Use primes for the second pair. The signal rule respects interchanging the arms, so all four unions across pairs have the same law as $U=A\cup C$.

For a single coordinate let $F$ be all four histories, $S,S'$ the pair labels, $T$ the indicator of common omission by both pairs. Write $p_{st}=\Pr(T=1\mid F)+\Pr(S=s,S'=t\mid F)$ for $s,t\in\{1,2\}$. These are the four conditional cross-union omission probabilities. Put

```math
 L=\tfrac14\mathbb E\sum_{s,t}h(p_{st}),\qquad
 R=4e+2H(M_i\mid A,B)-\log D_i-H(S,S',M_i\mid F).
```

Conditioning on all histories gives $\sum L\le H(U)$. Conditional independence and the determination of $G$ by each pair give
$H(A,B,C,D,M)=2H(A,B,M)-H(G,M)$.
Expanding the right hand side, using $H(M\mid G)\le\sum\log D_i$ and bounding the left hand side above by $\sum H(S,S',M_i\mid F)$ yields $\sum R\le H(G)$. It suffices to establish

```math
 L+\kappa R\ge (1+\kappa+\epsilon)e. \tag{2}
```

All tables below use closed intervals. Choose a fixed side at boundaries, making the same choice in the two arms. A swap of forecast intervals swaps labels 1 and 2 of the trial vector. This preserves the signal and permutes the four $p$ variables. The lower triangle, including both orders of the forecasts inside each diagonal rectangle, suffices.

## 3. Small conditional entropy

Use a constant signal for $e\le 183/500$. Let $u=\mathbb E h(g)$, $\tau=(\pi_1,\pi_2,\pi_3)/(1-g)$ and take a strictly positive trial vector $\tilde\tau=(ts,t(1-s),1-t)$ depending only on the two forecasts, with $0<t,s<1$. Terms with factor $1-g=0$ vanish. Put

```math
 C=\tfrac13\big[(1-s^2)^{3/2}+2(1-s(1-s))^{3/2}
                 +(1-(1-s)^2)^{3/2}\big],\qquad
 f=\sqrt{-2\log\big((1-t^2)^{3/2}+t^3 C^3\big)}.
```

We use M's [four disjoint increments lemma and entropy product estimate](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex#L182-L378). Here are the dependence on $\kappa$ and the reduction. Let $w=\Pr(T=0\mid F)$, let $P$ be the conditional label-pair law there, and let $c$ and $r$ be its mass and normalized distribution on $\{1,2\}^2$. Set $H^c(r)=-\sum(1-r_j)\log(1-r_j)$. The increments lemma gives

```math
 4L\ge 3H(T\mid F)+\mathbb E w[h(c)+cH^c(r)].
```

The product estimate, with $Q=\tilde\tau\otimes\tilde\tau'$, gives
$h(c)+cH^c(r)+3D(P\Vert Q)\ge f f'$.
Although M states its lemma with $4\kappa=16/5$, the proof first establishes the stronger coefficient 3 by grouping the four outcomes and applying the normalized $3/2$ power inequality. Its log-concavity argument for the product lower bound has no price parameter. Thus we may use $4\kappa=763/250\ge3$. Expanding divergences gives

```math
 R=2u-H(T\mid F)+\mathbb E wD(P\Vert Q)
       -2\mathbb E(1-g)D(\tau\Vert\tilde\tau).
```

Use $H(T\mid F)\le u$. Given $Z$ the two copies are independent and $T$ is determined. Hence $\mathbb E[wff']=\mathbb E[(1-T)(\mathbb E[f\mid Z])^2]$, at least $(\mathbb E[(1-g)f])^2/(1-q^2)$. With $\alpha=\kappa+3/4=1.513$ we obtain

```math
 L+\kappa R\ge \alpha u -2\kappa\mathbb E(1-g)D(\tau\Vert\tilde\tau)
        +\frac{(\mathbb E[(1-g)f])^2}{4(1-q^2)}. \tag{3}
```

### From zero to 0.001

At $e=0$, $L\ge0$ and $R=0$. For $0<e\le 10^{-3}$ use M's [single-orientation and tangent bounds](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex#L385-L518). We specify the parameter changes so the numerical margin can be checked. The binary divergence estimate there again requires only $4\kappa\ge3$. Take the larger of the two mixed masses in $\tau$, denoted $m$. The single-orientation version of (3) has zero divergence penalty and $f_0(m)=\sqrt{8/3}\,m\sqrt{1-m^2}$ in place of $f$.

Put $D_0(x)=2xh(x)-h(x^2)$, $S=\mathbb E[1_{x>0.9}\sqrt{D_0(x)}]$ and $z=\mathbb E[1_{x\le0.9}h(x)]$. The kernel inequality $u\ge 2qe-(S+z)^2$ and $\mathbb E[(1-g)f_0(m)]\ge 2(1-q)\sqrt{8/(3\log2)}\, S$ of M imply

```math
 L+\kappa R\ge 2\alpha qe-\{\alpha(S+z)^2-\eta S^2\},\qquad
 \eta=\frac{8(1-q)}{3(1+q)\log2}.
```

The unique $r_0$ satisfying $qh(r_0)/(1-r_0)=e$ is less than $1/5400$ by $h(r)\ge r(\log(1/r)+1-r)$. M's tangent argument yields $S\le B-c_0z$, where

```math
 B=q\frac{\sqrt{2(\log 2)r_0}}{1-r_0},\qquad
 c_0=\frac{\sqrt{2\log2}(1+r_0)}{2\sqrt{r_0}\log(1/r_0)}>4.
```

Using $0.693<\log2<0.694$ and $8.59<\log5400<8.60$, we have
$0.965<\eta<0.97$,
$B^2/e\le 2q\log2/[(1-r_0)(\log(1/r_0)+1-r_0)]<0.087$
and $(\alpha-\eta)c_0>\alpha$. The expression in braces increases with $S$, then decreases with $z$ upon substituting $B-c_0z$. It is at most $(\alpha-\eta)B^2<0.04768e$. Since $2\alpha q=1.81087944$, (2) follows.

### From 0.001 to 0.366

Linearize the last term of (3) using $a^2/(4b)\ge \lambda a-\lambda^2b$. Since $(1-g)H(\tau)=h(x)+h(y)-h(g)$, it suffices to lower-bound the expectation of

```math
 J=2\kappa\left(h(x)+h(y)+\sum_{j=1}^3\pi_j\log\tilde\tau_j\right)
     +(3/4-\kappa)h(g)+(1-g)(\lambda f-\lambda^2).
```

Write $a=h(x), b=h(y)$ and use the common polynomial

```math
 P(x,y,a,b)=c_0+c_1(x+y)+c_2xy+c_3(a+b)+c_4(xb+ya)+c_5ab.
```

Here the $c_j$ are table entries, separate from the tangent slope above. Put $s_x=\sigma(x)$, $s_y=\sigma(y)$ for a continuous piecewise linear function on the supplied grid. For the range containing $\mathbb E s_x$ we certify $J\ge B$ where

```math
 B=P+d_0(s_x+s_y)+d_1(s_xy+s_yx)+d_2(s_xb+s_ya)+d_3s_xs_y
        +V(x)(y-q)+V(y)(x-q).
```

The last two terms have zero expectation. The node tests $0\le\sigma(x)\le 0.9h(x)+0.1x$ hold between nodes by concavity. Thus $\mathbb E s_x\in[0,0.39]$. By independence the expected polynomial is obtained by replacing $x,y$ by $q$, $a,b$ by $e$, and both $s$ values by their mean. The tests $c_5,d_3\le0$ give separate concavity in the two means. The four endpoint tests on each range prove $\mathbb E B\ge (1+\kappa+\epsilon)e$.

On each rectangle the prior is constant and $V,\sigma$ are affine in each argument. The node tests
$c_3+c_4y+c_5h(y)+d_2\sigma(y)\le\alpha$
hold throughout since the left side is convex between nodes. In the $x$ direction, the coefficient of $h(x)$ in $J-B$ is therefore at least $\kappa-3/4$. The only other nonlinear contribution is $-(\kappa-3/4)h(xy)$, and $h(x)-h(xy)$ is concave in $x$ by differentiation. This proves separate concavity in both directions. Four lower bounds at the corners of each closed rectangle suffice. The checker finds rational $s,t$ separately for each rectangle and range, and verifies all these comparisons.

## 4. Medium and large conditional entropy

In each entropy block and forecast rectangle use the supplied positive vector $z$, real number $f$ and signal. Here $f$ denotes a tabulated feature, independent of the small-entropy formula. For a nonconstant signal use $D_i=2^{40}$ and symbols $s=0,1/D_i,\ldots,1-1/D_i$. With $b D_i$ integral and $0<b<1$ take

```math
 \ell_0=1,\quad \ell_1=\ell_2=1-\rho+\rho\,1_{s<b}/b,\quad
 \ell_3=1-\rho+\rho\,1_{s\ge b}/(1-b).
```

Use a singleton space in a block with all amplitudes zero. In any other block use the same uniform reference space throughout, with all densities one for a zero amplitude. Write $\langle\ell_j,\ell'_k\rangle$ for the uniform average of the product. Put $\beta=1/(4\kappa)=250/763$. For four variables $p_i$ indexed by ordered pairs in $\{1,2\}^2$, let $K_*$ be the product of $p_i^\beta$. Define $K_{jk}$ using $p_i^\beta$ at $i=(j,k)$ and $(1-p_i)^\beta$ elsewhere. There is no matching index if $j$ or $k$ equals 3. Use

```math
 N(z,z')=\max_{p\in[0,1]^4}\left[
 z_0z'_0K_*+\exp(ff')\sum_{j,k=1}^3 z_jz'_k\langle\ell_j,\ell'_k\rangle K_{jk}
 \right].
```

If $N\le1$ for every pair of rectangles, the cross-entropy argument of M gives

```math
 L+\kappa R\ge \mathbb E J_z,\qquad
 J_z=2\kappa\left(h(x)+h(y)+\pi\cdot\log z\right). \tag{4}
```

Indeed, at fixed histories use the actual four $p_i$. The summands before averaging, divided by $D_i$, are subprobabilities on $(S,S',M_i)$. In the expected negative log score the orientation factors give $4\beta L=L/\kappa$. The signal terms give $2H(M_i\mid A,B)-\log D_i$ and the weights give $-2\mathbb E\pi\cdot\log z$. The remaining term is $-\mathbb E[(1-T)ff']\le0$ by conditional independence given $Z$. Bounding the conditional entropy above by that score gives (4).

### Weights for each pair of rectangles

For each entropy interval $[l,r]$ take piecewise linear $W,V_+,V_-$, with $V_\pm\ge0$, and put $V=V_+-V_-$, $Q=lV_+-rV_-$. Use the polynomial $P$ from §3 with fresh coefficients and set

```math
 B=P+W(x)(y-q)+W(y)(x-q)+V(x)h(y)+V(y)h(x)-Q(x)-Q(y).
```

The $W$ terms have zero mean. The other correction terms have nonnegative total mean because $eV-Q=(e-l)V_++(r-e)V_-\ge0$. The checks $c_5\le0$ and $P(q,q,e,e)\ge(1+\kappa+\epsilon)e$ at $l,r$ prove the required mean bound throughout. The node test

```math
 c_3+c_4 y+c_5h(y)+V(y)\le 2\kappa
```

extends by convexity between nodes. Therefore $J_z-B$ is separately concave for the constant trial vector on each rectangle $I$. Let $d_I$ be a rounded lower bound for the minimum of $J_z-B$ at its four corners. Replacing the trial vector by $z\exp[-d_I/(2\kappa)]$ secures $J\ge B$. By homogeneity it suffices to check, with the original vectors,

```math
 763\log N(z_I,z_{I'})\le 500(d_I+d_{I'}). \tag{5}
```

The right side uses the smallest sum over the block's planes, with the **same plane** in both terms. Each plane is allowed its own rescaling. This works because $e$ is fixed before drawing either pair.

### A finite upper bound on the norm

Group the six distinct patterns of binary factors in the norm into the all-ones pattern of coefficient $A$, the all-zeros pattern of coefficient $b_0$, and the single-one patterns of coefficients $b_1,\ldots,b_4$. The $b_j$ include $\exp(ff')$. For each coefficient the checker uses an upper bound. Counting symbols gives the overlap $1-\rho\rho'+\rho\rho'\,u$, where $u$ is $1/\max(b,b')$ for two lower intervals, $1/(1-\min(b,b'))$ for two upper intervals, and $(b-b')_+/(b(1-b'))$ for lower against upper. The constant case has overlap one.

By the variational formula for log-sum-exp, followed by maximizing in each $p_i$, the log norm is bounded by the maximum over $t\in[0,1]$ and probability vectors $m=(m_0,\ldots,m_4)$ of

```math
 \Phi=h(t)+(1-t)H(m)+t\log A+(1-t)\sum_{j=0}^4m_j\log b_j
       -\beta\sum_{i=1}^4 h(t+(1-t)m_i).
```

Here $t$ is the trial mass on the all-ones pattern, with conditional masses $m$ on the rest. Put $u_i=t+(1-t)m_i$. For any interior reference $t^*,m^*$ one has

```math
 \sum_{i=1}^4 d(u_i\Vert u_i^*)\le 4d(t\Vert t^*)+2(1-t)D(m\Vert m^*).
```

Indeed merging the first and $i$th events gives the bound with $\sum_{i=1}^4 d(m_i\Vert m_i^*)$ in place of $2D(m\Vert m^*)$. The second bound is the tangent inequality of $2H(m)-\sum_{i=1}^4h(m_i)$. For concavity, include $i=0$ in the sum and then add back $h(m_0)$. The Hessian condition is $\sum v_i^2/(1-m_i)\le\sum v_i^2/m_i$ for $\sum v_i=0$. If $m_k>1/2$, use $(1-2m_i)/(1-m_i)\ge(2m_k-1)/m_k$ for $i\ne k$ and Cauchy–Schwarz on $\sum_{i\ne k}v_i=-v_k$. Otherwise the comparison is termwise.

Substitute $-h(u_i)=u_i\log u_i^*+(1-u_i)\log(1-u_i^*)+d(u_i\Vert u_i^*)$ and use $2\beta\le1$. With $a=t^*/(1-t^*)>0$ the resulting bound is

```math
\begin{aligned}
 763\Phi&\le tL_A+(1-t)L_B-237h(t),\\
 L_A&=763\log A+250\sum_{i=1}^4\log\frac{a+m_i^*}{a},\\
 L_B&=250\sum_{i=1}^4\log(1-m_i^*)+
 \max\left\{763\log\frac{b_0}{m_0^*},
 \max_{1\le i\le4}\left(763\log\frac{b_i}{m_i^*}
       +250\log\frac{a+m_i^*}{1-m_i^*}\right)\right\}.
\end{aligned}
```

The right side is convex in $t$ for each fixed reference. Checking both endpoints on each subinterval proves (5) on that subinterval. Rational references may differ between subintervals. The [checker](check.cpp) verifies a cover of $[0,1]$ for every pair, including self-pairs. This proves (4) for the rescaled vectors, hence (2) in all remaining ranges by the mean and corner checks. Finally $e\le h(q)$ by Jensen's inequality. Summing (2) proves (1), completing the argument.
