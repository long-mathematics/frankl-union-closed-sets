# A finite coupling bridge from simultaneous presentations and second moments

## Scope

This note proves two useful finite-probability statements: an exactly balanced second-moment perturbation, and a marginal-preserving entropy iteration with an explicit convergence rate. It also gives an exact rational scalar example beyond $`0.4`$, and two counterexamples that delimit what the statements accomplish.

It does **not** prove a universal union-closed frequency bound above $`0.4`$. The scalar example has a biased parent law. The missing step is a uniform structural estimate for uniform laws on union-closed families, stated at the end.

All logarithms are natural. Mathematical statements below are proved here; the arithmetic papers motivate the organization of the argument, not any unproved transfer of their estimates.

## 1. What was actually transferred from the Cohen–Lenstra papers

The primary sources are Carlo Pagano's December 3, 2026 preprints:

- [Average 5-torsion](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/average_5_torsion.pdf), especially §§1.1–1.2, Theorem C.31, and Proposition C.34.
- [Second moment of 3-torsion](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/second_moment_3_torsion.pdf), especially §1.2 and Lemma 2.5.

The first paper records a class together with its square. The relation vectors $`(2,-1)`$ and $`(1,2)`$ produce simultaneous cubic presentations, and congruence fibers must be averaged because an individual fiber's available error is comparable with its main term. Theorem C.31 supplies a uniform mean-square estimate for normalized theta fibers. Proposition C.34 proves their vanishing mean separately, and uses the mean-square estimate to discard exceptional moduli. A bound on magnitude is not a replacement for the signed cancellation.

The second paper first separates the rank-one contribution using

```math
|G|^2=4|G|-3+48\#\{H\leq G:H\simeq (\mathbb Z/3)^2\}.
```

It then presents the four cyclic subgroups of each rank-two group simultaneously through one cubic syzygy. Degenerate strata are treated separately. Lemma 2.5 controls an exponential moment of a short cubic-character prime sum uniformly under a multiplicative twist and translation of a sufficiently long interval. The proof distinguishes diagonal from off-diagonal moment terms before estimating them.

The finite transfer below is correspondingly specific:

1. Keep four compatible presentations sharing the same parent labels.
2. Subtract the two marginal contributions before squaring.
3. Measure the remaining interaction against the actual union-fiber surprisal.
4. If a single small perturbation is inadequate, update the biased reference and rebalance exactly.

None of the arithmetic equidistribution, character-sum, or lattice estimates is assumed for union-closed families.

## 2. Setup

Let $`\mu`$ be a fully supported probability measure on a finite set $`\mathcal F`$. Let

```math
T(a,b)=a\cup b
```

when $`\mathcal F`$ consists of sets; the results work for any symmetric deterministic output map $`T`$. Write $`\Pi(\mu,\mu)`$ for the couplings with both marginals $`\mu`$. The reference input is $`P_0=\mu\otimes\mu`$, and its output law is $`\nu_0=T_*P_0`$.

For $`\lambda\geq0`$, define

```math
\Phi_\lambda(\pi)=H(T_*\pi)-\lambda D(\pi\Vert P_0),
\qquad
\Psi_\lambda(\pi)=\Phi_\lambda(\pi)-H(\mu).
\tag{2.1}
```

For $`\pi\in\Pi(\mu,\mu)`$, $`D(\pi\Vert P_0)=I_\pi(A;B)`$. If $`\mu`$ is uniform on a union-closed family of size $`N`$, the output remains in that family, and consequently

```math
\Phi_\lambda(\pi)\leq\log N=H(\mu).
\tag{2.2}
```

A universal frequency proof must derive a contradiction to (2.2) from the assumption that every coordinate frequency is small.

## 3. Center before taking a second moment

### 3.1 Exact removal of marginal bias

Let $`w(a,b)`$ be a real function with $`E_{P_0}w=1`$. Put

```math
r(a)=E_Bw(a,B),\qquad c(b)=E_Aw(A,b),
```

