# Joint decoding, block insertion, and isotonic entropy projection

Research note, 4 December 2026

## Status and purpose

This note derives a finite-block extension of the ordered-insertion inequality in Asaka Astronage, *A strict 38.50905% frequency bound for union-closed families*, Hexagon 2612.00374v1. It also identifies the exact optimum when all upward insertions are allowed, gives a weighted-reference extension, and supplies a strict four-state example in which every singleton insertion is already available.

The results below strengthen a certificate interface. They do **not** establish a universal frequency constant above 0.3850905, or above the subsequent 0.3851086 paper certificate reported by Astronage. General group insertion is already part of that project. The isotonic-regression ingredients are classical; no priority claim is made for new isotonic regression theory.

All logarithms are natural. Probabilities are strictly positive when an optimization theorem explicitly assumes this. The block inequalities also allow zero-probability original states, with the usual entropy conventions.

## 1. Ordered block insertion

Let $`S\subseteq 2^R`$ be a finite nonempty union-closed support, and let $`T`$ have law $`\mu`$ on $`S`$. Partition the coordinates into ordered disjoint blocks

```math
R=B_1\sqcup\cdots\sqcup B_m.
```

Write $`t_j=t\cap B_j`$ and $`t_{\lt j}=t\cap(B_1\cup\cdots\cup B_{j-1})`$. Define the set of **distinct admissible block outputs** by

```math
\mathcal A_j(t)=
\{u\subseteq B_j:t_j\subseteq u,\ (t\setminus B_j)\cup u\in S\}.
```

In particular, $`t_j\in\mathcal A_j(t)`$. Choose decoder tables

```math
q_j(a\mid u,h)\ge0,
\qquad
\sum_{a\subseteq u}q_j(a\mid u,h)=1.
```

Their prefix argument is the **original** prefix $`h`$, not an output prefix. Set

```math
Z_j(t)=\sum_{u\in\mathcal A_j(t)}q_j(t_j\mid u,t_{\lt j}).
```

Assume $`Z_j(t)>0`$ for every positive-mass state $`t`$.

### Theorem 1: Block insertion and its exact remainder

Conditional on $`T=t`$, choose the block outputs independently with

```math
K_j(u\mid t)=\frac{q_j(t_j\mid u,t_{\lt j})}{Z_j(t)},
\qquad u\in\mathcal A_j(t),
```

and combine them into $`Y`$. Define

```math
Q(t\mid y)=\prod_jq_j(t_j\mid y_j,t_{\lt j}).
```

Then $`Y\in S`$ almost surely and

```math
\boxed{
\log|S|-H(T)
=\sum_j\mathbb E\log Z_j(T)
+D(\mathcal L(Y)\Vert\mathop{\mathrm{Unif}}\nolimits(S))
+\mathbb E_YD(\mathcal L(T\mid Y)\Vert Q(\cdot\mid Y)).
}
\tag{1}
```

In particular,

```math
\log|S|-H(T)\ge\sum_j\mathbb E\log Z_j(T).
\tag{2}
```

### Proof

For every chosen $`u_j`$, the family member $`(t\setminus B_j)\cup u_j`$ belongs to $`S`$. Their union is precisely $`Y`$, so union closure proves the support assertion.

The product $`Q(\cdot\mid y)`$ is a normalized autoregressive distribution on all original traces $`t\subseteq y`$. It may put mass outside $`S`$; this causes no difficulty because the true conditional distribution is supported on $`S`$. Conditional independence of the forward choices gives

```math
\log K(Y\mid T)=\log Q(T\mid Y)-\sum_j\log Z_j(T).
```

Consequently

```math
H(Y)-H(T)
=H(Y\mid T)-H(T\mid Y)
=\sum_j\mathbb E\log Z_j(T)
+\mathbb E_YD(\mathcal L(T\mid Y)\Vert Q(\cdot\mid Y)).
```

Adding $`\log|S|-H(Y)=D(\mathcal L(Y)\Vert\mathop{\mathrm{Unif}}\nolimits(S))`$ proves (1). All logarithms evaluated on positive joint mass are finite by construction. Zero decoder entries receive no forward mass. ∎

