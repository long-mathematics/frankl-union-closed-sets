# Two first-pair laws in the union-closed frequency problem

[Certificate and replay](README.md) · [Single-experiment proof](../proof.md) · [Ongoing research](../../../ongoing.md)

**Research draft for independent review, 12 December 2026.** For every finite union-closed family of distinct finite sets with nonempty union, some point occurs in a fraction of the members strictly greater than
$$
(1-q)\frac{D+\epsilon}{D}
=\frac{20083}{50000}\frac{360941}{360940}
>0.4016611.
$$
Here the parameters are
$$
 q=\frac{29917}{50000},\qquad
 \kappa_0=\frac{191}{250},\qquad \kappa_1=\frac{17}{20},\qquad
 s=\frac{11}{500},\qquad \epsilon=\frac1{200000},
 \qquad D=1+\kappa_0+s(1+\kappa_1)=1.8047 .
$$

The comparison uses two experiments on the **same input law**. One starts from two independent copies. The other starts from a dependent pair of copies with a positive semidefinite joint distribution. At each step we transfer part of the second entropy estimate to the first. This is how we can use independence to control a term in the estimate even when the two rows giving rise to it are dependent.

We use the resampled unions, signals, small-entropy inequalities and common-mask reduction from Mira's [frequency paper](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex), and the [variable-price argument](../proof.md). The positive semidefinite construction is a special case of the [controlled-coupling calculation](../../../../above-two-fifths/kernel_strengthening/latent_pool_coupling.md). Mira's [local obstruction at 0.40162](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/manuscripts/local-resampling-limit.md) assumes an independent first pair. That assumption holds only in the first experiment here. We keep the two posterior repetitions independent given their common record in **each** experiment. This proof does not use the separate [alignment lemma](../alignment.md).

## 1. Coupling the first pair

Use natural logarithms. Let $X$ be a random finite bit vector, viewed as a subset, with probability $q$ of omitting each point. Write $h$ for binary entropy. In a fixed coordinate order, the forecast is the conditional probability of omission in one row given its own past. At a given coordinate let $\mu$ be its distribution and let $e=\int h(x)\,d\mu(x)$. The mean forecast is $q$.

We construct two pairs of first rows, indexed by $b=0,1$. In either pair denote the two forecasts by $x,y$. The bit labels $0,1,2,3$ indicate omission by both rows, by the first alone, by the second alone, and by neither. Given the two histories, use probabilities
$$
 \pi=(g,x-g,y-g,1-x-y+g),\qquad
 g=xy+\rho\,\frac{a(x)a(y)}{d(1-d)},\qquad
 a(x)=\min\{x(1-d),d(1-x)\},\quad d=31/50 .
 \tag{1}
$$
Experiment 0 always takes $\rho=0$. Experiment 1 uses the following rule. Ties can be assigned consistently to either adjacent range, with the corresponding certificate also chosen there.

| Range of $e$ | $\rho$ |
| --- | ---: |
| $[0,0.53]$ | $0$ |
| $[0.53,0.57]$ | $23/200$ |
| $[0.57,0.674]$ | $11/50$ |

The checker bounds $h(q)$ by $0.674$, so Jensen gives coverage. For $0\le\rho\le1$ the increment of $g$ above $xy$ is nonnegative and bounded by both $x(1-y)$ and $(1-x)y$. Each bit has its prescribed marginal given both histories, so both rows have law $X$. The values of $e$ and the forecast distributions in this construction depend only on the single-row law.

At every step the matrix of probabilities of the two histories is positive semidefinite. To see this inductively, write any function of an extended history as
$$
 F(H,B)=u(H)+(B-x)v(H)