and define its balanced interaction

```math
K(a,b)=w(a,b)-r(a)-c(b)+1.
\tag{3.1}
```

Then $`E[K\mid A]=E[K\mid B]=0`$, and orthogonality gives the exact identity

```math
E K^2=E(w-1)^2-E(r-1)^2-E(c-1)^2.
\tag{3.2}
```

If $`w\geq0`$, these are the pair and marginal chi-squared divergences. For a symmetric $`w`$, the two marginal terms coincide. The energy due solely to the wrong marginal is removed, rather than being counted as useful interaction.

The proof is the orthogonal decomposition

```math
w-1=(r-1)+(c-1)+K
```

in $`L^2(\mu\otimes\mu)`$. The first two summands are orthogonal because the reference parents are independent, and each is orthogonal to $`K`$.

If the symmetric integral operator with kernel $`w`$ is positive semidefinite, the operator with kernel $`K`$ is also positive semidefinite: it is $`PWP`$, where $`P`$ is orthogonal projection off constants. Thus centering removes marginal bias without destroying this operator positivity. Entrywise nonnegativity is a separate condition.

Whenever $`1+\epsilon K\geq0`$, the law

```math
\pi_\epsilon(a,b)=\mu(a)\mu(b)[1+\epsilon K(a,b)]
\tag{3.3}
```

has exactly the intended marginals. For example, if $`M=\max_{a,b}[-K(a,b)]_+`$, it suffices that $`0\leq\epsilon\leq1/M`$, interpreting $`1/0=+\infty`$. A finite second moment alone does not give a dimension-free lower bound for this allowable step; rare exceptional entries can control $`M`$.

### 3.2 The balanced union-surprisal theorem

Set

```math
u(a,b)=-\log\nu_0(T(a,b)),
\qquad
g=u-E[u\mid A]-E[u\mid B]+Eu,
\qquad
\sigma^2=E g^2.
\tag{3.4}
```

Then $`E[gu]=\sigma^2`$. If $`1+\epsilon g\geq0`$, the exactly balanced coupling $`\pi_\epsilon=P_0(1+\epsilon g)`$ satisfies

```math
\boxed{
\Phi_\lambda(\pi_\epsilon)
\geq H(\nu_0)+[\epsilon-(1+\lambda)\epsilon^2]\sigma^2.
}
\tag{3.5}
```

**Proof.** Write $`\nu_\epsilon=T_*\pi_\epsilon`$. The change-of-reference identity for entropy gives

```math
H(\nu_\epsilon)-H(\nu_0)
=\epsilon E[gu]-D(\nu_\epsilon\Vert\nu_0).
\tag{3.6}
```

Data processing and $`\log(1+x)\leq x`$ imply

```math
D(\nu_\epsilon\Vert\nu_0)
\leq D(\pi_\epsilon\Vert P_0)
\leq\epsilon^2 E g^2.
\tag{3.7}
```

Because the input marginals are unchanged, the last input divergence is also the mutual information penalty in (2.1). Substitution proves (3.5). The limiting convention at zero density is valid.

More generally, any balanced $`K`$ gives

```math
\Phi_\lambda(P_0(1+\epsilon K))
\geq H(\nu_0)+\epsilon E[Ku]-(1+\lambda)\epsilon^2 E K^2.
\tag{3.8}
```

This exposes both required ingredients: second-moment control and **signed alignment** with union surprisal.

### 3.3 A four-presentation formula

For independent $`A,A',B,B'\sim\mu`$, the two parent contributions cancel in the rectangle

```math
\Delta u=u(A,B)-u(A,B')-u(A',B)+u(A',B').
```

The balanced terms in this rectangle are pairwise orthogonal. Therefore

```math
\boxed{\sigma^2=\frac14E(\Delta u)^2.}
\tag{3.9}
```

For uniform $`\mu`$ on $`N`$ sets, let

