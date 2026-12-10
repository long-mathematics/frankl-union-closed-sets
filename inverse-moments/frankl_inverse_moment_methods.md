# Toward a union-closed frequency bound above 0.4

## Inverse structure, moment-controlled couplings, and adaptive entropy balancing

Research note — 4 December 2026.

**Status.** This note proves several auxiliary results that make the proposed research program more concrete. It does **not** prove a universal frequency bound above $`0.4`$, including the working target $`0.4001`$. The structural inverse theorem needed to reach that target remains open in this analysis. The probability, transport, spectral, and optimization tools used below include classical machinery; no literature-priority claim is made for them.

The most promising synthesis is to classify configurations where full-law entropy gains are small, prove expansion on the resulting structured models, and transfer that expansion to the original uniform family. The recent Littlewood work suggests the inverse-and-stability architecture. The recent Cohen–Lenstra work suggests keeping simultaneous presentations and signed contributions intact while controlling moments and exceptional classes. The connection with tensor methods is through positive, globally consistent coupling matrices and their information cost.

All logarithms are natural. Write $`h(p)=-p\log p-(1-p)\log(1-p)`$, and use the convention $`0\log0=0`$.

## 1. Sources and the precise mechanisms being adapted

The primary sources inspected are:

1. Carlo Pagano, [The average 5-torsion in class groups of imaginary quadratic fields](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/average_5_torsion.pdf), dated 3 December 2026. Sections 1.1–1.2 organize simultaneous presentations of a class and its square using cubic relations. Theorem C.31 gives a normalized theta-fiber mean-square bound; Proposition C.34 separately establishes mean-zero cancellation and uses the moment bound to control exceptional moduli.
2. Carlo Pagano, [The second moment of 3-torsion in class groups of imaginary quadratic fields](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/second_moment_3_torsion.pdf), dated 3 December 2026. Section 1.2 separates dependent contributions before presenting a rank-two configuration simultaneously. Lemma 2.5 supplies a moment estimate uniform under the relevant twists.
3. Abdulaziz E. Alsalem, [A Proof of the Inverse and Strong Littlewood Conjectures](https://arxiv.org/pdf/2612.03970), arXiv:2612.03970v1, submitted 2 December 2026. A logarithmic-scale quantity, localized estimates, finite differences, and integrality lead to an inverse theorem with a power-size exceptional set; the sharp result then uses stability and analysis of structured defects.

These are specific methodological comparisons. We do not import arithmetic equidistribution estimates into the union problem. We have not established a Fourier-norm hypothesis to which the Littlewood theorem could be applied, and ordinary arithmetic progressions do not automatically respect union. This note is not an independent verification of those entire preprints.

## 2. The objective and the contradiction we need

Let $`P`$ be a probability law on a finite family of sets, and let $`\Pi(P,P)`$ denote the joint laws with both marginals equal to $`P`$. Put $`T(A,B)=A\cup B`$, and define

```math
\Phi_{\lambda,P}(\pi)
=H(T_*\pi)-\lambda D(\pi\Vert P^2),
\qquad
\Psi_\lambda(P)
=\max_{\pi\in\Pi(P,P)}\Phi_{\lambda,P}(\pi)-H(P).
\tag{2.1}
```

For an exact self-coupling, $`D(\pi\Vert P^2)=I_\pi(A;B)`$. We use $`\lambda=1/10`$ for the concrete computations, although most statements hold for every $`\lambda\ge0`$.

If $`P=U_{\mathcal F}`$ is uniform on a union-closed family of size $`N`$, then every union is still in $`\mathcal F`$. Consequently

```math
H(A\cup B)\le\log N,
\qquad
\boxed{\Psi_\lambda(U_{\mathcal F})\le0.}
\tag{2.2}
```

Thus a sufficient route to the desired frequency result is to prove that every hypothetical nontrivial uniform union-closed family with

```math
\max_i\Pr(i\in A)\le0.4001
\tag{2.3}
```

has $`\Psi_{1/10}(U_{\mathcal F})>0`$. A stronger quantitative target is a positive multiple of $`\log N`$. Establishing such a lower bound, not merely optimizing a scalar coupling, is the missing global step.

## 3. Four simultaneous unions give the correct interaction energy

Let $`P`$ have full support, start with independent parents, and write

```math
\nu_0=T_*(P^2),\qquad
u(a,b)=-\log\nu_0(a\cup b).
```

Subtract both parent effects:

```math
g(a,b)
=u(a,b)-\mathbb E[u\mid A=a]-\mathbb E[u\mid B=b]+\mathbb Eu.
\tag{3.1}
```

Then

```math
\mathbb E[g\mid A]=\mathbb E[g\mid B]=0,
\qquad
\mathbb E[gu]=\mathbb E g^2=:\sigma^2.
\tag{3.2}
```

For independent $`A,A',B,B'\sim P`$, define the rectangle difference

```math
\Delta u=u(A,B)+u(A',B')-u(A,B')-u(A',B).
```

Centering cancels out of this difference. The four remaining centered terms are pairwise orthogonal, giving the exact identity

```math
\boxed{\sigma^2=\tfrac14\mathbb E(\Delta u)^2.}
\tag{3.3}
```

For uniform parents on $`N`$ sets, let

```math
m_C=\#\{(a,b)\in\mathcal F^2:a\cup b=C\}.
```

Since $`\nu_0(C)=m_C/N^2`$, equation (3.3) becomes

```math
\boxed{
\sigma^2=\frac1{4N^4}
\sum_{a,a',b,b'}
\left[
\log\frac{m_{a\cup b'}m_{a'\cup b}}
{m_{a\cup b}m_{a'\cup b'}}
\right]^2.}
\tag{3.4}
```

This retains four union fibers sharing the same two pairs of parent labels. Separate moment bounds on unrelated pair laws would not preserve this identity.

### A rigorous entropy gain from the interaction

Whenever $`1+\varepsilon g\ge0`$ entrywise, set

```math
\pi_\varepsilon(a,b)=P(a)P(b)[1+\varepsilon g(a,b)].
\tag{3.5}
```

The marginals remain exactly $`P`$. The entropy change-of-reference identity gives

```math
H(T_*\pi_\varepsilon)-H(\nu_0)
=\varepsilon\sigma^2-D(T_*\pi_\varepsilon\Vert\nu_0).
```

Data processing and $`D\le\chi^2`$ imply

```math
D(T_*\pi_\varepsilon\Vert\nu_0)
\le D(\pi_\varepsilon\Vert P^2)
\le\varepsilon^2\sigma^2.
```

Therefore

```math
\boxed{
\Phi_{\lambda,P}(\pi_\varepsilon)
\ge H(\nu_0)+[\varepsilon-(1+\lambda)\varepsilon^2]\sigma^2.}
\tag{3.6}
```

For any other balanced kernel $`K`$, the corresponding bound is

```math
\Phi_{\lambda,P}(P^2(1+\varepsilon K))
\ge H(\nu_0)+\varepsilon\mathbb E[Ku]
-(1+\lambda)\varepsilon^2\mathbb E K^2.
\tag{3.7}
```

Equation (3.7) distinguishes two requirements: a controlled second moment and a positive signed correlation with union surprisal. The former does not imply the latter.

### Spectral information supplied by union closure

View $`g`$ as the kernel of a self-adjoint operator $`G`$ on $`L^2(P)`$. Its positive spectral part $`G_+`$, with kernel $`g_+`$, is also balanced. It satisfies

```math
\mathbb E[g_+u]=\|G_+\|_{\rm HS}^2=\mathbb E g_+^2.
```

Thus (3.6) also holds with $`g_+`$. This produces nonnegative covariance when the resulting density is nonnegative; an upper covariance parameter $`\rho`$ additionally requires $`\varepsilon\|G_+\|_{\rm op}\le\rho`$.

There is an exact trace identity for a uniform union-closed input:

```math
\boxed{
\mathop{\mathrm{tr}}\nolimits G
=D(U_{\mathcal F}\Vert\nu_0)
+D(\nu_0\Vert U_{\mathcal F}).}
\tag{3.8}
```

Indeed, the trace is
$`\mathbb E_{A\sim U_{\mathcal F}}[-\log\nu_0(A)]-H(\nu_0)`$.
Uniformity turns the two resulting terms into the two divergences.
For $`N>1`$ it is strictly positive: equality $`\nu_0=U_{\mathcal F}`$ would force every coordinate frequency to satisfy $`2p-p^2=p`$, hence to be $`0`$ or $`1`$, making the family a singleton.

If the right side is $`J`$ and $`r_+=\mathop{\mathrm{rank}}\nolimits G_+`$, then

```math
\|G_+\|_{\rm HS}^2\ge J^2/r_+\ge J^2/(N-1).
\tag{3.9}
```

This identifies actual positive spectral mass. Its rank dependence and the entrywise positivity constraint still prevent a universal extensive gain.

For example, on the full $`n`$-cube,

```math
g(A,B)=\frac{\log3}{4}\sum_{i=1}^n
(-1)^{A_i}(-1)^{B_i}.
```

It has $`n`$ equal positive eigenvalues, but its minimum entry is
$`-n\log3/4`$. A single linear perturbation therefore requires
$`\varepsilon\le4/(n\log3)`$, and its entropy improvement is at most
$`\log3/4`$, even though the independent entropy deficit is proportional
to $`n`$. This example has marginal $`1/2`$; it exhibits a limitation of
the linear update, not a counterexample at the desired frequency.

## 4. Adaptive balancing avoids the single-step positivity bottleneck

Fix $`\lambda>0`$. Starting from $`\pi_0=P^2`$, let $`\nu_t=T_*\pi_t`$, and define $`\pi_{t+1}`$ as the exact row and column scaling to marginals $`P`$ of the positive matrix

```math
\boxed{
K_t(a,b)=
\left[
\frac{\pi_t(a,b)[P(a)P(b)]^\lambda}
{\nu_t(a\cup b)}
\right]^{1/(1+\lambda)}.}
\tag{4.1}
```

The unique scaling exists because the matrix and desired marginals are strictly positive. Equivalently, it maximizes

```math
Q_t(q)=
\mathbb E_q[-\log\nu_t(T(A,B))]
-D(q\Vert\pi_t)-\lambda D(q\Vert P^2)
\tag{4.2}
```

over exact self-couplings. This is relative-entropy mirror ascent specialized to the union map.

The lower bound $`Q_t(q)\le\Phi_{\lambda,P}(q)`$ follows from

```math
\Phi_{\lambda,P}(q)-Q_t(q)
=D(q\Vert\pi_t)-D(T_*q\Vert\nu_t)\ge0.
```

It is an equality at $`q=\pi_t`$. Optimality of the scaling yields the exact improvement identity

```math
\begin{aligned}
\Phi_{\lambda,P}(\pi_{t+1})-\Phi_{\lambda,P}(\pi_t)
={}&(1+\lambda)D(\pi_t\Vert\pi_{t+1})\\[0pt]
&+D(\pi_{t+1}\Vert\pi_t)-D(\nu_{t+1}\Vert\nu_t).
\end{aligned}
\tag{4.3}
```

Both the first term and the difference on the second line are nonnegative. The actual objective, including its information penalty, increases.

### Quantitative convergence

The maximizer $`\pi_*`$ is unique and positive. For $`f=-\Phi_{\lambda,P}`$, the exact Bregman divergence is

```math
D_f(q,p)=D(T_*q\Vert T_*p)+\lambda D(q\Vert p).
\tag{4.4}
```

It lies between $`\lambda D(q\Vert p)`$ and $`(1+\lambda)D(q\Vert p)`$. Combining these inequalities with the KL three-point identity for the update proves

```math
\Phi_{\lambda,P}(\pi_*)-\Phi_{\lambda,P}(\pi_{t+1})
+(1+\lambda)D(\pi_*\Vert\pi_{t+1})
\le D(\pi_*\Vert\pi_t).
\tag{4.5}
```

Since $`D(\pi_*\Vert P^2)=I_{\pi_*}(A;B)\le H(P)`$,

```math
\boxed{
0\le\Phi_{\lambda,P}(\pi_*)-\Phi_{\lambda,P}(\pi_t)
\le(1+\lambda)^{-(t-1)}H(P),\qquad t\ge1.}
\tag{4.6}
```

Thus normalized additive error $`\eta`$ takes
$`O_\lambda(\log(1/\eta))`$ exact balancing updates, independent of the number of input states. This is an iteration bound, not a dimension-independent running-time bound: a full coupling matrix has $`N^2`$ entries, and every scaling must be computed or certified.

The construction preserves exact marginals and positivity. It does not generally preserve complete positivity or a prescribed covariance bound.

### The finite-difference equation to investigate

For any positive matrix $`W`$, write

```math
\Delta\log W=
\log\frac{W(a,b)W(a',b')}{W(a,b')W(a',b)}.
```

Row and column factors cancel from this difference. Equation (4.1) gives

```math
(1+\lambda)\Delta\log\pi_{t+1}
=\Delta\log\pi_t-\Delta\log(\nu_t\circ T).
\tag{4.7}
```

At the optimum,

```math
\boxed{\lambda\Delta\log\pi_*=-\Delta\log(\nu_*\circ T).}
\tag{4.8}
```

This exact equation is a more concrete starting point for an inverse theorem than an unspecified analogy with Fourier analysis. The missing question is what low entropy gain, this equation, uniform support, and low coordinate frequencies force about the family.

### An exact witness at $`p=0.4001`$

Take $`P=(5999,4001)/10000`$ and $`\lambda=1/10`$. Approximate gains
$`\Phi_{\lambda,P}(\pi_t)-H(P)`$ are:

| Number of updates | Gain in nats |
|---:|---:|
| 0 | $`-0.019703067084`$ |
| 1 | $`-0.005030221800`$ |
| 2 | $`+0.001798255557`$ |
| 5 | $`+0.007319952550`$ |
| 20 | $`+0.008099635084`$ |

These iterates are numerical diagnostics. Independently, the rational coupling

```math
\pi=\frac1{10000}
\begin{pmatrix}4106&1893\\1893&2108\end{pmatrix}
\tag{4.9}
```

has exactly the desired marginals. Rational logarithm bounds certify

```math
0.00179<
h(5894/10000)-\tfrac1{10}D(\pi\Vert P^2)-h(4001/10000)
<0.00180.
\tag{4.10}
```

It is a rational rounding of the second iterate. The first frozen-reference update fails even at this scalar benchmark; adaptation repairs that deficiency. This is a **biased Bernoulli source**, not a uniform union-closed family with maximum frequency $`0.4001`$.

## 5. Second moments can be converted into exact positive marginal repair

Let $`P`$ be a desired parent law and let $`\pi`$ be a nonnegative symmetric proposal with marginal $`r`$. Set

```math
f_a=\min(1,P_a/r_a),\qquad Q=D_f\pi D_f,
```

where a zero row uses $`f_a=1`$. Define

```math
d=P-Q\mathbf1,\qquad \beta=\sum_a d_a.
```

Then $`d\ge0`$, and for $`\beta>0`$ the matrix

```math
\boxed{\widehat\pi=Q+dd^{\mathsf T}/\beta}
\tag{5.1}
```

has both marginals exactly $`P`$. If $`\beta=0`$, no fill is needed. Moreover,

```math
\beta\le2\mathop{\mathrm{TV}}\nolimits(r,P)\le\sqrt{\chi^2(r\Vert P)},
\qquad
\mathop{\mathrm{TV}}\nolimits(\widehat\pi,\pi)\le\beta.
\tag{5.2}
```

Diagonal congruence and the nonnegative rank-one fill preserve PSD and complete positivity when present. The matrix rank increases by at most one. Complete positivity here means a sum of $`vv^{\mathsf T}`$ with $`v\ge0`$, equivalently a common-latent mixture of iid parent laws.

For a raw nonnegative kernel $`W`$, let $`z=\mathbb E_{P^2}W`$ and $`R(a)=\mathbb E_{B\sim P}W(a,B)`$. After normalizing to $`\pi=P^2W/z`$, its marginal defect is exactly

```math
\chi^2(r\Vert P)=\frac{\mathbb E_P R(A)^2}{z^2}-1.
\tag{5.3}
```

Thus the relevant first and second row moments control how much repair is required, without demanding pointwise regularity.

### The correct information accounting

Before repairing marginals, use the fixed-reference score

```math
J_{\lambda,P}(\pi)
=H(T_*\pi)-\lambda D(\pi\Vert P^2)-H(P).
\tag{5.4}
```

It is essential that

```math
D(\pi\Vert P^2)=I_\pi(A;B)+2D(r\Vert P)
```

for a symmetric proposal. Substituting its own mutual information alone would omit the marginal error.

If $`L`$ bounds the output alphabet, including any new unions introduced by the repair, then

```math
\boxed{
\Psi_\lambda(P)\ge J_{\lambda,P}(\pi)
-\beta\log L-(1+\lambda)h(\beta)
-2\lambda\beta\log(1/\beta).}
\tag{5.5}
```

To prove this, write both laws as a common retained component of mass $`1-\beta`$ plus a component of mass $`\beta`$. The output entropy loses at most $`\beta\log L+h(\beta)`$. For the KL term, the normalized residual product has each marginal density at most $`1/\beta`$ relative to $`P`$, so its divergence is at most $`2\log(1/\beta)`$. The mixture entropy identity adds at most $`h(\beta)`$.

For a union-closed support of size $`N`$, take $`L=N`$; for an arbitrary support, only $`L\le N^2`$ is automatic. On an actually union-closed support even the proposal score in (5.4) is nonpositive. The role of this theorem is to make constructions assembled from models valid and quantitatively stable, not to create an entropy contradiction merely by balancing them.

Two restrictions matter. Small row moment defects do not guarantee a feasible coupling on the proposal's original edge support; the fill can add pairs. Also, this repair can change the maximal-correlation parameter substantially, despite small total variation. These limitations have explicit examples in the companion note.

## 6. A positive low-rank coupling has a logarithmic information cost

For every nonnegative joint probability matrix $`\tau`$ of ordinary matrix rank $`k`$,

```math
\boxed{I_\tau(A;B)\le\log k.}
\tag{6.1}
```

Remove zero marginal states and write its marginals as $`r,s`$. The normalized matrix

```math
B_{ab}=\tau_{ab}/\sqrt{r_as_b}
```

represents conditional expectation and has operator norm at most one. Its rank is $`k`$, so

```math
\sum_{a,b}\frac{\tau_{ab}^2}{r_as_b}
=\|B\|_F^2\le k.
```

Jensen's inequality under $`\tau`$ now gives (6.1).

Combining this with the repair gives

```math
\Psi_\lambda(P)\ge
H(T_*\pi)-H(P)-\lambda\log(k+1)-\beta\log L-h(\beta).
\tag{6.2}
```

This supplies a precise role for low rank in the tensor-inspired program: a **positive pair-probability matrix** of low rank pays little mutual information. It does not interpret a signed tensor decomposition as a probability mixture, and it says nothing about whether that low-rank matrix aligns favorably with union.

For example, on the uniform two-coordinate cube, let
$`v(A)=(-1)^{|A|}`$ and
$`\pi_\varepsilon=P^2[1+\varepsilon v(A)v(B)]`$, $`0<\varepsilon<1`$.
This has rank two, exact marginals, a common-latent iid representation,
and bounded second moment. Nevertheless,
$`\mathbb E[v(A)v(B)u(A,B)]=0`$, so exactly

```math
\Phi_{\lambda,P}(\pi_\varepsilon)-\Phi_{\lambda,P}(P^2)
=-D(T_*\pi_\varepsilon\Vert\nu_0)
-\lambda D(\pi_\varepsilon\Vert P^2)<0.
\tag{6.3}
```

The sign of the union-fiber interaction is indispensable.

## 7. Uniformity supplies a discrete rigidity constraint

Let $`X`$ be uniform on any Boolean family. For every coordinate,

```math
R_i=\Pr(X_i=1\mid X_{-i})\in\{0,\tfrac12,1\}.
\tag{7.1}
```

There are only one or two possible words once all other coordinates are fixed, and those words have equal weight. If $`p_i=\Pr(X_i=1)\le1/2`$, then

```math
\boxed{I(X_i;X_{-i})\ge h(p_i)-2p_i\log2,}
\qquad
\boxed{\mathop{\mathrm{Var}}\nolimits(R_i)\ge p_i(1/2-p_i).}
\tag{7.2}
```

For the information bound, $`\Pr(R_i=1/2)\le2p_i`$, and the conditional entropy is exactly $`\Pr(R_i=1/2)\log2`$. For the variance bound, use the pointwise inequality $`R_i^2\ge R_i/2`$.

At $`p_i=0.4`$, this forces at least

```math
0.1184939225613\ldots\ \text{nats}
\quad\text{and}\quad
0.04
```

of information and posterior variance, respectively.

Reveal the other coordinates in any order. At each step let $`b_t`$ be the next bit's conditional mean and $`c_t`$ its conditional covariance with $`X_i`$. Orthogonality of Doob martingale increments gives

```math
\boxed{
\sum_t\mathbb E\frac{c_t^2}{b_t(1-b_t)}
=\mathop{\mathrm{Var}}\nolimits(R_i)
\ge p_i(1/2-p_i).}
\tag{7.3}
```

Terms with $`b_t\in\{0,1\}`$ are zero. This provides compulsory dependence energy over reveal scales. It is a plausible discrete input for a localized inverse argument.

It is not yet an additive entropy gain. Different coordinates can count the same dependence, the energy can be spread over many scales, and a union can hide the parent information carrying it. Fixed-size layers make the final bit deterministic from all the others, while simple local reserve bounds still fail to give a positive normalized gain. An inverse theorem must retain those global count constraints.

## 8. An inverse theorem with small exceptional sets would suffice

Here is the robust bridge that makes the inverse approach quantitative.

Let

```math
P=U_{\mathcal F},\quad Q=U_{\mathcal G},\quad
N=|\mathcal F|,\quad M=|\mathcal G|\ge2,
\quad\delta=\mathop{\mathrm{TV}}\nolimits(P,Q)<1/4,
```

where the two families live on a common ground set. Suppose $`\mathcal F`$ is union-closed.

Choose a maximal-coupling channel from $`Q`$ to $`P`$, changing a draw with probability $`\delta`$, and apply it independently to each parent of a self-coupling of $`Q`$. The transported parents have law $`P`$. Their union changes with probability at most $`2\delta`$, and

```math
I(A';B')\le I(A;B).
```

The original output has at most $`M^2`$ values and the target output at most $`N`$. Entropy continuity therefore gives

```math
\boxed{
\Psi_\lambda(P)\ge\Psi_\lambda(Q)
-h(2\delta)-2\delta\log(N+M^2-1)-\log(N/M).}
\tag{8.1}
```

There is no additional $`\lambda`$-dependent loss. The mutual information contracts under the independent parent channels.

The transport also preserves symmetry, complete positivity, matrix-rank upper bounds, and global covariance control with the same parameter $`\rho`$. For the last assertion, put $`g(a)=\mathbb E[f(A')\mid A=a]`$. Conditional independence gives
$`\mathop{\mathrm{Cov}}\nolimits(f(A'),f(B'))=\mathop{\mathrm{Cov}}\nolimits(g(A),g(B))`$, while
$`\mathop{\mathrm{Var}}\nolimits_Q g\le\mathop{\mathrm{Var}}\nolimits_P f`$.

Uniform supports satisfy

```math
\delta=1-\frac{|\mathcal F\cap\mathcal G|}{\max(N,M)},
\qquad
1-\delta\le N/M\le(1-\delta)^{-1}.
```

Consequently the loss in (8.1) is at most

```math
h(2\delta)+2\delta(2\log M+\log2)-\log(1-\delta).
\tag{8.2}
```

If the model has gain at least $`\gamma\log M`$, then $`\delta=o(1)`$ preserves a positive gain for large $`M`$. More quantitatively, any fixed $`\limsup\delta<\gamma/4`$ is sufficient. The entropy scale is $`\log M`$, not the number of coordinates, so arbitrary coordinate cloning does not destroy the estimate.

In particular, symmetric-difference error $`N^\alpha`$ with $`\alpha<1`$ gives $`\delta\le N^{\alpha-1}=o(1)`$. This explains why a Littlewood-style inverse theorem with a power-size exceptional set could be adequate.

### A verified model neighborhood

The earlier tensor analysis supplied a coupling of
$`\mathcal G=\binom{[10000]}{4001}`$ with joint coordinate counts

```math
(n_{00},n_{01},n_{10},n_{11})=(4600,1399,1399,2602).
```

Each parent is uniform on the $`4001`$-layer and the union on the $`5400`$-layer. Its penalized gain at $`\lambda=1/10`$ is

```math
\log\binom{10000}{5400}
+\frac1{10}\log\frac{10000!}{4600!\,1399!^2\,2602!}
-\frac65\log\binom{10000}{4001},
```

certified to lie between $`80.231849092089`$ and $`80.231849092090`$ nats.

At $`\delta\le1/400`$, the loss (8.2) is less than $`69.352165988063`$ nats. Hence no uniform union-closed family lies within this distance of that model, including after injective union-preserving embeddings such as coordinate cloning.

This is a concrete application of the robustness theorem, not a claim that this distance bound is optimal, nor a universal frequency theorem.

## 9. The next theorem to pursue

The research objective is now more specific:

> Derive union-compatible structure from uniformly small full-law entropy gains, using the quantized posteriors, simultaneous union-fiber differences, and their behavior under positive reweighting.

A sufficient inverse statement would approximate every large hypothetical low-frequency candidate by a model with a fixed positive normalized value of $`\Psi_{1/10}`$, with $`o(1)`$ total variation error. Equation (8.1) would then contradict union closure. An asymptotic theorem would suffice: disjoint-block tensor powers of any finite counterexample preserve its maximum coordinate frequency and make its cardinality arbitrarily large.

Products of sufficiently large fixed-size layers are a natural analyzable model class, with the earlier type-coupling and tensorization estimates available. Common-label mixtures may also be necessary, but their information and label-recovery costs must be included. No theorem here says that these models exhaust all low-frequency entropy extremizers.

The concrete tasks are:

1. Obtain a structural alternative from small gains in the adaptive sequence, especially the rectangle equation (4.7), rather than from unrelated marginal or covariance data.
2. Localize the compulsory dependence energy in (7.3) without losing a logarithmic factor or forgetting the global support.
3. Construct positive model couplings and control row moments uniformly under the biases introduced by the adaptive procedure.
4. Apply exact marginal repair and robust model transport with a strictly positive remaining entropy margin.

The iteration theorem makes a quantitative capacity result finite-horizon. For example, if a structural argument proved
$`\Psi_{1/10}(P)\ge10^{-3}H(P)`$, then 74 exact updates would already produce a positive certificate, because $`1.1^{-73}<10^{-3}`$. This does not establish that structural bound.

## 10. Verification and accompanying files

The companion archive contains three detailed proof notes and three standalone Python verifiers, together with this report and the recorded outputs. The scripts use only the Python standard library.

The checks include exact rational centering and rectangle identities, the indefinite-kernel and parity obstructions, positive marginal repairs including zero-row cases, rank and covariance checks on explicit examples, 1,530 reveal-order energy identities over all nonempty three-coordinate families, and rational logarithm enclosures for the scalar and layer witnesses.

The logarithm certificates use

```math
\log x=2\sum_{j=0}^{m-1}\frac{z^{2j+1}}{2j+1}+R_m,
\quad z=\frac{x-1}{x+1},
\quad
0\le R_m\le
\frac{2z^{2m+1}}{(2m+1)(1-z^2)}
```

after reduction to $`1\le x\le2`$. Thus the strict numerical inequalities do not rest on floating-point optimization. The displayed adaptive iteration trace is separately labeled as numerical.

The general statements are supported by the proofs, with independent review of the mirror-ascent algebra. The finite checks verify the constructions and arithmetic; they are not a proof of the missing universal classification.