$$
where $B$ is the next omission bit in a row of history $H$. For a second history $H'$ with forecast $y$ and next bit $B'$, the expectation of the product of the two copies of $F$ is
$$
 \mathbb E[u(H)u(H')]
 +\frac{\rho}{d(1-d)}\mathbb E[a(x)v(H)a(y)v(H')].
$$
The mixed terms vanish and both displayed expectations are nonnegative by induction, starting with the trivial history. Taking centered functions proves, in particular, that the joint forecast distribution $\nu$ in experiment 1 satisfies
$$
 \mathbb E_\nu f(x)f(y)\ \ge\ \left(\int f\,d\mu\right)^2 .
 \tag{2}
$$
This still holds at steps where $\rho=0$ and earlier steps may have used positive $\rho$.

## 2. Entropy estimates and their transfer

In each experiment take the union $G_b$ of the first pair $P$, add a signal $M$ as in [the four-history construction](../proof.md#2-four-histories), and draw a second pair $P'$ independently from the conditional law given $(G_b,M)$. Let $U_b$ be the union across pairs of the first arms. All four orientations have the same distribution by symmetry under interchanging the rows in either pair. On the diagonal of a forecast grid use the same trial for either order of the actual forecasts. Off the diagonal transpose labels 1 and 2 when swapping the forecasts.

At each coordinate let $F$ be the four histories and $S,S'$ the bit labels of $P,P'$. Let $T$ indicate common omission by the two pairs. Put $p_{jk}=\Pr(T=1\mid F)+\Pr(S=j,S'=k\mid F)$ for $j,k\in\{1,2\}$. With $D_i$ the signal alphabet size at this coordinate, define
$$
 L_b=\tfrac14\sum_{j,k=1}^2\mathbb E h(p_{jk}),\qquad
 R_b=2\mathbb E H(\pi)+2H(M_i\mid P)-\log D_i-H(S,S',M_i\mid F).
$$
The expectation of the joint label entropy $H(\pi)$ is taken under that experiment's first pair. In experiment 1 it need not equal $2e$. The chain rule gives
$$
 H(U_b)+\kappa_b H(G_b)\ge\sum_i(L_{b,i}+\kappa_b R_{b,i}).
 \tag{3}
$$
Indeed, the cross-union history is a function of $F$. Also $H(P,P',M)=2H(P,M)-H(G_b,M)$, and $H(P)=\sum_i\mathbb E H(\pi_i)$. Use independence of the signal symbols given $P$ and $H(M\mid G_b)\le\sum_i\log D_i$, then upper-bound $H(P,P',M)$ by the sum of the conditional entropies of $(S,S',M_i)$ given the four histories.

Write $J_b$ for a local score with $L_b+\kappa_b R_b\ge\mathbb E J_b(x,y)$. Its expectation uses $\mu\otimes\mu$ for $b=0$ and $\nu$ for $b=1$. We will use functions
$$
 C(x,y)=c(x)+c(y)+v(x)v(y)
$$
and certify the two pointwise comparisons
$$
 J_1\ge C,\qquad J_0+sC\ge B.
 \tag{4}
$$
By (2), $\mathbb E_\nu C\ge\mathbb E_{\mu\otimes\mu} C$. Thus it suffices that $\mathbb E_{\mu\otimes\mu}B\ge(D+\epsilon)e$. More generally (4) works with any finite sum of feature products in $C$, or any positive semidefinite kernel there. The certificate uses one feature.

Our aim at each coordinate, including the range below the first numerical interval, is
$$
 L_0+\kappa_0 R_0+s(L_1+\kappa_1 R_1)\ge (D+\epsilon)e.
 \tag{5}
$$

## 3. Very small conditional entropy

For $e\le1/4000$ both increments in (1) vanish and we use constant signals. Write $u_b=\mathbb E_b h(xy)$, $\alpha_b=\kappa_b+3/4$ and
$$
 D_0(x)=2xh(x)-h(x^2),\qquad S_*=\int_{x>0.9}\sqrt{D_0(x)}\,d\mu(x),\qquad
 \eta=\frac{8(1-q)}{3(1+q)\log2}.
$$

From the [single-orientation inequality](../proof.md#from-zero-to-0001) for the independent first pair,
$$
 L_0+\kappa_0 R_0\ge\alpha_0 u_0+\eta S_*^2,\qquad
 u_0\ge 2qe-\left(\int\sqrt{D_0}\,d\mu\right)^2 .
 \tag{6}
$$
The second inequality follows by Cauchy–Schwarz on the power series for the kernel $xh(y)+yh(x)-h(xy)$. For the first we use the estimates of [Mira, lines 385–474](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex#L385-L474) up to the bound on the mean selected feature, before any numerical tangent parameters. They use $4\kappa_0\ge3$.

For the dependent first pair the [disjoint increments inequality](../proof.md#3-small-conditional-entropy) gives $L_1\ge 3H(T\mid F)/4$. The divergence identity there with the actual conditional nonzero-label law as prior gives $R_1\ge2u_1-H(T\mid F)$, as $g=xy$ at this step. These inequalities concern the two histories jointly and do not require their independence. Conditioning gives $H(T\mid F)\le u_1$, and $\kappa_1\ge3/4$. Hence
$$
 L_1+\kappa_1 R_1\ge\alpha_1 u_1,\qquad
 u_1\ge\left(\int\sqrt{h(x^2)}\,d\mu(x)\right)^2 .
 \tag{7}
$$
Indeed $h(xy)\ge\sqrt{h(x^2)h(y^2)}$, after which (2) applies. For the pointwise inequality,
$$
 e^t h(e^{-t})=t+1-\sum_{j\ge1}\frac{e^{-jt}}{j(j+1)}
$$
is positive and concave for $t>0$. Its logarithm is concave. Subtracting $t$ preserves concavity, so the midpoint inequality for $\log h(e^{-t})$ proves the claim. Use continuity at the endpoints.

Here is a way of combining the two squares that is useful when most forecasts are near zero or one. Put
$$
 A=\sqrt{\alpha_0}\int\sqrt{D_0}\,d\mu,\quad
 B_*=\sqrt\eta\, S_*,\quad C_*=\sqrt{s\alpha_1}\int\sqrt{h(x^2)}\,d\mu .
$$
By (6) and (7) the possible loss from $2q\alpha_0 e$ is at most $A^2-B_*^2-C_*^2$. If this is positive, call its square root $z$. Apply Cauchy–Schwarz to $(z,B_*,C_*)$ and $(1,u,v)$ with $u=2.7,v=2.1$. We obtain
$$
 z\le\sqrt{1+u^2+v^2}\,A-uB_*-vC_*=\int f(x)\,d\mu(x)
$$
where
$$
 f(x)=\left(\sqrt{(1+u^2+v^2)\alpha_0}-u\sqrt\eta\,1_{x>0.9}\right)
       \sqrt{D_0(x)}-v\sqrt{s\alpha_1 h(x^2)}.
$$

We claim $f(x)\le5h(x)$. For $x\le0.9$ this follows from $D_0(x)\le h(x)^2$ as in [Mira's kernel estimates](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex#L439-L456), and $\sqrt{(1+u^2+v^2)\alpha_0}<4.39$. At $x=1$ both sides vanish. For $0.9<x<1$ write $r=1-x$, $t=\log(1/r)>2.3$. Directly,
$$
\begin{aligned}
 D_0(x)&=r^2\log r+(1-x^2)\log(1+x)\le(1-x^2)\log2,\\
 h(x)&\ge r(t+0.9),\\
 h(x^2)&\ge(1-x^2)\left(t-\log(1+x)+x^2\right)>(1-x^2)(t+0.1).
\end{aligned}
$$
Here $u\sqrt\eta>2.65$ and $v\sqrt{s\alpha_1/\log 2}>0.472$. Thus
$$
 \frac{f(x)}{h(x)}
 \le\frac{1.18\exp(t/2)}{t+0.9}\left(1.74-0.472\sqrt{t+0.1}\right)_+\le 5.
$$
For $t\ge14$ the positive part is zero. On $i/10\le t\le(i+1)/10$, bound the exponential above by $1.05132^{i+1}$ and replace $t$ by $i/10$ in the other factors. The [rational check](tiny.py) covers $23\le i\le139$, including the constant bounds.

The loss in (6)–(7) is therefore at most $25e^2$. The same check gives
$$
 2q\alpha_0-\frac{25}{4000}-(D+\epsilon)=\frac{20463}{25000000}>0 .
$$
This proves (5) on the first range, including $e=0$.

## 4. The two comparisons on rectangles

For $e\ge1/4000$ the [integer verifier](check.cpp) certifies (4) using the rational [table](weights.txt). We give the details that connect its checks to (5). A rectangle is a product of two adjacent grid intervals. A trial depending on a rectangle is held fixed throughout its closed rectangle, including for the four corner tests. The functions $c,v$ in $C$ are linearly interpolated on the same grid. Thus $C$ is separately affine. Exchanging coordinates of the rectangle exchanges the roles of the two arms. This permits the verifier to use the lower triangle including the diagonal.

### From 1/4000 to 0.366

Use constant signals and the small-entropy trials of the [single-experiment proof, §3](../proof.md#3-small-conditional-entropy). At these coordinates both experiments have $g=xy$. Use a positive prior $\tilde\tau_b$ on the three nonzero labels for each experiment and write $f_b$ for its feature from that section. Set
$$
 J_b=2\kappa_b\left(h(x)+h(y)+\sum_{j=1}^3\pi_j\log\tilde\tau_{b,j}\right)
       +(3/4-\kappa_b)h(xy)+(1-xy)(\lambda f_b-\lambda^2).
 \tag{8}
$$
The disjoint increments and product estimates apply since $4\kappa_b\ge3$. In the Cauchy–Schwarz step, replace $1-q^2$ in the denominator of [equation (3) there](../proof.md#3-small-conditional-entropy) by $\mathbb E_b(1-xy)$. This follows from conditional independence of the posterior repetitions given their common record, with $1-T$ determined by that record. The denominator is positive since $\mathbb E_b xy\le q<1$. Linearizing the square at $\lambda$ gives $L_b+\kappa_b R_b\ge\mathbb E_b J_b$ with (8).

Take $B$ and the piecewise linear $\sigma$ and $V$ from [the small-entropy polynomial](../proof.md#from-0001-to-0366), with new coefficients for each range of the single mean $\int\sigma\,d\mu$. The node checks imply $0\le\sigma(x)\le0.9h(x)+0.1x$, so the 23 ranges through $0.39$ cover this mean. The four endpoint comparisons on each range now use $(D+\epsilon)e$ on the right. The coefficients of the squares of the two means are nonpositive, and the expectation of the two $V$ terms vanishes by independence. This proves the required mean bound.

In $J_0+sC-B$ the node test from that proof bounds the coefficient of $h(x)$ in $B$ above by $\kappa_0+3/4$ for every $y$. Hence the coefficient left over on $h(x)$ is at least $\kappa_0-3/4$. In $J_1-C$ it is $2\kappa_1$. In either case this absorbs the negative multiple of $h(xy)$ by concavity of $h(x)-h(xy)$ in $x$. All other terms are affine in $x$. Interchanging the arms gives the other direction of concavity. Checking the two inequalities at all corners suffices.

### From 0.366 to 0.674

Denote the signal amplitude of the single-experiment proof by a separate variable, independent of the coupling parameter $\rho$ in (1). Use the signals, features and six-pattern norm $N_b$ of [the single-experiment proof, §4](../proof.md#4-medium-and-large-conditional-entropy) separately at $\kappa_0$ and $\kappa_1$. Use the feature in the score test only on the event $T=0$. With a positive four-label vector $z_b$ the score becomes
$$
 J_b=2\kappa_b\left(H(\pi)+\sum_{j=0}^3\pi_j\log z_{b,j}\right).
 \tag{9}
$$
In particular the first entropy in (9) for experiment 1 uses all four entries of (1). The cross-entropy proof in §4 works with this change. The averaged log of the label weights uses the one-pair marginal $\pi$ and the correction $\mathbb E[(1-T)f_b f_b']$ is nonnegative by conditional independence given the common record. No independence between arms of the first pair is used in either fact.

For each entropy interval use the polynomial with corrections $W,V_+,V_-$ from [the medium and large entropy calculation](../proof.md#weights-for-each-pair-of-rectangles) as $B$. The same endpoint and sign checks give $\mathbb E_{\mu\otimes\mu}B\ge(D+\epsilon)e$. The node bound for the coefficient of $h(x)$ in $B$ is $2\kappa_0$, so $J_0+sC-B$ is separately concave. The kink $d=0.62$ in (1) is a node in each grid. On a rectangle the entries of $\pi$ are therefore separately affine in the two forecasts. Concavity of entropy on the simplex gives separate concavity of $J_1-C$ as well.

For a rectangle $I$ and an entropy interval in its block, compute lower bounds $d_{0,I}$ and $d_{1,I}$ on the respective minima of $J_0+sC-B$ and $J_1-C$ over its four corners. Rescale the tabulated trial vector in experiment $b$ by $\exp(-d_{b,I}/(2\kappa_b))$. This subtracts $d_{b,I}$ from the score and establishes both parts of (4) everywhere. To justify the rescaling it suffices to verify
$$
 2\kappa_b\log N_b(z_{b,I},z_{b,I'})\le d_{b,I}+d_{b,I'}
 \tag{10}
$$
on the original vectors for every pair of rectangles in that block. The minimum of the right side over the entropy intervals is taken with the same interval in the two terms. We can select these vectors and the comparison functions using $e$, which is fixed by the input law and the coordinate before any rows are drawn.

For clarity, in the [finite norm test](../proof.md#a-finite-upper-bound-on-the-norm) write $\beta=B_*/A_*$ for the exponent. Use $(A_*,B_*)=(382,125)$ or $(17,5)$. The left side of the scaled log-norm test has multiplier $A_*$ and the right side $2B_*$. The coefficients of the logarithms in the two tangent expressions are respectively $A_*$ and $B_*$ in place of $763$ and $250$. The negative binary entropy term has coefficient $-(4B_*-A_*)$. The conditions $2B_*\le A_*\le4B_*$ ensure the same divergence bound and convexity in the trial mass. With these substitutions the interval verifier proves (10) for both experiments, including self-comparisons.

## 5. The family bound

Now sum (5) using (3) and the single-row entropy chain rule. The result is
$$
 H(U_0)+\kappa_0 H(G_0)+s\big(H(U_1)+\kappa_1 H(G_1)\big)
 \ \ge\ (D+\epsilon)H(X).
$$
Each output is a union of two copies of the input. Their joint laws may differ. The sum of their four coefficients is $D$.

For completeness, adjoin the empty set to the family if necessary. This cannot raise any frequency. Write $N$ for the resulting size, so $N\ge2$. If all frequencies were at most $(1-q)(D+\epsilon)/D$, take a uniform row with probability $r=D/(D+\epsilon)$ and otherwise the empty row. The resulting random set $X_*$ has entropy strictly greater than $r\log N$ by strict concavity, and omission probabilities $q_i\ge q$.

Apply the [common-mask construction](../proof.md#1-the-entropy-statement-and-its-consequence) to $m$ independent copies of $X_*$, with $k$ shared mask entries per point. There are $n$ points. It gives common omission probability $q$, input entropy at least $(1-n(1-q)^k)mH(X_*)$, and a union-closed support of size at most $N^m2^{nk}$. Bound all four output entropies by the logarithm of this size. Divide by $m$ and send $m$ and then $k$ to infinity. This yields $D\log N\ge(D+\epsilon)H(X_*)$, a contradiction.
