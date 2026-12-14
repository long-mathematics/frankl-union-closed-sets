# Simultaneous frequencies above half under one high-entropy law

[Random traces](README.md) · [Descent lemma](../) · [Earlier reweighting theorem](../../../../research/weighted-projections-20261213/infimum-revised.txt) · [Research log](../../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** Let $F$ be a finite union-closed family with nonempty union, $m=|F|$, $L=\ln m$, $U$ uniform on $F$, $p_i=\Pr_U(i\in X)$ and $p=\max_i p_i$. Write $c$ for the infimum of $p$ over such families, and let $0<b\le c$. Put
$$
 T=\{i:(3-\sqrt5)/2\le p_i\le1/2\},\quad
 d_i=1/2-p_i,\quad r_i=1-4d_i/3,\quad
 \Delta=(p-b)L/b .
$$

**Theorem.** There is a probability law $\nu$ on $F$, weakly increasing under inclusion, such that
$$
 \boxed{\displaystyle
 H(\nu)\ge L-2\Delta,\qquad
 \Pr_\nu(i\in X)\ge \frac12+\frac{d_i^2}{4r_i}\quad(i\in T).}        \tag{1}
$$
In particular if $c<1/2$ and $p\to c$ along a sequence with $m\to\infty$, take $b=c$. We get a **single law per family** with entropy $L-o(L)$ and frequencies strictly above half by a common positive margin throughout $T$ for all sufficiently large families.

This strengthens the shift in [Theorem 2 of the revised note](../../../../research/weighted-projections-20261213/infimum-revised.txt), which raises frequencies near $c$ by a smaller amount. Here we control relative entropy. The earlier note also gives a pointwise density bound. The new law need not be uniform on a subfamily. Frankl's conjecture for the original uniform law remains open.

The proof gives a more general comparison for all points in §2. With the two-draw inequality from labelled resampling it has a sharper form in §4.

## 1. A row drawn from the union fibre

Take a probability vector $\rho$ on the ground $\bigcup F$. Fix $a\ge0$, let $k$ equal $\lfloor a\rfloor$ plus an independent Bernoulli variable of mean $a-\lfloor a\rfloor$ and then draw a tuple $I$ of $k$ independent points from $\rho$. Include the length in the tuple. Given $I$, let $P_I$ be the law of the trace of a uniform row and $Q_{s,I}$ the law of the trace of the union of $s$ iid uniform rows. Use natural logs and set
$$
 \Lambda_s=\mathbb E_I[H(Q_{s,I})-H(P_I)+D_{\rm KL}(Q_{s,I}\Vert P_I)] .
$$
The [trace construction](README.md#1-weights-and-the-gap-for-a-trace) gives
$$
                         \inf_{s\ge2}\Lambda_s\le\Delta.              \tag{2}
$$
In detail the single-draw mean log size is $M=L-\mathbb E H(P_I)$, and the $s$-draw mean is at most $M-\Lambda_s$. If the infimum is positive, then $M>0$ and the [descent lemma](../#1-turning-a-gap-for-independent-draws-into-a-finite-family), with separate copies for the tuple choices, gives $p\ge b(1+\inf_s\Lambda_s/M)$. Use $M\le L$. A nonpositive infimum satisfies (2) directly.

For a fixed $s$, sample the union trace given $I$ and then draw a row $Z$ uniformly from the fibre of that trace in $F$. Write $\mu_s$ for its unconditional law, $u_{s,i}=\mu_s\{i\in Z\}$, $z_{s,i}=1-(1-p_i)^s$, and $D_2$ for binary relative entropy. The following bound retains both the cost of changing the row law and the information that the row reveals about the sampled indices.
$$
 \mathbb E_I D_{\rm KL}(Q_{s,I}\Vert P_I)
   \ge D_{\rm KL}(\mu_s\Vert U)
       +a\sum_i\rho_i D_2(z_{s,i}\Vert u_{s,i}).                     \tag{3}
$$
Indeed the left side equals $D_{\rm KL}(\mathcal L(I,Z)\Vert\mathcal L(I)\otimes U)$ because the conditional law within each fibre is unchanged. The chain rule gives $D_{\rm KL}(\mu_s\Vert U)+I(I;Z)$, with the last term denoting mutual information. For fixed length, independence of positions and subadditivity of conditional entropy give $I(I;Z)\ge\sum_j I(I_j;Z)$. For each $I_j=i$ apply data processing to the indicator of $i\in Z$. Its conditional probability is $z_{s,i}$, since this bit agrees with the union, and its unconditional probability is $u_{s,i}$. For the randomized length, code the optional last position by a separate null value when absent. The positions including this last symbol are independent. Its mutual information bound is multiplied by the probability that the position is present, dropping the nonnegative term from the null value. This proves (3) without any restriction on the nonnegative real value of $a$.

As in [§2](README.md#2-limiting-the-tilt), the [sharp additive product inequality](../../../../research/weighted-projections-20261213/audit.txt) applied to each conditional omission forecast gives
$$
 \mathbb E_I[H(Q_{s,I})-H(P_I)]
       \ge a\sum_i\rho_i \min\{h(z_{s,i})-h(p_i),0\}.               \tag{4}
$$
Use this conditionally on each fixed tuple. The forecasts of omission across rows are iid with mean $1-p_i$ before observing any of their histories at that step. Conditioning the union bit on all these histories gives a lower bound for its entropy given just the preceding union bits. Repeated positions are allowed.

## 2. A simultaneous comparison at all points

Write $u_i=\Pr_\mu(i\in X)$ for the marginals of any row law $\mu$, and
$$
 f_i(s,\mu)=D_2(z_{s,i}\Vert u_i)+\min\{h(z_{s,i})-h(p_i),0\}.
$$
Include $s=\infty$ with $z_{\infty,i}=1$ on the ground. There exists a finite mixture of pairs $(s,\mu)$ satisfying
$$
       \mathbb E D_{\rm KL}(\mu\Vert U)\le\Delta,\qquad
       \mathbb E f_i(s,\mu)\le0\quad\text{for every point }i.         \tag{5}
$$
The mixture and each of its row laws can depend on the family.

Indeed, for any nonnegative vector $\lambda$ choose $a=\sum_i\lambda_i$ and $\rho_i=\lambda_i/a$ if $a>0$. At $a=0$ take any $\rho$. Equations (2)–(4) imply
$$
      \inf_{s,\mu}\left(D_{\rm KL}(\mu\Vert U)
              +\sum_i\lambda_i f_i(s,\mu)\right)\le\Delta .          \tag{6}
$$
One can restrict to finite payoff vectors. If necessary mix an arbitrarily small amount of $U$ into a witness to make all divergences finite, preserving the limit on every term of positive weight. The union orders can vary with $\lambda$.

Here are details of separation at the boundary. Take the convex hull of the finite payoff vectors $(D_{\rm KL}(\mu\Vert U),(f_i(s,\mu))_i)$ and add the nonnegative orthant. This convex set is closed. Indeed along a convergent sequence use Carathéodory's theorem with at most $|\bigcup F|+2$ vectors per convex combination. Pass to a subsequence on which weights, orders in $\{2,3,\ldots,\infty\}$ and laws converge. Each component has a uniform lower bound. Dropping zero limiting weights and using lower semicontinuity of relative entropy, the resulting combination is coordinatewise at most the limit. Every retained vector is finite since it has positive limiting weight. The orthant absorbs any difference.

If $(\Delta,0,\ldots,0)$ were outside this set, strict separation would give a nonnegative linear functional with strictly smaller value there than its infimum on the set. Its first coefficient can be taken positive by a small increase, since the first component is nonnegative. Normalizing that coefficient to one contradicts (6). This proves (5).

## 3. One slope factor for each union order

For $a\in[(3-\sqrt5)/2,1/2]$ put $d=1/2-a$, $r=1-4d/3$, $z=1-(1-a)^s$, and $\alpha_s=2(1-2^{1-s})$. Then for every $s\ge2$ and $0\le u\le1$,
$$
 D_2(z\Vert u)+h(z)-h(a)
       \ \ge\ d^2/2+\alpha_s r(1/2-u).                              \tag{7}
$$
The factorization of the slope is important. Its dependence on the point and on the union order separates.

To prove (7), assume $0<u<1$ and put $y=2u-1$, $q=1-a$. The left side is
$$
 \ln2-h(a)-z\ln(1+y)-(1-z)\ln(1-y).
$$
The first two terms give at least $2d^2$ by the second derivative of entropy. The two logarithms together contribute $(1-2z)y$ plus a remainder. For $y\le0$ the remainder is at least $y^2/2$, since $z\ge1/2$ and the second derivative is at least one there. For $y\ge0$ the remainder is at least $3y^2/10$. Indeed $y-\ln(1+y)\ge (1-\ln2)y^2$ by integrating $t/(1+t)$ and scaling to $[0,1]$, while $-y-\ln(1-y)\ge y^2/2$.

After subtracting the proposed linear term the coefficient of $y$ is
$$
 B=2(q^s-2^{-s})-\tfrac43 d(1-2^{1-s}).
$$
We have $-4d/3\le B\le8d/5$. For the upper bound use $q^s-2^{-s}\le q^2-1/4=d+d^2$, obtained by integrating $s t^{s-1}\le2t$ on $[1/2,q]$. This last comparison holds by successive ratios since $q<2/3$. Use $d<1/8$ and $1-2^{1-s}\ge1/2$.

For $y\le0$ the possible loss after adding the quadratic remainder is at most $(8d/5)^2/2$. For $y\ge0$ it is at most $(4d/3)^2/(4\cdot3/10)$. Both are at most $3d^2/2$. This proves (7), including the endpoints by limits.

Use (7) in (5) for each $i\in T$, where $h(z_{s,i})\le h(p_i)$. The bound also holds for infinite order by a limit, or directly with $z=1$ and $\alpha_\infty=2$. Put
$$
       \nu=\frac{\mathbb E[\alpha_s\mu]}{\mathbb E\alpha_s}.
$$
Then $1\le\alpha_s\le2$ yields $\nu_i\ge1/2+d_i^2/(2r_i\mathbb E\alpha_s)$. Convexity gives
$$
 D_{\rm KL}(\nu\Vert U)\le
   \frac{\mathbb E[\alpha_s D_{\rm KL}(\mu\Vert U)]}{\mathbb E\alpha_s}
   \le 2\Delta .
$$
Finally whenever two comparable rows have larger mass on the smaller row, swap their masses. This preserves entropy and can only increase point probabilities. The process terminates since the expected row size strictly increases among finitely many assignments. This proves (1).

## 4. When two draws suffice

Use $b=43495283/108247250$ from [labelled resampling](../../../../research/frequency/resampling/mixture/predictable/), subject to review of that proof. Then there exists one law $\mu$ on $F$ with
$$
 \boxed{\displaystyle
 D_{\rm KL}(\mu\Vert U)\le\Delta,\qquad
 D_2(1-(1-p_i)^2\Vert u_i)
       \le [h(p_i)-h((1-p_i)^2)]_+\quad\text{for every }i.}         \tag{8}
$$
In particular $u_i=2p_i-p_i^2$ simultaneously on all points of frequency at most $(3-\sqrt5)/2$. For $(3-\sqrt5)/2\le p_i<1/2$, (8) forces $u_i>1/2$. Indeed $z_{2,i}>1/2$ and the cross entropy at any $u_i\le1/2$ is at least $\ln2>h(p_i)$. These exact constraints concern the law before any swaps.

To prove (8), use [the trace inequality (3)](../../../../research/frequency/resampling/mixture/predictable/labels.md#3-a-family-and-its-traces) to get $\Lambda_2\le\Delta$ directly. It holds at each fixed tuple with positive residual entropy. If the trace determines the whole row then its law is uniform on its support, so its contribution to $\Lambda_2$ is zero. Repeat (6) and separation with only $s=2$. By convexity of all the payoffs in $\mu$, the barycentre of the resulting mixture satisfies every constraint. This proves (8). The two-draw claim uses the specific certified baseline. Substituting the unknown $c$ into (8) would require another argument.

### A prescribed trace

In fact let $P$ be the uniform row law and $Q$ the law of its independent two-row union. For any coordinate set $R$, a law $\mu$ can be chosen satisfying
$$
\begin{aligned}
 \mu_R&=Q_R,\qquad D_{\rm KL}(\mu\Vert U)\le
                \Delta+H(P_R)-H(Q_R),\\
 D_{\rm KL}(Q_{R\cup\{i\}}\Vert\mu_{R\cup\{i\}})
   &\le [h(p_i)-h((1-p_i)^2)]_+\qquad(\text{all }i).
\end{aligned}                                                       \tag{9}
$$
Include $R$ before the sampled tuple in every trace. In (3) the lifted row always has marginal $Q_R$. For a sampled position $i$, apply data processing to the entire restriction to $R\cup\{i\}$, whose law conditional on sampling $i$ there is $Q_{R\cup\{i\}}$. In (4) add the initial difference $H(Q_R)-H(P_R)$, then condition each subsequent union bit on the full preceding input histories as before. Separation works on the compact simplex section with marginal $Q_R$, using $Q$ itself to regularize any infinite divergences of weight zero. This gives (9).

Taking $R$ to be **all** points of frequency at most $(3-\sqrt5)/2$ gives $H(Q_R)\ge H(P_R)$ by (4) applied to that deterministic list. Thus the law in (8) can even agree with the union on this whole projection. The remaining divergences in (9) are averages of conditional binary divergences given the same trace. This retains dependence on all the prescribed bits.