### What the remainder measures

The last term in (1) has the exact decomposition

```math
\begin{aligned}
\mathbb E D(\mathcal L(T\mid Y)\Vert Q)
={}&\sum_j I(T_j;Y_{-j}\mid T_{\lt j},Y_j)\\[0pt]
&+\sum_j\mathbb E D\bigl(
\mathcal L(T_j\mid T_{\lt j},Y_j)
\Vert q_j(\cdot\mid Y_j,T_{\lt j})\bigr).
\end{aligned}
\tag{3}
```

This follows by applying the KL chain rule, then inserting the conditional law given only $`(T_{\lt j},Y_j)`$. The first sum is output information ignored by a block-local reverse decoder. The second is its calibration error. Formula (3) does not itself supply a uniform lower bound for either quantity.

## 2. Recovery of the singleton lemma

For a singleton block use

```math
q(0\mid0)=1,\quad q(0\mid1)=b,\quad q(1\mid1)=1-b,
\qquad 0\le b<1.
```

An absent addable point contributes $`\log(1+b)`$; an absent unaddable point contributes zero; a present point contributes $`\log(1-b)`$. Allowing $`b`$ to depend on the original prefix recovers Astronage's Lemma 3.1 exactly.

Distinct union outputs must be counted once in $`Z_j`$. If several overlapping insertion descriptions produce the same output, summing their weights as though they were distinct outputs would overstate forward entropy. Working with $`\mathcal A_j(t)`$ avoids that error.

## 3. Optimization and coarsening

For fixed $`S,\mu`$, the objective

```math
\sum_{j,t}\mu(t)\log Z_j(t)
```

is concave in the decoder entries, subject to affine probability constraints. Thus optimizing the decoder is a finite convex optimization problem in the convention of maximizing a concave objective. The identity decoder gives value zero. Extended values $`-\infty`$ at vanishing positive-mass row sums do not prevent attainment of a finite maximum.

### Theorem 2: Merging adjacent blocks cannot decrease the optimum

Merge adjacent blocks $`B_j,B_{j+1}`$. For a finer decoder define

```math
q_{j:j+1}(a_j,a_{j+1}\mid u_j,u_{j+1},h)
=q_j(a_j\mid u_j,h)
q_{j+1}(a_{j+1}\mid u_{j+1},h,a_j).
```

This is normalized. By union closure, every pair of separately admissible outputs is admissible for the merged block. For the actual original state $`t`$, its merged row sum therefore satisfies

```math
Z_{j:j+1}(t)\ge Z_j(t)Z_{j+1}(t).
```

All other terms are unchanged. Taking logarithms, expectations, and then suprema proves the claim. ∎

This gives a monotone hierarchy from singleton blocks to a single full block. The full block is not restricted to output distributions that factor over smaller blocks. Optimizing over all ordered partitions with maximum block size at most $`k`$ gives another monotone hierarchy in $`k`$.

## 4. Strict improvement even with full support

Let

```math
S=2^{\{1,2\}},\qquad
\mu(00)=\frac12,\quad
\mu(10)=\mu(01)=\frac1{10},\quad
\mu(11)=\frac3{10}.
\tag{4}
```

Every missing singleton can be added. Thus any improvement here cannot be attributed merely to discovering a legal pair insertion where no singleton insertion is legal.

### Exact optimum of the original predictable singleton bound

For unnormalized absent and present masses $`d,p`$, respectively, optimizing the scalar bias gives

```math
G(d,p)=\sup_{0\le b<1}\{d\log(1+b)+p\log(1-b)\}.
```

This is zero for $`d\le p`$. For $`d>p`$, the maximizer is $`b=(d-p)/(d+p)`$.

Read coordinate 1 first. Its absent and present masses are $`3/5,2/5`$, so its optimal bias is $`1/5`$. Conditional on the first original bit being zero, coordinate 2 has unnormalized masses $`1/2,1/10`$, so its optimal bias is $`2/3`$. Conditional on the first original bit being one, the masses are $`1/10,3/10`$, and the optimal bias is zero. Therefore