```math
m_C=\#\{(a,b)\in\mathcal F^2:a\cup b=C\}.
```

Then (3.9) becomes the exact union-fiber identity

```math
\sigma^2=\frac1{4N^4}
\sum_{a,a',b,b'}
\left[
\log\frac{m_{a\cup b'}m_{a'\cup b}}
{m_{a\cup b}m_{a'\cup b'}}
\right]^2.
\tag{3.10}
```

All four fiber labels are simultaneously realized by the same parent rectangle. An arbitrary collection of four separate pair laws does not retain this identity.

## 4. When global covariance control is required

Regard $`g`$ as a self-adjoint integral operator $`G`$ on $`L^2(\mu)`$. Constants are in its kernel. Let $`G_+`$ be its positive spectral part, with kernel $`g_+`$, and set $`s_+^2=\|G_+\|_{\mathrm{HS}}^2`$.

The kernel $`g_+`$ is balanced, and

```math
E[g_+u]=E[g_+g]=s_+^2=E g_+^2.
```

Consequently (3.5) holds with $`g_+,s_+^2`$. In addition, the resulting coupling satisfies

```math
0\leq\mathop{\mathrm{Cov}}\nolimits(f(A),f(B))\leq\rho\mathop{\mathrm{Var}}\nolimits_\mu f
\quad\text{for every real }f
\tag{4.1}
```

provided

```math
1+\epsilon g_+\geq0,
\qquad
\epsilon\|G_+\|_{\mathrm{op}}\leq\rho.
\tag{4.2}
```

A simple conditionally independent construction is available for a rank-one direction. If $`Ev=0`$, $`Ev^2=1`$, and

```math
\gamma=E[v(A)v(B)u(A,B)]>0,
```

then $`P_0[1+\epsilon v(A)v(B)]`$ has gain at least

```math
\epsilon\gamma-(1+\lambda)\epsilon^2.
\tag{4.3}
```

It has covariance parameter $`\epsilon`$. If $`\sqrt\epsilon\|v\|_\infty\leq1`$, choose a fair sign $`S`$, and conditionally sample the two parents independently from

```math
\mu_S(a)=\mu(a)[1+S\sqrt\epsilon\,v(a)].
```

This realizes the coupling by a genuine common latent variable.

### The trace is exactly Jeffreys divergence

For uniform $`\mu`$ on a union-closed family of size $`N`$, every member is an available diagonal output, so $`\nu_0(a)\geq1/N^2>0`$. Since $`T(a,a)=a`$, the integral operator trace is

```math
\boxed{
\mathop{\mathrm{tr}}\nolimits G
=E_\mu[-\log\nu_0(A)]-H(\nu_0)
=D(\mu\Vert\nu_0)+D(\nu_0\Vert\mu)=:J.
}
\tag{4.4}
```

Indeed $`g(a,a)=u(a,a)-2E_Bu(a,B)+Eu`$, and averaging the diagonal leaves $`E_\mu u(A,A)-Eu`$. Uniformity supplies the final KL identity. Thus $`J`$ contains the independent entropy deficit $`D(\nu_0\Vert\mu)=\log N-H(\nu_0)`$, as well as its reverse divergence.

If $`N>1`$, then $`J>0`$. Equality would give $`\nu_0=\mu`$, whereas independent union increases expected cardinality by $`\sum_i p_i(1-p_i)>0`$: distinct family members ensure at least one nonconstant coordinate.

Let $`r_+`$ be the number of positive eigenvalues of $`G`$, $`\tau_+=\mathop{\mathrm{tr}}\nolimits G_+`$, and $`\kappa=\|G_+\|_{\mathrm{op}}`$. Then $`1\leq r_+\leq N-1`$, $`\tau_+\geq J`$, and

```math
\boxed{s_+^2\geq\frac{\tau_+^2}{r_+}\geq\frac{J^2}{r_+}.}
\tag{4.5}
```

