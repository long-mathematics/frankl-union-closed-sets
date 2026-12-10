# Determinants, union entropy and finite convolution roots

Research note for review · 10 December 2026

**Status.** The general lower bound (4) below is a proposed inequality. It would imply Frankl's conjecture. The upper bound, the coupling construction, the special cases and the finite-root implication are proved here. The calculations do not establish the general conjecture. No claim of priority is intended.

Let $\mathcal F$ be a finite union-closed family on its union $U$, with $U\ne\varnothing$. We include $\varnothing$. Adding it never increases any frequency and preserves closure. Write $N=|\mathcal F|$, $n=|U|$, $`d_i=|\{A\in\mathcal F:i\in A\}|`$, $d=\max_i d_i$ and $p=d/N$. All logarithms are natural unless a base is indicated.

## 1. Which part of the extractor proof transfers?

In the [deterministic fair-extraction manuscript](https://github.com/long-mathematics/deterministic-von-neumann-fair-extractor/blob/main/notes/global-affine-constant.tex), fairness for an interval of biases glues two analytic functions. Incompatible reductions modulo two exclude rationality. Below a logarithmic capacity threshold, integer Hankel determinants tend to zero, which forces rationality.

For independent uniform $X_j\in\mathcal F$ the expected number of points missed by the union of $k$ sets is $s_k=\sum_i(1-d_i/N)^k$, where $k=0$ means no draws. Consequently
```math
\sum_{k\ge0}s_kz^k=\sum_i\frac{1}{1-(1-d_i/N)z}.
```
This function is rational regardless of Frankl's assertion. Multiplication of each $s_k$ by $N^k$ restores integrality but leaves a rational series. The same issue applies to any fixed linear statistic of the union distribution, since the probabilities of containment in principal ideals are powers and Möbius inversion recovers the distribution.

We can instead retain an integer change of basis on the whole family and optimize a determinant bound. This uses a classical finite poset identity. It does not identify the tensor capacity from the [earlier coupling notes](../tensor/frankl_tensor_methods.md) with planar logarithmic capacity.

## 2. The determinant and its optimal row normalization

Write $\mu$ for the Möbius function of the inclusion order of $\mathcal F$, given by $\mu(A,A)=1$ and $\mu(A,D)=-\sum_{A\subseteq C\subsetneq D}\mu(A,C)$ for $D\supsetneq A$. For each comparable pair put
```math
m_A(D)=|\{B\in\mathcal F:A\cup B=D\}|.
```
This is positive since $B=D$ is available. Let $f_A$ be real functions on the respective upper intervals. The dual of Lindström's determinant formula gives
```math
\det [ f_A(A\cup B)]_{A,B\in\mathcal F}
=\prod_A\sum_{D\supseteq A}\mu(A,D)f_A(D). \tag{1}
```
Indeed expand $f_A(V)=\sum_{D\supseteq V}c_{AD}$ on $V\supseteq A$ by upper Möbius inversion. The matrix in (1) is the product of the upper triangular matrix $(c_{AD})$ and the triangular zeta matrix $(\mathbf1_{B\subseteq D})_{D,B}$ of determinant one, in a linear extension of the order. Its diagonal factors are the stated sums. See [Altınışık, Sagan and Tuğlu, Theorem 3.1](https://arxiv.org/pdf/math/0406155).

Define
```math
R_A=\sum_{D\supseteq A}|\mu(A,D)|,\qquad
K_A=\sum_{D\supseteq A}\frac{\mu(A,D)^2}{m_A(D)},\qquad
\Delta(\mathcal F)=\prod_A K_A.
```

**Theorem 1.** The following inequalities hold.
```math
\frac{(\prod_A R_A)^2}{N^N}\ \le\ \Delta(\mathcal F)\ \le\ 1. \tag{2}
```

For the upper bound take $f_A(D)=\mu(A,D)/m_A(D)$. Both the diagonal factor in (1) and the squared Euclidean norm of row $A$ are $K_A$. Hadamard's inequality yields $\Delta\le\sqrt{\Delta}$ and $\Delta>0$. Equivalently, $\Delta$ is the Gram determinant of the rows after normalization to length one. The other bound follows from $R_A^2\le N K_A$ by Cauchy–Schwarz.

This choice is optimal in each row. Indeed
```math
\sup_{f_A\ne0}\frac{|\sum_D\mu(A,D)f_A(D)|^2}{\sum_D m_A(D)|f_A(D)|^2}=K_A. \tag{3}
```
For positive weights $w_B$, scale column $B$ by $\sqrt{w_B}$ and use the resulting weighted fiber sizes in (3). This gives
```math
\left(\prod_B w_B\right)\prod_A\left(\sum_{D\supseteq A}\frac{\mu(A,D)^2}{\sum_{B:A\cup B=D} w_B}\right)\le1.
```

### A proposed lower bound

The quantitative target is
```math
\boxed{\quad \Delta(\mathcal F)\ge N^{N-2d}.\quad} \tag{4}
```
It would imply $p\ge\tfrac12-\log\Delta/(2N\log N)\ge\tfrac12$. This strengthens the desired bound when $\Delta<1$. At a proper counterexample the right side of (4) is at least $N$. Neither the upper bound nor positivity alone gives (4).

Under a product on disjoint ground sets the Möbius coefficients and union-fiber sizes multiply. For sizes $N_1,N_2$ this gives $\Delta_{12}=\Delta_1^{N_2}\Delta_2^{N_1}$. Thus $-\log\Delta/N$ is additive, while the maximum frequency of a product is the larger input frequency. Products preserve (4) if both factors satisfy it. Repeating an identical factor cannot improve the normalized inequality.

### The five-cycle obstruction to the simpler bound

Take all unions of edges of the five-cycle, including the empty union. The five orbits consist of the empty set, the five edges, five consecutive triples, five four-sets, and the full set. Then $N=17$, $d=10$. The respective $R_A$ are $12,4,4,2,1$. Thus
```math
\prod_A R_A=12\cdot4^{10}\cdot2^5=402653184<410338673=17^7.
```
Consequently the tempting lower bound $\prod R_A\ge N^{N-d}$ is false. The weighted product is
```math
\Delta=\frac{466386229239929}{5997984525582336}>17^{-3}.
```
The example refutes just the simpler inequality.

## 3. Entropy and the zero intervals of the Möbius function

Take independent uniform $X,Y$ on $\mathcal F$. Set $q_A(D)=m_A(D)/N$. The entropy chain rule implies
```math
H(X\cup Y\mid X)=\frac1N\sum_A H(q_A)\ge (1-p)\log N. \tag{5}
```
For fixed $A$, observing $A\cup Y$ is equivalent to observing $Y$ off $A$. In a fixed order of the coordinates, the entropy of these retained bits is at least the sum of their chain-rule entropies conditioned on all earlier bits. Each bit is retained with probability $1-d_i/N\ge1-p$.

If all comparable pairs have $\mu(A,D)\ne0$, integrality implies $`R_A\ge |\{D:D\supseteq A\}|`$. Then $H(q_A)\le\log R_A$ and (5) yields (4) by (2). This proves the quantitative inequality in that class. This also bounds the maximum frequency from below by $1/2-\log\Delta/(2N\log N)$ in this class.

More generally, the same reasoning proves (4) whenever
```math
\sum_A H(q_A)\le\tfrac12\sum_A\log(N K_A).
```
This sufficient condition fails on the three-member chain. Its left side is $\log 3+h(1/3)$ and its right side is $3\log 3/2$, with $h$ binary entropy. The discrepancy reflects excess entropy in (5). It prevents treating the sufficient condition as a universal lemma. The three-member chain itself satisfies (4).

### A coupling with prescribed conditional unions

**Theorem 2.** For each $A$ choose any law $\beta_A$ on $D\supseteq A$ supported on $\mu(A,D)\ne0$. There is a joint law of uniform $X,Y$ with $\mathcal L(X\cup Y\mid X=A)=\beta_A$ for every $A$, satisfying
```math
H(Y\mid X)\ge\frac2N\sum_A\left[H(\beta_A)+\sum_D\beta_A(D)\log|\mu(A,D)|\right]. \tag{6}
```
Terms with zero probability are omitted. In particular, the mutual information is at most $\log N$ minus the right side. The coefficient two is sharp on the Boolean cube, using independent uniform parents and their conditional union laws.

**Proof.** For each deterministic choice of $D_A$ in the allowed support, put $f_A(D)=\mathbf1_{D=D_A}$ in (1). The determinant is nonzero. A nonzero permutation term supplies a uniform coupling with the prescribed row outputs. Mixing over independent choices of $D_A$ proves feasibility for the laws $\beta_A$.

For real parameters $u_B,v_{AD}$ use $`f_A(D)=\mathop{\mathrm{sgn}}\nolimits(\mu(A,D))e^{v_{AD}/2}`$ and scale column $B$ by $e^{u_B/2}$. Hadamard's inequality and (1) give
```math
\sum_A\log\sum_{B:\mu(A,A\cup B)\ne0} e^{u_B+v_{A,A\cup B}}-\sum_B u_B
\ge 2\sum_A\log\sum_D |\mu(A,D)|e^{v_{AD}/2}.
```
Subtract $\sum_{A,D}\beta_A(D)v_{AD}$ from both sides. By the finite Gibbs variational formula the right side is at least the numerator in (6). The infimum of the left side is the maximum of $\sum_A H(\pi_A)$ over conditional laws $\pi_A$ of $Y$ having column sums one and union laws $\beta_A$. To see exact duality, the maximum row entropy as a function of these prescribed totals is concave and upper semicontinuous by compactness of the product of simplices. Its affine majorants give the displayed infimum by concave biconjugacy, with the intercepts evaluated by row-wise log-sum-exp. This also covers boundary totals. Division by $N$ proves (6).

One can choose different targets for different rows without a repair of the second marginal. However, (6) controls the entropy cost of a coupling. It does not force its output to have entropy exceeding $\log N$.

## 4. Upward-closed families with the empty set added

**Theorem 3.** Inequality (4) holds if $`\mathcal F\setminus\{\varnothing\}`$ is upward-closed in $2^U$.

For comparison, the ordinary Frankl conclusion here is elementary. In the nonempty part of the family, adding any given point maps the sets avoiding it injectively into those containing it. If every point had degree strictly below $N/2$, each of these injections would be a bijection, since every degree is at least $(N-1)/2$. The nonempty part would then be closed under single-point deletion, an impossibility. The proof below addresses the stronger determinant estimate.

Put $S=2^n$, $r=S-N$ and $\ell=N-d$. First, in any family $R_A\ge2$ for $A\ne U$, since the diagonal and a cover contribute one each. The top has $R_U=1$. Thus (2) proves (4) whenever
```math
4^{N-1}\ge N^{2\ell}. \tag{7}
```

For $A\ne\varnothing$ all upper intervals are Boolean, so $R_A=2^{n-|A|}$ and $K_A\ge 4^{n-|A|}/N$. At the bottom, $K_\varnothing=\sum_D\mu(\varnothing,D)^2$. At least $n-\min(n,r)$ singletons survive. Every subset of those points is present, and the corresponding intervals from the bottom are Boolean. Hence $K_\varnothing\ge S/2^{\min(n,r)}$. Also $\sum_A(n-|A|)=\sum_i(N-d_i)\ge n\ell$. Multiplication gives
```math
\Delta\,N^{2d-N}\ge 2^{-\min(n,r)}(S/N)^{2\ell-1}.
```
The second sufficient test is therefore
```math
(S/N)^{2\ell-1}\ge 2^{\min(n,r)}. \tag{8}
```

We give the numerical details to make this a uniform proof. When $n\le4$ the exact enumeration in Section 7 proves (4). For $5\le n\le7$ the accompanying program checks that (7) or (8) holds for each integer pair $2\le N\le S$, $\max(1,N-S/2)\le\ell<N$. The range uses $d\le S/2$.

Suppose $n\ge8$. If $r\le S/8$, then $2\ell-1\ge S-2r-1\ge 3S/4-1$. Thus $(2\ell-1)\log(S/N)\ge(3/4-1/S)r\ge r\log 2$. This proves (8).

Otherwise $N<7S/8$. If (7) fails, $\ell>(N-1)/\log_2N\ge1$, so $2\ell-1\ge3$. This gives (8) for $N\le\sqrt S$. On $\sqrt S\le N\le7S/8$ use
```math
(2\ell-1)\log_2(S/N)\ge\left(\frac{2(N-1)}n-1\right)\log_2(S/N).
```
The right side is concave in $N$ by two differentiations. Its endpoint values are $\sqrt S-1-n/2$ and $(7S/4-2-n)\log_2(8/7)/n$, both at least $n$ for $n\ge8$. For the latter use $\log_2(8/7)>1/6$. Both endpoint inequalities hold at $n=8$ and persist by exponential growth, or by induction. This proves (8) and finishes the argument.

### Sharpness of the proposed exponent

Let $`\mathcal F=2^{[n]}\setminus\{\{1\}\}`$, $n\ge2$. Then $N=S-1$, $d=S/2$ and $2d-N=1$. At the bottom $K_\varnothing=S/2$, since Möbius inversion gives zero on sets containing 1 and the Boolean signs elsewhere. For nonempty $A$ of size $a$, all upper Möbius values have modulus one. One fiber, at $`A\cup\{1\}`$, has size $2^a-1$ and the others have size $2^a$. Hence
```math
K_A=2^{n-2a}\left(1+\frac{2^a}{S(2^a-1)}\right).
```
The factors $2^{n-2a}$ in the full cube have product one. Removing the singleton and correcting the bottom gives
```math
\frac2S\le\Delta=\frac2S\prod_{A\ne\varnothing}\left(1+\frac{2^{|A|}}{S(2^{|A|}-1)}\right)\le\frac{2e^2}S.
```
Consequently $-\log\Delta/((2d-N)\log N)\to1$. No fixed smaller positive coefficient multiplying $N-2d$ in the exponent of (4) can work for all these examples.

## 5. Rigidity in the regular case

Suppose distinct points have distinct columns in the incidence matrix and all points have a common frequency. Then $`U\setminus\{i\}\in\mathcal F`$ for each $i$. In fact the union of all members avoiding $i$ must contain every other $j$, since otherwise the column of $j$ would be contained in the equally large column of $i$. Write $`C_i=U\setminus\{i\}`$.

**Proposition.** Under these assumptions $\Delta=1$ holds exactly for the Boolean cube.

For equality, all rows $g_A(B)=\mu(A,A\cup B)/m_A(A\cup B)$ must be orthogonal. For any $D$, the rows with $A\supseteq D$ span the indicators $\mathbf1_{B\subseteq A}$ with $A\supseteq D$, by the triangular expansion in (1) with nonzero diagonal. The row $g_{C_i}$ is a nonzero multiple of $\mathbf1_{i\in B}-p$. Orthogonality therefore implies, for uniform $B$,
```math
\Pr(i\in B\mid B\subseteq D)=p\quad(i\in D\in\mathcal F).
```
Take $D$ minimal nonempty to get $p=1/2$.

For clarity pass to the family $\mathcal H$ of complements. It is intersection-closed and contains all singletons. For a uniform member $Z$ and closed $E\in\mathcal H$ the rule becomes $\Pr(i\in Z\mid E\subseteq Z)=1/2$ for $i\notin E$. Let $`\mathop{\mathrm{cl}}\nolimits(T)`$ be the intersection of the closed supersets of $T$. If there is a missing set, choose $i$ and an inclusion-minimal $T$ forcing $i$, meaning $i\notin T$ and $`i\in\mathop{\mathrm{cl}}\nolimits(T)`$. Then $|T|\ge2$. Pick distinct $a,b\in T$ and put $`E=\mathop{\mathrm{cl}}\nolimits(T\setminus\{a,b\})`$. The points $a,b,i$ all lie outside $E$ by minimality.

Conditioned on $E\subseteq Z$, these three membership bits are pairwise independent and fair. For example conditioning further on $a$ is equivalent to requiring $`\mathop{\mathrm{cl}}\nolimits(E\cup\{a\})\subseteq Z`$, and this closure contains neither $b$ nor $i$ by minimality. Conditioning on $b$ gives the other pair. But simultaneous presence of $a,b$ forces $i$. Inclusion-exclusion gives probability $1-3/2+3/4-1/4=0$ for all three bits absent. The outcome $Z=E$ contradicts this. The converse follows immediately from the Boolean fiber sizes.

This proposition concerns equality only. [Peng's regularization theorem](https://hexagonmath.org/pdf/2612.00255v1) makes regular separating families relevant to the general frequency question. It does not give a lower bound on their determinants.

## 6. A different transfer using the probability generating function

[Alderliefste, Proposition 9.2](https://hexagonmath.org/pdf/2612.00261v1) gives a sufficient condition via infinite divisibility under union and association. The following implication needs one root of specified order.

**Theorem 4.** Suppose the uniform law on $\mathcal F$ is the law of the union of $k$ independent sets with the same distribution $\nu$. If
```math
(43/36)^k\ge N,
```
then for every minimal nonempty $R\in\mathcal F$ the map $X\mapsto X\cup R$ is injective on $`\{X\in\mathcal F:R\not\subseteq X\}`$. In particular at least half the members contain all of $R$.

**Proof.** Every atom of $\nu$ is in $\mathcal F$ because all $k$ draws can be equal. Put $u(A)=\nu(A)/\nu(\varnothing)$ and $`b(X)=|\{A\in\mathcal F:A\subseteq X\}|`$. The probability that the union is empty gives $\nu(\varnothing)^k=1/N$. The probability that the union is contained in $X$ then gives $\sum_{A\subseteq X}u(A)=b(X)^{1/k}$. In particular $u(\varnothing)=1$ and $u(R)=2^{1/k}-1$.

Form the nonnegative polynomial
```math
B_X(z)=\sum_{A_1\cup\cdots\cup A_k=X}z^{|\{j:A_j\ne\varnothing\}|}\prod_j u(A_j).
```
We have $B_X(1)=1$ and
```math
\sum_{Z\subseteq X} B_Z(z)=[1+z(b(X)^{1/k}-1)]^k.
```
All set indices in these sums belong to $\mathcal F$.

Fix $Y\supseteq R$. Each tuple producing $X\ne Y$ with $X\cup R=Y$ has no slot equal to $R$. Replace any nonempty selection of its empty slots by $R$. This produces $Y$ and all such new tuples are distinct, since replacing every occurrence of $R$ by the empty set recovers the original tuple, the selection and $X$. For a tuple with $L$ nonempty slots the weight multiplier summed over the selections is $(1+u(R))^{k-L}-1$. Consequently
```math
\sum_{X\ne Y:\ X\cup R=Y}[2B_X(2^{-1/k})-1]\le B_Y(1)=1.
```
If there are at least two summands, one has $B_X(2^{-1/k})\le 3/4$. Regard $B_X$ as the probability generating function of $L$ conditional on union $X$. Jensen's inequality gives $\mathbb E[L\mid X]\ge k\log_2(4/3)$. A second application gives
```math
(16/9)^k\le B_X(4)\le[1+4(b(X)^{1/k}-1)]^k.
```
It follows that $b(X)\ge(43/36)^k$, impossible because $b(X)<N$. This proves the injection.

Evaluating at any $s>1$ instead of 4 gives the base $1+(s^\alpha-1)/s$, where $\alpha=\log_2(4/3)$. Optimizing at $s=(1-\alpha)^{-1/\alpha}$ improves $43/36$ to $1+\alpha(1-\alpha)^{(1-\alpha)/\alpha}$.

**Limits.** The existence of a root is a real restriction. In fact the unique candidate law is the Möbius inverse of $(b(X)/N)^{1/k}$, and some entries can be negative. In the five-element lattice consisting of the empty set, the three two-sets and the full three-set, the square-root candidate at the top is $(\sqrt5+2-3\sqrt2)/\sqrt5<0$. Nor does a third root alone imply the stronger assertion about every minimal member. On $`\{\varnothing,12,3,23,123\}`$, writing $12$ for $`\{1,2\}`$ and so on, a third root is proportional in that order to
```math
(1,\ 2^{1/3}-1,\ 2^{1/3}-1,\ 3^{1/3}-2^{1/3},\ 5^{1/3}+1-3^{1/3}-2^{1/3}).
```
The last entry is positive since $5^{1/3}>1.709$, $3^{1/3}<1.443$ and $2^{1/3}<1.260$. The displayed weights sum to $5^{1/3}$ and their principal ideal sums cube to the corresponding ideal sizes. Only two of the five members contain $12$. The family still satisfies Frankl's conjecture.

## 7. Exact checks and open direction

Run `python3 frankl_determinant_check.py --cyclic` with Python 3.10 or later. The script uses integer arithmetic and rational products. It generates families from the bottom and top by adjoining generators and taking unions, with relabelings removed in the first census. Every target can be obtained this way by successively adjoining its own members. The cyclic test adjoins whole rotation orbits and counts labeled families invariant under one fixed cycle, without quotienting by other permutations. Thus the last three rows use a different counting convention.

| Points | Scope | Families | Failures of $\prod R_A\ge N^{N-d}$ | Failures of (4) |
|---:|---|---:|---:|---:|
| 1 | Up to relabeling | 1 | 0 | 0 |
| 2 | Up to relabeling | 3 | 0 | 0 |
| 3 | Up to relabeling | 14 | 0 | 0 |
| 4 | Up to relabeling | 165 | 0 | 0 |
| 5 | Up to relabeling | 14,480 | 1 | 0 |
| 6 | Fixed cycle | 99 | 0 | 0 |
| 7 | Fixed cycle | 389 | 3 | 0 |
| 8 | Fixed cycle | 28,527 | 4 | 0 |

The first five counts agree with [OEIS A108798](https://oeis.org/A108798). The separate tests of (7) and (8) for dimensions five through seven range over integer pairs and require no family enumeration. None of these computations proves (4) in arbitrary dimension.

The first follow-up would be to attack (4) on separating regular families containing the empty set. Adding the empty set to a regular family, if necessary, preserves regularity. To falsify the stronger claim one can look for a family with $2d>N$ and an unusually small determinant. A counterexample to (4) need not be a counterexample to Frankl. The one-deleted-singleton calculation explains why even a proof in a near-Boolean regime must retain the leading coefficient in the exponent.