```math
\begin{aligned}
L_{\mathrm{single}}={}&
\frac35\log\frac65+\frac25\log\frac45\\[0pt]
&+\frac12\log\frac53+\frac1{10}\log\frac13\\[0pt]
={}&0.16568709656687325\ldots.
\end{aligned}
\tag{5}
```

The other coordinate order has the same value by symmetry. This is the optimum over every predictable singleton bias and every coordinate order on this two-coordinate support.

### A joint decoder and its exact transport certificate

Define

```math
q(00\mid00)=1,
```

```math
q(00\mid10)=q(00\mid01)=\frac47,
\quad q(10\mid10)=q(01\mid01)=\frac37,
```

```math
q(11\mid11)=1,
```

with all unspecified entries zero. The decoder row sums are

```math
Z(00)=\frac{15}{7},\quad
Z(10)=Z(01)=\frac37,\quad Z(11)=1.
```

The resulting output law is

```math
\omega=\left(\frac7{30},\frac7{30},\frac7{30},\frac3{10}\right).
\tag{6}
```

An exact upward transport keeps the original singleton and full states fixed, sends mass $`4/30`$ from $`00`$ to each singleton, and keeps the remaining $`7/30`$ at $`00`$. The nonzero moves join equal values of $`\omega`$.

The joint-decoder bound is

```math
L_{\mathrm{joint}}
=\frac12\log\frac{15}{7}+\frac15\log\frac37
=0.21161045394600767\ldots.
\tag{7}
```

The poset theorem below proves that this is the optimum among all upward channels. Its improvement over (5) is

```math
L_{\mathrm{joint}}-L_{\mathrm{single}}
=0.04592335737913442\ldots>0.0459.
\tag{8}
```

The strict rational-logarithm check is implemented in `verify_isotonic_insertion.py`. It uses outward rational bounds for the atanh series, not a floating-point sign test.

The output law (6) is not uniform; the first KL remainder in (1) is therefore positive. Joint decoding is nevertheless strictly better than the original scalar formula. This example establishes a strict gain in the insertion interface, not a numerical Frankl improvement.

## 5. Exact optimum on an arbitrary finite poset

This section does not require union closure. Let $`P`$ be any finite poset. Write $`\nu\succeq\mu`$ if there is a coupling $`(X,Y)`$ with laws $`\mu,\nu`$ such that $`X\le Y`$ almost surely.

Let $`\mu,\pi`$ be strictly positive probability laws on $`P`$. Define

```math
\Gamma_\pi(\mu)
=\max_{\nu\succeq\mu}
\{D(\mu\Vert\pi)-D(\nu\Vert\pi)\}.
```

For a normalized decoder $`q(x\mid y)`$ supported on $`x\le y`$, define the weighted row sum

```math
Z_q(x)=\sum_{y\ge x}q(x\mid y)\frac{\pi(y)}{\pi(x)}.
\tag{9}
```

The reference ratio in (9) is essential. An unweighted row sum is correct only when $`\pi`$ is uniform.

### Theorem 3: Transport, isotonic KL, and decoder duality

```math
\boxed{
\Gamma_\pi(\mu)
=\min_{\substack{\omega>0,\ \sum_x\omega_x=1\\[0pt]
x\le y\Rightarrow\omega_x/\pi_x\le\omega_y/\pi_y}}
D(\mu\Vert\omega)
=\sup_q\mathbb E_\mu\log Z_q(X).
}
\tag{10}
```

The minimizing $`\omega`$ is unique. With uniform reference, (10) says that the maximum entropy gain under upward transport equals the KL distance to increasing probability masses.

### Proof: upper bound

Fix an admissible increasing density $`r=\omega/\pi`$. For every $`\nu\succeq\mu`$,

```math
\begin{aligned}
D(\mu\Vert\pi)-D(\nu\Vert\pi)
={}&D(\mu\Vert\omega)-D(\nu\Vert\omega)\\[0pt]
&+\mathbb E_\mu\log r-\mathbb E_\nu\log r\\[0pt]
\le{}&D(\mu\Vert\omega).
\end{aligned}
```

Here $`\log r`$ is increasing, and relative entropy is nonnegative.