The entrywise step can also be made explicit. The Euclidean matrix representing $`G_+`$ has entries $`g_+(a,b)/N`$. If $`0\preceq G_+\preceq\kappa I`$, then, for $`a\ne b`$, comparison of the quadratic forms on $`e_a+e_b`$ and $`e_a-e_b`$ gives $`g_+(a,b)\geq-N\kappa/2`$. Consequently, putting

```math
c=\min\{\rho,2/N\},\qquad
\epsilon=\min\{1/[2(1+\lambda)],c/\kappa\}
```

produces a nonnegative coupling satisfying (4.1). Equations (3.5) and (4.5) yield, in particular, the explicit positive gain bound

```math
\boxed{
\Phi_\lambda(\pi_\epsilon)-H(\nu_0)
\geq\min\left\{
\frac{J^2}{4(1+\lambda)r_+},
\frac{cJ}{\sqrt{r_+}+1}
\right\}.
}
\tag{4.6}
```

For the second term, use the elementary spectral inequality

```math
\frac{\sum_{j=1}^{r}\lambda_j^2}{\max_j\lambda_j}
\geq\frac{2\sum_j\lambda_j}{\sqrt r+1}
\quad(\lambda_j>0).
```

To prove it, normalize the largest eigenvalue to $`1`$, set $`a=2/(\sqrt r+1)`$, and bound each of the other terms $`x^2-ax\geq-a^2/4`$. The sum is at least $`1-a-(r-1)a^2/4=0`$. A weaker bound $`cJ/(2r_+)`$ follows immediately from Cauchy–Schwarz and is sufficient if square roots are inconvenient.

This proves that a useful positive spectral direction always exists. Its guaranteed size can still be too small: neither the rank nor the negative entries are controlled by the trace alone.

### The linear-step bottleneck is real

For the uniform $`n`$-coordinate cube, put $`\kappa=\log3/4`$ and $`s_i(a)=2a_i-1`$. Direct calculation gives

```math
g(a,b)=\kappa\sum_{i=1}^n s_i(a)s_i(b),\quad
r_+=n,\quad J=n\kappa,\quad s_+^2=n\kappa^2,
\quad \min g=-n\kappa.
\tag{4.7}
```

All the nonzero eigenvalues are positive and equal, and (4.5) is sharp. Nevertheless, a single linear perturbation $`1+\epsilon g`$ requires $`\epsilon\leq1/(n\kappa)`$. Its **actual** entropy gain, using (3.6), is at most $`\epsilon s_+^2\leq\kappa`$, independent of $`n`$. The independent entropy deficit is $`n[\log2-h(3/4)]`$, proportional to $`n`$.

Thus even a positive operator with a trace proportional to dimension can fail to supply an extensive gain through one globally linear step. The multiplicative updates of §6 retain higher-order product terms and avoid this particular positivity bottleneck. This observation alone supplies no frequency bound.

### An exact limitation

The full balanced surprisal kernel need not be positive semidefinite, even for a uniform union-closed family. Take

```math
\mathcal F=\{\varnothing,\{1\},\{1,2\},\{1,3\},\{1,2,3\}\}.
```

In this order the union-fiber counts are $`(1,3,5,5,11)`$. The vector $`v=(0,1,-1,-1,1)`$ has zero sum, and direct expansion gives

```math
v^Tgv=\log(25/33)<0.
\tag{4.8}
```

Thus the unrestricted balanced ascent theorem, or the entropy iteration below, cannot be asserted to preserve nonnegative covariance, a specified $`\rho`$, or complete positivity. Those constraints require additional work.

## 5. Why one fixed exponential tilt is insufficient

For every exact-marginal coupling,

```math
H(T_*\pi)=E_\pi u-D(T_*\pi\Vert\nu_0)
\geq E_\pi u-D(\pi\Vert P_0).
```

Hence

```math
\max_\pi\Phi_\lambda(\pi)
\geq\max_{\pi\in\Pi(\mu,\mu)}
\{E_\pi u-(1+\lambda)D(\pi\Vert P_0)\}.
\tag{5.1}
```

