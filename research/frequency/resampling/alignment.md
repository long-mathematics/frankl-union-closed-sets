# Aligning two pairs conditional on their common union

[Universal bound](README.md) · [Exact checks for this note](flags.py) · [Research log](../../ongoing.md)

**Research draft.** The independent posterior draws in [Mira's argument](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex) can be replaced by a joint law selected by matrix scaling. The price of the resulting dependence is bounded additively across coordinates. This allows unequal weights on the four cross-unions.

The concrete application concerns the forecasts in Mira's [obstruction for local resampling](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/manuscripts/local-resampling-limit.md). That obstruction uses a conditional omission probability taking values 0 and 0.643. We recover a **strictly positive** contribution for every coordinate with these two forecast values and mean omission at least 0.598, even after charging for the dependence introduced by the coupling. Several such coordinates can be treated at once. The original obstruction assumes independent repetitions given a common record. That result stands.

This is a local statement. A universal frequency guarantee of 0.402 would require corresponding bounds for the other forecast distributions under a single set of entropy weights. We have no such conclusion here.

## 1. A coupling with an additive bound on mutual information

Let $\mu$ be a probability on a finite set $V$, positive on its support. On the support take symmetric positive-entry matrices $K_i$ such that $K_i-\mathbf1\mathbf1^\top$ is positive semidefinite. There exists a symmetric coupling $\gamma$ of $\mu$ with itself such that

```math
 D(\gamma\Vert\mu\otimes\mu)\le \sum_i\mathbb E_\gamma\log K_i(P,Q).
 \tag{1}
```

Indeed, form the entrywise product $K=\prod_i K_i$. Its difference from the all-ones matrix is positive semidefinite by expansion and the Schur product theorem. Minimize
$D(\gamma\Vert\mu\otimes\mu)-\mathbb E_\gamma\log K$
over couplings. Compactness and strict convexity give a unique symmetric optimizer. Its entries are positive since moving from a zero entry toward the product coupling gives an infinite negative one-sided derivative. Lagrange multipliers for the two margins give positive row and column factors. Symmetry makes the factors proportional, so we may write

```math
 \gamma(P,Q)=\mu(P)\mu(Q)a(P)a(Q)K(P,Q).
```

The total mass is at least $(\sum\mu a)^2$, giving $\mathbb E_\mu\log a\le0$. The objective equals twice that last expectation, proving (1). The same argument shows that $\gamma$ is positive semidefinite, so $\mathbb E_\gamma f(P)f(Q)\ge(\mathbb E_\mu f)^2$ by Cauchy–Schwarz against the constant vector. Neither the symbols in a row nor the kernels over coordinates have to be independent.

## 2. The entropy budget

Take $P=(A,B)$ with $A,B$ independent copies of a random set $X$ and $G=A\cup B$. For each value of $G$ apply §1 to the posterior $\mu_G$ of $P$ given $G$, obtaining $P,Q$ with $Q=(C,D)$ and the same union. Each pair separately is still distributed as two independent copies of $X$. Let $\lambda_{st}\ge0$ sum to 1 over $s,t\in\{1,2\}$ and let $U_{st}$ be the union of arm $s$ of $P$ and arm $t$ of $Q$.

Use the [four-history notation](proof.md#2-four-histories) with no auxiliary signals. At each coordinate write $F$ for all the past histories, $S,S'$ for the two current labels and $p_{st}$ for conditional omission by $U_{st}$ given $F$. Let $e$ be the current single-row conditional entropy, averaged over its own history. Use the local quantities

```math
 L=\mathbb E\sum_{st}\lambda_{st}h(p_{st}),\qquad
 R=4e-H(S,S'\mid F)-\mathbb E\log K_i(P,Q).
```

Then for any $\kappa>0$,

```math
 \sum_{st}\lambda_{st}H(U_{st})+\kappa H(G)
       \ \ge\ \sum_i (L_i+\kappa R_i). \tag{2}
```

The union terms follow by conditioning on the larger history. For the second term, use

```math
 H(P,Q)=4H(X)-H(G)-I(P;Q\mid G)
 \ \le\ \sum_i H(S_i,S'_i\mid F_i).
```

Equation (1) bounds the conditional mutual information after averaging over $G$. In particular the cost in (2) is paid just once for the entire coupling.

## 3. A local test

Each kernel below depends only on the forecasts and labels at its coordinate. Use the label order from the universal proof. Given forecast pairs $x,y$ and $x',y'$, assign nonnegative weights $z_j,z'_k$ to labels. They must be positive on possible labels. Put $\beta_{st}=\lambda_{st}/\kappa$. For a possible joint label $(j,k)$ let $b_{st}(j,k)$ be 1 if that cross-union omits the point and 0 otherwise. Require for all $p\in[0,1]^4$ that

```math
 \sum_{(j,k)} z_jz'_k K_i(j,k)
 \prod_{s,t}\big[p_{st}^{b_{st}(j,k)}(1-p_{st})^{1-b_{st}(j,k)}\big]^{\beta_{st}}
 \le 1. \tag{3}
```

The sum is over $(0,0)$ and pairs of nonzero labels. At the actual conditional probabilities, the summands form a subprobability distribution. Cross-entropy against it bounds $H(S,S'\mid F)$ from above. The contribution of the kernel cancels the logarithm in $R$. This yields

```math
 L+\kappa R\ge \mathbb E J,\qquad
 J=2\kappa\left(h(x)+h(y)+\pi(x,y)\cdot\log z(x,y)\right), \tag{4}
```

with zero-mass terms interpreted as zero. This test requires only the two independent-arm marginal laws and the shared union, once the correction in (2) is included.

## 4. A strict gain on the two-forecast obstruction

**Proposition.** Let $a=643/1000$. Select any collection of coordinates for which the single-row omission forecast takes values in $\{0,a\}$ almost surely and has mean $q\ge 598/1000$. Each selected coordinate may have its own $q$. There is one coupling in (2) for which at every selected coordinate

```math
 L+\kappa R>(1+\kappa)e+0.000047,\qquad
 \kappa=77/100,\qquad
 (\lambda_{st})=\tfrac18\begin{pmatrix}3&1\\1&3\end{pmatrix}.
 \tag{5}
```

The remaining coordinates can have arbitrary kernels meeting §1. In particular one may take $K_i=1$ there. If just one coordinate is selected and the others have constant kernel, (5) holds even if its correction $\mathbb E\log K_i$ is replaced by the total conditional mutual information.

To prove this, put $v=a/(1+a)$, $s=0.20080445$, $w=0.45753579$ and $\theta=0.11205137$. In each row of the following table $z_0$ is the weight on common omission. The remaining weights equal $b$ times the probability vector in column four. The letter in column one names a type of ordered forecasts.

| Type | $(x,y)$ | $z_0$ | $(z_1,z_2,z_3)/b$ | $b$ | $(f_1,f_2,f_3)$ | $\sigma$ |
| --- | --- | ---: | --- | ---: | --- | ---: |
| A | $(a,a)$ | 0.99844480 | $(v,v,1-2v)$ | 1.20961216 | $(s,s,-2vs/(1-2v))$ | 0 |
| M | $(a,0)$ | 0 | $(a,0,1-a)$ | 1.12263504 | $(w,0,-aw/(1-a))$ | 1 |
| W | $(0,a)$ | 0 | $(0,a,1-a)$ | 1.12263504 | $(0,w,-aw/(1-a))$ | $-1$ |
| O | $(0,0)$ | 0 | $(0,0,1)$ | 0.82670464 | $(0,0,0)$ | 0 |

On the common omission event use $K_i=1$. Otherwise take

```math
 K_i(j,k)=(1+f_j f'_k)(1+\theta\sigma\sigma').
```

At fixed $G$ the choice between the two formulas is constant. The second formula is the all-ones kernel plus three positive semidefinite rank-at-most-one terms. Its entries are strictly positive. The second factor increases the weight of matching ordered mixed forecasts. The larger entropy coefficients in (5) are on the two unions using matching positions.

Write $J_A,J_M=J_W,J_O$ for the scores in (4). With $g=a^2$ the choice of weights gives

```math
\begin{aligned}
 J_A&=2\kappa[h(g)+g\log z_{0,A}+(1-g)\log b_A],\\
 J_M&=2\kappa\log b_M,\qquad J_O=2\kappa\log b_O.
\end{aligned}
```

The first pair has independent arms. With $p=q/a$, $e=p h(a)$ and

```math
 \mathbb E J-(1+\kappa)e=p^2J_A+2p(1-p)J_M+(1-p)^2J_O-(1+\kappa)p h(a).
```

The checker substitutes lower bounds for the scores and an upper bound for $h(a)$. This gives a quadratic lower bound on $[598/643,1]$ with positive second derivative, positive slope at the left endpoint and value greater than $0.000047$ there. Thus it remains to check (3).

## 5. Verification of all ordered comparisons

Run `python3 -IB flags.py` in this directory. It uses only the standard library. [Expected output](flags.txt)

As in [the norm reduction](proof.md#4-medium-and-large-conditional-entropy), group terms into the all-ones pattern, empty pattern and four singletons with coefficients $A,B,C_i$. Reversing the two forecast pairs transposes the two positions, preserving the weights, so the ten unordered pairs with repetition suffice. The two mixed types are kept distinct.

For completeness let $d=154$ and $b_i=75,25,25,75$ in row-major order so that $\beta_i=b_i/d$. The log-sum argument of the norm reduction is unchanged with $\sum_i\beta_i h(u_i)$ in place of $\beta\sum_i h(u_i)$. The divergence loss is bounded by

```math
 \sum_i b_i d_{\rm bin}(u_i\Vert u_i^*)
 \le 200d_{\rm bin}(t\Vert t^*)+150(1-t)D(m\Vert m^*).
```

This follows by applying the merge inequality separately with weights $b_i$ and then using $2\max b_i=150\le154$. In the notation of that reduction the checker verifies

```math
\begin{aligned}
 d\Phi&\le tL_A+(1-t)L_B-46h(t)\le0,\\
 L_A&=d\log A+\sum_i b_i\log\frac{r+m_i^*}{r},\\
 L_B&=\sum_i b_i\log(1-m_i^*)+
 \max\left\{d\log\frac{B}{m_0^*},
 \max_i\left(d\log\frac{C_i}{m_i^*}
    +b_i\log\frac{r+m_i^*}{1-m_i^*}\right)\right\},
\end{aligned}
```

with reference odds $r=t^*/(1-t^*)$. Convexity gives a test at the endpoints for each trial interval. Only AA has $A>0$, and there all four singleton coefficients are positive. If $A=0$ set $t=t^*=0$, omit $L_A$ and set $r=0$ in $L_B$. Zero singleton coefficients then force zero singleton mass and zero corresponding omission probability at a maximum. They are removed before the calculation. If no singleton remains, $B\le1$ suffices.

All displayed decimal parameters are exact rationals. Logarithms on $[1,2]$ use 18 terms of the series for $2\operatorname{atanh}((x-1)/(x+1))$, rounded down in units of $10^{-14}$. The sum of the rounding errors is at most 18 units and the remainder is less than one unit, by $2(1/3)^{37}/(37(1-1/9))<10^{-14}$. The trial probabilities are suggested by numerical iteration and then checked as rationals. The verifier accepts all ten comparisons, proving (3) and hence (5).

The product construction in §1 gives a single posterior coupling for all selected coordinates. It allows the conditional law of an entire row to impose dependencies between its coordinates.