### Proof: attainment by an upward flow

Minimize $`-\sum_x\mu_x\log r_x`$ subject to $`r_x\le r_y`$ on cover edges and $`\sum_x\pi_xr_x=1`$. Positivity of $`\mu`$ makes the objective diverge at any vanishing coordinate; hence the unique minimizer is positive. The finite convex problem has KKT multipliers $`\alpha_{xy}\ge0`$ and $`\lambda`$, satisfying

```math
\mu_x=\lambda\pi_xr_x+r_x
\left(\sum_{x\lt y}\alpha_{xy}-\sum_{z\lt x}\alpha_{zx}\right).
```

An active multiplier joins equal fitted densities. Set $`f_{xy}=\alpha_{xy}r_x`$; complementary slackness permits using $`r_y`$ at the other endpoint as well. Summing the equations gives $`\lambda=1`$, and with $`\omega_x=\pi_xr_x`$,

```math
\mu-\omega=\mathop{\mathrm{div}}\nolimits f.
\tag{11}
```

The nonnegative upward flow on a finite acyclic graph decomposes into upward paths, giving a coupling from $`\mu`$ to $`\omega`$. Each path remains in a constant-density level. Also,

```math
\sum_x(\mu_x-\omega_x)\log r_x
=\sum_{x\lt y}f_{xy}(\log r_x-\log r_y)=0.
```

Thus $`D(\mu\Vert\pi)-D(\omega\Vert\pi)=D(\mu\Vert\omega)`$, attaining the upper bound.

### Proof: the decoder formula

For any decoder with positive row sums, put

```math
K(y\mid x)=\frac{q(x\mid y)\pi(y)/\pi(x)}{Z_q(x)}.
```

If $`X\sim\mu`$, $`Y\mid X\sim K`$, and $`\nu=\mathcal L(Y)`$, direct expansion gives

```math
D(\mu\Vert\pi)
=\mathbb E\log Z_q(X)+D(\nu\Vert\pi)
+\mathbb E_YD(\mathcal L(X\mid Y)\Vert q(\cdot\mid Y)).
\tag{12}
```

Therefore the decoder objective is at most $`\Gamma_\pi(\mu)`$. Conversely, take the reverse decoder of the optimal same-density upward coupling $`\gamma`$ constructed above:

```math
q(x\mid y)=\gamma(x,y)/\omega_y.
```

Whenever $`\gamma(x,y)>0`$, the densities $`\omega_x/\pi_x`$ and $`\omega_y/\pi_y`$ agree. Consequently

```math
Z_q(x)=\sum_y\frac{\gamma(x,y)}{\omega_y}\frac{\pi_y}{\pi_x}
=\frac{\mu_x}{\omega_x}.
```

The decoder objective is $`D(\mu\Vert\omega)`$, proving equality. ∎

## 6. Effective isotonic fitting and rational witnesses

The density $`r`$ in Theorem 3 is exactly the weighted least-squares isotonic fit of $`g_x=\mu_x/\pi_x`$, with weights $`\pi_x`$. Indeed, least-squares KKT conditions give a nonnegative active-edge flow $`f`$ with (11). Translation of a fitted vector by a small constant is feasible in both directions, so its weighted mean is preserved. Thus $`\sum_x\pi_xr_x=1`$. Rescaling an active-edge flow by the common positive value of $`r`$ gives the KL KKT multipliers.

Conversely, the KL multipliers produce the same least-squares flow. Uniqueness establishes equality of the two fits. This is an instance of classical isotonic optimality under multiple consistent losses, rather than new isotonic regression theory.

On a fitted constant-density block $`C`$,

```math
r_C=\frac{\mu(C)}{\pi(C)}.
```

Rational $`\mu,\pi`$ therefore give rational $`\omega`$. A checkable optimality witness consists of:

1. a rational probability vector $`\omega>0`$ with increasing density $`\omega/\pi`$;
2. a rational upward coupling with marginals $`\mu,\omega`$;
3. support of that coupling only on pairs with equal fitted density.

These conditions alone prove the optimality assertion, independently of how the candidate was generated. A rational flow satisfying (11) and supported on equal-density cover edges is an equivalent certificate.