The right side is an entropy-regularized transport problem, with optimizer obtained by row and column scaling of

```math
K(a,b)=\mu(a)\mu(b)\nu_0(T(a,b))^{-1/(1+\lambda)}.
```

The loss in the lower bound at a given coupling is exactly

```math
D(\pi\Vert P_0)-D(T_*\pi\Vert\nu_0),
\tag{5.2}
```

the information discarded when the parent pair is replaced by its union.

This loss matters numerically even in one coordinate. For a Bernoulli parent with $`p=0.4001`$, $`\lambda=0.1`$, the optimized fixed-reference lower bound, after subtracting $`h(p)`$, is approximately $`-0.01098804`$. The actual objective at that first-step coupling is approximately $`-0.00503022`$, whereas the fully optimized objective is approximately $`+0.00809968`$. These decimals are diagnostics; the exact positive witness in §7 is independently certified.

## 6. Adaptive entropy balancing: a proved finite-horizon route

Assume $`\lambda>0`$. Start from a strictly positive $`\pi_0\in\Pi(\mu,\mu)`$, put $`\nu_t=T_*\pi_t`$, and define $`\pi_{t+1}`$ to maximize

```math
Q_t(q)=E_q[-\log\nu_t(T(A,B))]
-D(q\Vert\pi_t)-\lambda D(q\Vert P_0)
\tag{6.1}
```

over $`q\in\Pi(\mu,\mu)`$. Equivalently, $`\pi_{t+1}`$ is the unique row and column scaling to the desired marginals of the positive matrix

```math
\boxed{
K_t(a,b)=
\left[
\frac{\pi_t(a,b)P_0(a,b)^\lambda}
{\nu_t(T(a,b))}
\right]^{1/(1+\lambda)}.
}
\tag{6.2}
```

This is relative entropy mirror ascent, specialized to union entropy. No novelty claim is made for the optimization method itself.

### 6.1 Exact increase and the retained fiber information

The lower bound $`Q_t(q)\leq\Phi_\lambda(q)`$ touches at $`q=\pi_t`$. More precisely,

```math
\Phi_\lambda(q)-Q_t(q)
=D(q\Vert\pi_t)-D(T_*q\Vert\nu_t)\geq0.
\tag{6.3}
```

Optimality of the row and column scaling gives

```math
Q_t(\pi_{t+1})-Q_t(\pi_t)
=(1+\lambda)D(\pi_t\Vert\pi_{t+1}).
```

Combining the two identities yields

```math
\boxed{
\begin{aligned}
\Phi_\lambda(\pi_{t+1})-\Phi_\lambda(\pi_t)
={}&(1+\lambda)D(\pi_t\Vert\pi_{t+1})\\[0pt]
&+D(\pi_{t+1}\Vert\pi_t)
-D(\nu_{t+1}\Vert\nu_t).
\end{aligned}}
\tag{6.4}
```

Every term on the first line is nonnegative, and the difference on the second line is nonnegative by data processing. Thus the actual objective increases, including the mutual-information cost.

### 6.2 Dimension-independent iteration count

There is a unique optimizer $`\pi_*`$ of $`\Phi_\lambda`$, and it is strictly positive. Existence follows by compactness and uniqueness from strict concavity of the input entropy term. If an optimizer had a zero input entry, mixing in $`P_0`$ would gain a positive $`\lambda t\log(1/t)`$ input entropy term, which dominates all possible $`O(t)`$ losses; hence it cannot be optimal.

Let $`f=-\Phi_\lambda`$. On the positive coupling polytope, its exact Bregman divergence is

```math
f(q)-f(p)-\langle\nabla f(p),q-p\rangle
=D(T_*q\Vert T_*p)+\lambda D(q\Vert p).
\tag{6.5}
```

Therefore $`f`$ is relatively strongly convex with parameter $`\lambda`$, and relatively smooth with parameter $`L=1+\lambda`$, with respect to negative entropy. These facts are simply the two inequalities

```math
\lambda D(q\Vert p)
\leq D_f(q,p)
\leq(1+\lambda)D(q\Vert p).
```

The update (6.1) is equivalently

```math
p^+=\arg\min_{q\in\Pi(\mu,\mu)}
\{\langle\nabla f(p),q-p\rangle+L D(q\Vert p)\}.
```

The first-order condition and the KL three-point identity give, for any feasible $`q`$,

```math
\langle\nabla f(p),p^+-q\rangle
=L[D(q\Vert p)-D(q\Vert p^+)-D(p^+\Vert p)].
```

Combining relative smoothness at $`p^+`$ with relative strong convexity at $`q=\pi_*`$ proves

```math
\boxed{
\Phi_\lambda(\pi_*)-\Phi_\lambda(p^+)
+(1+\lambda)D(\pi_*\Vert p^+)
\leq D(\pi_*\Vert p).
}
\tag{6.6}
```

In particular KL distance to the optimizer contracts by at least $`1/(1+\lambda)`$. Starting at $`\pi_0=P_0`$, the initial divergence is $`I_{\pi_*}(A;B)\leq H(\mu)`$, so for every $`t\geq1`$,

```math
\boxed{
0\leq\Phi_\lambda(\pi_*)-\Phi_\lambda(\pi_t)
\leq(1+\lambda)^{-(t-1)}H(\mu).
}
\tag{6.7}
```

Thus $`1+\lceil\log(1/\eta)/\log(1+\lambda)\rceil`$ exact balancing updates suffice for additive error $`\eta H(\mu)`$. This is a dimension-independent **number of updates**, not a dimension-independent implementation cost: the full matrix has $`N^2`$ entries, and each exact row and column scaling must itself be performed or certified.

Under products of independent input systems, the kernel (6.2), its scaling, and the iterates factor. This supplies no amplification of an already optimized normalized gap by taking tensor powers.

### 6.3 Exact rectangle evolution and the inverse-theorem target

For a positive matrix $`M`$, define the logarithmic rectangle contrast

```math
\Delta\log M
=\log\frac{M(a,b)M(a',b')}{M(a,b')M(a',b)}.
```

Row and column scaling factors cancel in this contrast. The product reference $`P_0`$ also has zero contrast. Thus (6.2) gives the exact update law

```math
\boxed{
(1+\lambda)\Delta\log\pi_{t+1}
=\Delta\log\pi_t-\Delta\log[\nu_t\circ T].
}
\tag{6.8}
```

Starting with $`P_0`$, it follows that

```math
\Delta\log\pi_t
=-\sum_{j=0}^{t-1}(1+\lambda)^{-(t-j)}
\Delta\log[\nu_j\circ T].
\tag{6.9}
```

At the unique optimum, the relation is

```math
\boxed{
\lambda\Delta\log\pi_*=-\Delta\log[\nu_*\circ T].
}
\tag{6.10}
```

Conversely, for a strictly positive exact-marginal coupling, (6.10) on every rectangle is the first-order optimality condition and hence implies global optimality. Indeed a matrix with all rectangle contrasts zero has logarithm equal to a row function plus a column function; these are exactly the marginal Lagrange multipliers.

Equations (6.8)–(6.10) identify a precise finite-difference target: control the simultaneously realized union-fiber contrasts under the successive biased pair laws. They preserve their signs and common parent labels before any moment estimate is applied.

## 7. Exact rational witness at $`p=0.4001`$

Let $`\mu(1)=4001/10000`$, $`\mu(0)=5999/10000`$, and $`\lambda=1/10`$. Consider the symmetric parent coupling

```math
\pi=\frac1{10000}
\begin{pmatrix}
4106&1893\\[0pt]
1893&2108
\end{pmatrix}.
\tag{7.1}
```