The accompanying verifier generates candidates by successively finding minimum weighted-average lower ideals, and checks them with a separate exact maximum-flow construction. Its implementation uses bitmask inclusion orders; the theorem itself applies to arbitrary finite posets.

## 7. Product activities and block Gibbs identities

For the block setting let

```math
\pi_S(t)=\frac{e^{V(t)}}{\sum_{s\in S}e^{V(s)}},
\qquad V(t)=\sum_jV_j(t_j).
```

Replace the block row sums by

```math
Z_j(t)=\sum_{u\in\mathcal A_j(t)}
q_j(t_j\mid u,t_{\lt j})e^{V_j(u)-V_j(t_j)}.
\tag{13}
```

Choose forward block probabilities proportional to the summands. The proof of Theorem 1 then gives

```math
\boxed{
D(\mu\Vert\pi_S)
=\sum_j\mathbb E\log Z_j(T)
+D(\mathcal L(Y)\Vert\pi_S)
+\mathbb E_YD(\mathcal L(T\mid Y)\Vert Q).
}
\tag{14}
```

The coarsening theorem still holds because the energy increments multiply when blocks are merged. For singleton activities $`\lambda_i=e^{V_i(1)-V_i(0)}`$, the scalar insertion term becomes $`\log(1+\lambda_i b_i)`$, while the present-coordinate term remains $`\log(1-b_i)`$.

The general-poset result permits arbitrary positive reference laws. The independent block construction (13) specifically requires additive block energy; without that factorization, use the single global row sum (9) instead.

## 8. Relevance and remaining mathematical step

Theorem 1 retains the original proof's support-based mechanism while allowing exact joint decoding. The full-support example proves that joint decoding can improve the original predictable singleton optimum even when no additional insertion move is needed. Theorem 3 identifies the full-block endpoint and supplies finite rational witnesses.

This does not immediately produce a larger universal frequency bound. The law uniform on an entire family is already inclusion-increasing, so its upward entropy gain is zero. The method must be applied to nonuniform projected laws and charged against unread entropy, as in Astronage's argument.

To improve the universal constant, one still needs inequalities that express a positive block gain or a positive remainder from (3) using statistics available in the near-extremal certificate. A strict gain on a finite example is insufficient to rule out an extremal relaxation. The advertised 0.3851086 calculation already uses group insertions, so a new numerical claim must also compare against that richer constraint system.

## 9. Sources and scope of comparison

- Asaka Astronage, *A strict 38.50905% frequency bound for union-closed families*, [Hexagon 2612.00374v1](https://hexagonmath.org/2612.00374v1), especially Lemma 3.1 and Section 7.2.
- [Ordered insertion notes](https://github.com/Asaka-Astronage/frankl-union-closed/blob/main/frequency-3850905-draft/proof/ORDERED.ja.md).
- [Projection insertion notes](https://github.com/Asaka-Astronage/frankl-union-closed/blob/main/frequency-3850905-draft/proof/PROJECTION.ja.md).
- [Conditional Shearer and block-reading experiments](https://github.com/Asaka-Astronage/frankl-union-closed/blob/main/working-notes/fiber-entropy/finite-probes/shearer/PROOF.md). These experiments concern unions of two sampled members and do not by themselves provide a bound on the insertion-channel remainder (3).
- [Compression and monotone-weight identities](https://github.com/Asaka-Astronage/frankl-union-closed/blob/main/working-notes/compression-tests/identities.md).
- Alexander I. Jordan, Anja Mühlemann, and Johanna F. Ziegel, *Optimal solutions to the isotonic regression problem*, [arXiv:1904.04761](https://arxiv.org/abs/1904.04761). This is a primary-source reference for classical simultaneous isotonic optimality under consistent losses, including partial orders.

The checked project notes already contain group insertion, monotone-law minimax arguments, and two-coordinate entropy experiments. This note should be described as an explicitly derived joint-decoder/transport formulation and certificate mechanism, with a demonstrated strict local improvement. It should not be described as a new record for Frankl's conjecture or as a priority claim for the underlying isotonic machinery.