Its two marginals are exactly $`\mu`$, and the union has success probability $`5894/10000`$. The attached verifier bounds every logarithm by rational partial sums of the atanh series and proves

```math
\boxed{
h(5894/10000)-\tfrac1{10}D(\pi\Vert\mu^2)
-h(4001/10000)>0.00179.
}
\tag{7.2}
```

The matrix is a rational rounding of the second adaptive iterate. Its positive gain is certified directly, without assuming the floating-point iteration is exact. Its covariance parameter is

```math
\frac{2108/10000-(4001/10000)^2}
{(4001/10000)(5999/10000)}<\frac12.
```

For orientation, approximate adaptive gains after 0, 1, 2, 5, and 20 updates are respectively

```math
-0.01970307,\quad -0.00503022,\quad
0.00179826,\quad0.00731995,\quad0.00809964.
```

The parent law here is biased on a two-point support. It is **not** the uniform measure on a union-closed family whose maximum frequency is $`0.4001`$. The example establishes that adaptive balancing fixes a genuine deficiency of the frozen-reference construction at the desired scalar benchmark.

## 8. Why an $`L^2`$ bound or low rank alone is insufficient

Let $`\mu`$ be uniform on the two-coordinate cube, and let

```math
v(A)=(-1)^{|A|},\qquad
\pi_\epsilon=\mu^2[1+\epsilon v(A)v(B)],\quad0<\epsilon<1.
```

This is an exact-marginal, conditionally independent common-latent coupling, with covariance parameter $`\epsilon`$ and chi-squared divergence $`\epsilon^2`$. It therefore enjoys strong positivity, rank, and moment control.

Nevertheless, independent union surprisal on this cube is

```math
u(A,B)=4\log2-\log3\,|A\cup B|.
```

Parity is orthogonal to constants and to each single coordinate, so

```math
E[v(A)v(B)u(A,B)]=0.
```

The exact entropy identity therefore yields

```math
\Phi_\lambda(\pi_\epsilon)-\Phi_\lambda(\mu^2)
=-D(T_*\pi_\epsilon\Vert\nu_0)
-\lambda D(\pi_\epsilon\Vert\mu^2)<0.
\tag{8.1}
```

Strictness already holds in the output term: the empty-output probability changes by a factor $`1+\epsilon`$. A second-moment bound controls a perturbation's cost; it does not determine the sign of its useful correlation with union fibers.

## 9. The missing universal estimate

The present statements replace a vague second-moment analogy with explicit finite quantities and a convergent exact-marginal construction. A proof above $`0.4`$ still needs a structural estimate linking coordinate frequencies, uniform support, and these full union fibers.

One concrete sufficient target is: for some fixed $`t`$, every nontrivial uniform union-closed law with all coordinate frequencies at most $`4001/10000`$ must satisfy

```math
\Phi_{1/10}(\pi_t)>H(\mu),
\tag{9.1}
```

where $`\pi_t`$ is the exact adaptive sequence from $`\mu^2`$. This would contradict (2.2). Equivalently, a structural lower bound for the full capacity exceeding $`H(\mu)`$ by a fixed fraction, together with (6.7), would reduce the proof to a bounded number of adaptive updates.

Such a bound is not established here. It cannot be replaced by an unaligned $`O(1)`$ density moment, ordinary tensor rank, or marginal consistency alone. The most relevant quantities to investigate are the simultaneously realized rectangle contrasts (3.10), their positive spectral components when covariance control is imposed, and their behavior under the successive biased measures in (6.2). The arithmetic source emphasizes precisely why control uniform under those biases is a substantive new theorem, rather than a consequence of a first second-moment estimate.

## Verification

Run `python kernel_strengthening/verify_cohen_lenstra_bridge.py` from the workspace root. The verifier uses only the Python standard library. It checks the exact centering and four-presentation identities on rational examples, the explicit negative quadratic-form witness, the exact rational gain (7.2), and the parity obstruction. Its floating-point iteration trace is clearly separated from the rational certificate.
