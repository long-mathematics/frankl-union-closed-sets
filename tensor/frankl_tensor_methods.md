# Tensor methods toward a union-closed frequency bound above 0.4

Research assessment and proved auxiliary results — 4 December 2026

## Status and recommendation

The tensor suggestion leads to concrete additions to our approach: a positive tensor capacity with an exact entropy dual, an exact accounting rule for shared block labels, and simultaneous Boolean and union-triangle constraints. These are useful because they retain data discarded by a scalar posterior relaxation.

**No universal frequency bound above 0.4 is proved here.** The concrete target remains

```math
c_{\rm UC}\ge p_*=\frac{4001}{10000}=0.4001.
```

The strongest direction is to seek a positive version of shared-block assembly which preserves the actual input law and controls the information needed to align blocks. The capacity below supplies an objective and a precise target. A joint marked-moment hierarchy supplies constraints with which to test proposed assembly rules.

Two tempting shortcuts fail: the ordinary union tensor is algebraically diagonal, and tensor powers do not improve the fully optimized controlled-coupling entropy gain per copy. These facts do not rule out better finite certificates or a successful new structural theorem.

All entropies and logarithms in this report use natural logarithms. The accompanying proof archive contains full derivations and executable checks. The statements below are derived results for this investigation; no claim of literature priority is made for the general information-theoretic or algebraic ingredients.

## 1. What can be borrowed from the matrix-multiplication work?

The relevant ingredient in the recent upper-bound proof is separation of tensor blocks that have distinct input modes but a shared output mode. Li's untwisting formulation permits nontrivial isomorphisms on that shared mode and obtains an asymptotic restriction with subexponential overhead. The original proof also expresses fixed-frequency block counting through a shared-leg entropy inequality. [1, 2]

This suggests retaining the compatibility between local constructions when they are assembled. In the union-closed problem, however, the output mode is a probability space with a distinguished nonnegative basis, coordinate observables, and a uniform law. General linear maps, Fourier cancellation, and changes of basis do not automatically preserve those objects.

A transfer therefore needs a positive, law-preserving statement, together with a cost for coordinating block labels. Section 4 gives an exact information-theoretic accounting identity of this kind.

## 2. Two rigorous obstructions to a direct transfer

### 2.1 The ordinary union tensor forgets the frequency problem

Let $`\mathcal F`$ be union-closed and $`N=|\mathcal F|`$. Its algebra has basis $`e_A`$ and multiplication $`e_Ae_B=e_{A\cup B}`$. For every $`D\in\mathcal F`$, the character

```math
\chi_D(A)=\mathbf1_{\{A\subseteq D\}}
```

satisfies

```math
\chi_D(A\cup B)=\chi_D(A)\chi_D(B).
```

In an inclusion-compatible ordering, the character matrix is triangular with diagonal one. It is invertible over every field. Thus the union multiplication tensor is isomorphic to

```math
\Delta_N=\sum_{j=1}^N f_j^*\otimes f_j^*\otimes f_j.
```

Ordinary rank, border rank, subrank, asymptotic rank, and asymptotic subrank all equal $`N`$. Ordinary normalized asymptotic spectral points have value $`N`$ as well. This is the classical semilattice/Möbius-algebra decomposition. [3]

The frequency information is in the distinguished characters and the original uniform state. For a coordinate $`i`$ which is sometimes absent, let

```math
D_i=\bigcup\{A\in\mathcal F:i\notin A\}.
```

Then $`D_i\in\mathcal F`$ and

```math
\{A:i\notin A\}=\{A:A\subseteq D_i\}.
```

Consequently, absence frequency is the uniform mass of a particular marked principal ideal. An arbitrary tensor isomorphism does not retain that marking.

Nonnegative rank sees more: it equals $`3^n`$ for the union tensor of $`2^{[n]}`$, and $`2N-1`$ for an $`N`$-element chain. But uniform scaling on all three modes is still degenerate. If $`A,B,C`$ have the same uniform law and $`C=A\cup B`$, then $`C\supseteq A`$ and equality of expected cardinalities force $`C=A=B`$ almost surely. This is why the capacity below charges input correlation.

### 2.2 Optimized controlled-coupling entropy is exactly additive

For a finite set law $`P`$, fix $`0\le\rho\le1`$. Let

```math
G_\rho(P)=\max_J H(A\cup B)-H(P),
```

where $`J`$ is a symmetric self-coupling satisfying

```math
0\le\mathop{\mathrm{Cov}}\nolimits_J(f(A),f(B))
\le\rho\mathop{\mathrm{Var}}\nolimits_P(f)
\quad\text{for every real }f.
```

For independent sources on disjoint coordinate sets,

```math
\boxed{G_\rho(P\otimes Q)=G_\rho(P)+G_\rho(Q).}
```

For the upper bound, project any product-source coupling to each factor and use output entropy subadditivity. Each projection retains the same covariance inequalities. For the lower bound, take independent maximizing couplings. Their reversible Markov operators have nonconstant eigenvalues in $`[0,\rho]`$, and a tensor product retains that bound.

The identity remains true for conditionally iid couplings, and for the optimized ordinary sequential entropy floor with bicausal parent transitions, including optimization over reading orders.

Thus arbitrary cross-copy couplings do not produce a better value per copy of this fully optimized functional. A higher-order certificate may still reveal a better lower bound on its one-copy value. These are different assertions.

## 3. A positive tensor capacity that retains the law

For any finite source $`P`$, define

```math
\Lambda_\lambda(P)
=\max_{\pi\in\Pi(P,P)}
\{H(A\cup B)-\lambda I(A;B)\},
\qquad
\Psi_\lambda(P)=\Lambda_\lambda(P)-H(P),
\quad\lambda>0.
```

Here the output alphabet includes every possible union, even when it is not in the input support.

For $`P=U_{\mathcal F}`$ with $`\mathcal F`$ union-closed,

```math
\Psi_\lambda(P)\le0,
```

because $`A\cup B`$ takes at most $`N`$ values. A positive lower bound under the hypothesis $`p_i\le0.4001`$ would therefore give the desired contradiction.

This formulation belongs to the broader coupling approach. Peng's Theorem 9.1 proves, at each threshold up to $`1/2`$, equivalence between the universal union-closed frequency statement and strict unpenalized entropy increase for every nonconstant law below that threshold. Merely restating the existence of an improving coupling does not solve the problem. [4]

The useful additional structure here is an explicit dual and exact accounting for correlation.

### 3.1 Exact tensorization

```math
\boxed{\Psi_\lambda(P\otimes Q)
=\Psi_\lambda(P)+\Psi_\lambda(Q).}
```

Product optimal couplings give one direction. For the reverse direction,

```math
H(C_1,C_2)\le H(C_1)+H(C_2),
```

and, because each parent has product law,

```math
I(A_1A_2;B_1B_2)
\ge I(A_1;B_1)+I(A_2;B_2).
```

Subtracting the penalty gives the result.

### 3.2 The capacity formula

Put $`\theta=\lambda/(1+\lambda)`$. For positive weights $`x_A,y_B`$, set

```math
S_C(x,y)=\sum_{A\cup B=C}x_Ay_B,
```

```math
\mathop{\mathrm{Cap}}\nolimits_{\theta,P}(T)
=\inf_{x,y>0}
\frac{\sum_C S_C(x,y)^\theta}
{\left(\prod_A x_A^{P(A)}
       \prod_B y_B^{P(B)}\right)^\theta}.
```

Then

```math
\boxed{
\Psi_\lambda(P)
=(1+\lambda)\log\mathop{\mathrm{Cap}}\nolimits_{\theta,P}(T)
-(1+2\lambda)H(P).
}
```

To derive this, write $`x_A=e^{u_A}`$, $`y_B=e^{v_B}`$. The nested log-sum-exp identity gives

```math
\log\sum_C S_C^\theta
=\max_\pi
\{H(C)+\theta H(A,B\mid C)
+\theta\mathbb E_\pi(u_A+v_B)\}.
```

Subtract the denominator's logarithm and minimize over $`u,v`$. The two marginal constraints are imposed by these dual variables. Since $`C`$ is determined by $`(A,B)`$, multiplication by $`1+\lambda`$ produces

```math
\max_{\pi\in\Pi(P,P)}
\{H(C)+\lambda H(A,B)\}.
```

Subtracting $`(1+2\lambda)H(P)`$ yields the formula. Finite entropy duality has no gap; the product input coupling is strictly positive on every pair of positive-probability states.

This is a basis-dependent positive capacity, not an ordinary tensor spectral point. Its exact multiplicativity follows from the entropy formula. It can distinguish union tensors which have identical ordinary rank invariants.

### 3.3 An explicit target sufficient for $`0.4001`$

At $`\lambda=1/10`$, $`\theta=1/11`$, uniform input gives

```math
\Psi_{1/10}(U_{\mathcal F})
=\frac{11}{10}\log\mathop{\mathrm{Cap}}\nolimits_{1/11}(T_{\mathcal F})
-\frac65\log N.
```

Union closure imposes

```math
\mathop{\mathrm{Cap}}\nolimits_{1/11}(T_{\mathcal F})\le N^{12/11}.
```

A precise proposed structural target is

```math
\boxed{
p_i\le0.4001\text{ for every }i
\quad\Longrightarrow\quad
\mathop{\mathrm{Cap}}\nolimits_{1/11}(T_{\mathcal F})
\ge N^{1201/1100}.
}
```

It would give $`\Psi_{1/10}\ge10^{-3}\log N>0`$, a contradiction. **This implication is unproved.** The exponent and the $`10^{-3}`$ margin are proposed quantitative targets, not consequences of the next benchmark.

### 3.4 A certified scalar margin beyond $`0.4`$

For every $`0\le p\le0.4001`$,

```math
\boxed{
\Psi_{1/10}(\mathop{\mathrm{Bern}}\nolimits(p))\ge0.01h(p).
}
```

For $`0.27\le p\le0.4001`$, use the explicit table

| | $`B=0`$ | $`B=1`$ |
|---|---:|---:|
| $`A=0`$ | $`0.46`$ | $`0.54-p`$ |
| $`A=1`$ | $`0.54-p`$ | $`2p-0.54`$ |

Both marginal probabilities equal $`p`$, and the union has probability $`0.54`$. Its penalized gain is

```math
g(p)=h(0.46)
+0.1H(0.46,0.54-p,0.54-p,2p-0.54)-1.2h(p).
```

On $`[0.3,0.4001]`$ this decreases, and rational logarithm enclosures certify

```math
g(0.4001)=0.008064130757086929\ldots
>0.01\log2.
```

On $`[0.27,0.3]`$, use $`H(A,B)\ge H(A\cup B)`$. Below $`0.27`$, independent inputs and the Chase–Lovett inequality give a larger margin. [5] The full proof and exact logarithm certificates are in the archive.

Tensorization proves the corresponding $`1\%`$ bound for product sources. A biased Bernoulli product is not uniform on its support, so this by itself says nothing contradictory about a union-closed family.

### 3.5 A genuinely uniform finite example

Let $`P_{m,r}`$ be uniform on the $`r`$-subsets of $`[m]`$. Choose the pair uniformly among joint coordinate words with counts

```math
(n_{00},n_{01},n_{10},n_{11})
=(m-s,s-r,s-r,2r-s).
```

For $`r\le s\le\min(2r,m)`$, both parents are exactly uniform on the $`r`$-layer and the union is exactly uniform on the $`s`$-layer. Hence

```math
\Psi_{1/10}(P_{m,r})\ge
\log\binom ms
+\frac1{10}\log\frac{m!}{(m-s)!(s-r)!^2(2r-s)!}
-\frac65\log\binom mr.
```

At $`(m,r,s)=(100,40,54)`$, exact logarithm enclosures give a gain greater than $`3/5`$ nat; its value is approximately $`0.6322789955373761`$.

There is also an exact uniform benchmark strictly above $`0.4`$:

```math
(m,r,s)=(10000,4001,5400).
```

Every parent-coordinate frequency is exactly $`0.4001`$, the joint counts are $`(4600,1399,1399,2602)`$, and rational logarithm enclosures certify

```math
\boxed{
80.231849092089
<
H(A\cup B)-0.1I(A;B)-H(A)
<
80.231849092090.
}
```

These layers are not union-closed. Their role is to show that the construction works on a uniform correlated source, not only on biased independent bits. For $`0.27\le r/m\le0.4001`$ and $`s=0.54m`$ integral, type-class bounds give

```math
\Psi_{1/10}(P_{m,r})
\ge0.01H(P_{m,r})-\frac{12}{5}\log(m+1).
```

## 4. Exact shared-label assembly and its cost

Partition the input support by a label $`L`$ which each parent determines. Let $`P_l`$ be the conditional input law and $`w_l=\Pr(L=l)`$. Choose the same label for both parents and then use a self-coupling within $`P_l`$. Put $`C=A\cup B`$ and

```math
G_l=H(C\mid L=l)-\lambda I(A;B\mid L=l)-H(P_l).
```

Then the assembled coupling satisfies the exact identity

```math
\boxed{
H(C)-\lambda I(A;B)-H(P)
=\sum_lw_lG_l-\lambda H(L)-H(L\mid C).
}
```

The proof follows from

```math
I(A;B)=H(L)+\mathbb E I(A;B\mid L),
```

and the chain rules for $`H(P)`$ and $`H(C)`$.

There are two distinct costs. Correlating the parents' labels costs $`\lambda H(L)`$. The label information that cannot be recovered from the union costs $`H(L\mid C)`$. The latter vanishes when output supports identify the block and can be as large as $`H(L)`$ when outputs overlap.

If block gains satisfy

```math
G_l\ge\varepsilon H(P_l)-e_l,
```

then

```math
\Psi_\lambda(P)\ge
\varepsilon H(P)-(\varepsilon+\lambda)H(L)
-H(L\mid C)-\sum_lw_le_l,
```

and therefore

```math
\Psi_\lambda(P)\ge
\varepsilon H(P)-(1+\lambda+\varepsilon)H(L)
-\sum_lw_le_l.
```

For the $`1\%`$ benchmark with $`\lambda=0.1`$, the worst-case label coefficient is $`1.11`$. Products of large constant-weight layers provide actual block laws to which this bound applies, with explicit logarithmic errors. This is a quantitative obstruction to a uniform union-closed family admitting too economical a decomposition into those blocks.

For $`m`$ independent copies of a fixed finite source, the empirical type of the whole input sets has only polynomially many values, so its entropy is $`O(\log m)`$. If an extensive block gain can be proved on typical whole-pattern type classes, the displayed assembly identity amortizes the label cost.

**The missing step is the block gain.** A whole-pattern type class retains dependencies between physical coordinates. Good one-bit tables cannot be assigned independently without checking that they produce the prescribed whole-set marginals and without charging their total mutual information. Tensorization does not manufacture such a compatible construction.

## 5. Simultaneous Boolean consistency is stronger than covariance

For Boolean signals $`B_1,\ldots,B_d`$ defined on one probability space, set $`S=\sum_iB_i`$. Since $`S`$ is integer,

```math
(S-k)(S-k-1)\ge0
```

for every integer $`k`$. Thus

```math
\boxed{
2\sum_{i\lt j}\mathbb E B_iB_j
-2k\sum_i\mathbb E B_i+k(k+1)\ge0.
}
```

For three means equal to $`2/5`$, this forces

```math
\mathbb E B_1B_2+\mathbb E B_1B_3+\mathbb E B_2B_3\ge\frac15.
```

The hypothetical pair data $`\mathbb E B_iB_j=1/25`$ pass every two-bit probability test and have covariance matrix with diagonal $`6/25`$, off-diagonal $`-3/25`$, and eigenvalues $`0,9/25,9/25`$. Nevertheless,

```math
\Pr(000)+\Pr(111)
=1-\sum_i\mathbb E B_i+\sum_{i\lt j}\mathbb E B_iB_j
=-\frac2{25}.
```

This is an exact certificate of nonrealizability beyond PSD.

At full finite scope, all joint Boolean moments are characterized by nonnegative cylinder probabilities

```math
\sum_{T\subseteq N}(-1)^{|T|}y_{P\cup T}\ge0,
\qquad y_S=\mathbb E\prod_{i\in S}B_i,
```

for disjoint $`P,N`$. These conditions can also be imposed within each shared-prefix fiber. Conditional means need not obey the original unconditional frequency cap.

There is an equivalent completely positive literal lift. For

```math
z(b)=(1,1-b_1,b_1,\ldots,1-b_d,b_d),
```

a matrix $`M`$ equals $`\mathbb E[z(B)z(B)^T]`$ precisely when it is completely positive, $`M_{00}=1`$, each complementary literal pair sums to the constant column, and each complementary cross-entry is zero. The nonnegative factors are then forced to be scaled Boolean atoms.

The archive also gives a five-history Horn-matrix witness: a valid globally $`0.53`$-controlled pair coupling can fail complete positivity. This distinction matters. Complete positivity is required for common nonnegative feature moments or conditionally iid extensions; it is not a requirement on every legitimate two-parent coupling.

## 6. Three overlapping unions add operation-specific constraints

Let $`A,B,C`$ be independent copies of one set law and put

```math
U=A\cup B,\qquad V=B\cup C,\qquad W=C\cup A.
```

Their pairwise unions coincide. In a single coordinate, write the parent absence bits as $`a,b,c`$, so the output absence bits are $`u=ab,v=bc,w=ca`$. Then

```math
uv=uw=vw=uvw.
```

The allowed output patterns are

```math
000,\quad100,\quad010,\quad001,\quad111.
```

The three complements have equal pairwise intersections: the sunflower relation, allowing repeated sets or empty petals. This is a support identity; a theorem forcing distinct sunflowers does not itself yield a frequency improvement.

More generally, let

```math
q_S=\Pr(A\cap S=\varnothing),
\qquad \chi_S(X)=\mathbf1_{\{X\cap S=\varnothing\}}.
```

For all coordinate sets $`I,J,K`$,

```math
\boxed{
\mathbb E[\chi_I(U)\chi_J(V)\chi_K(W)]
=q_{I\cup K}q_{I\cup J}q_{J\cup K}.
}
```

Group the avoidance requirements by parent and use independence. This couples all three output profiles through one common input moment function.

For parents conditionally iid given a shared label, the right side is the expectation of the product of the three conditional moments. Multiplying their unconditional averages would be incorrect.

### An entropy inequality charging alignment information

Independent parents also satisfy

```math
\boxed{
I(U;V)+I(U;W)+I(A;B\mid U)\le H(U).
}
```

Data processing gives $`I(U;V)\le I(U;B)`$ and $`I(U;W)\le I(U;A)`$. Independence of $`A,B`$ gives

```math
I(U;A)+I(U;B)=H(U)-I(A;B\mid U).
```

For conditionally independent parents given $`L`$, the valid unconditional inequality becomes

```math
I(U;V)+I(U;W)+I(A;B\mid U,L)
\le H(U)+I(U;L).
```

Thus shared alignment information must be charged. For arbitrary joint parents the archive proves the corresponding bound with the dual total correlation

```math
\mathop{\mathrm{DTC}}\nolimits(A,B,C)
=H(AB)+H(AC)+H(BC)-2H(ABC).
```

These inequalities constrain simultaneous constructions. They do not imply an entropy increase by themselves.

## 7. What a meaningful joint-state certificate must retain

On $`\mathbb R^{\mathcal F}`$, keep the uniform trace $`\tau=\mathop{\mathrm{Tr}}\nolimits/N`$, coordinate projections

```math
P_i e_A=\mathbf1_{\{i\in A\}}e_A,
```

and the positive union map $`V(e_A\otimes e_B)=e_{A\cup B}`$. They satisfy

```math
P_iV=V(P_i\otimes I+I\otimes P_i-P_i\otimes P_i).
```

Full joint coordinate atoms have rank zero or one, encoding the uniform input rather than an arbitrary weighted visible law. Partial atoms count trace fibers. Reading orders must share the same overlapping atomic masses.

A finite investigation should retain these data simultaneously with Boolean moment cuts, the three-union identities, and valid entropy budgets. With the input moment function fixed, triangle consistency can be tested by an atom LP on at most $`5^d`$ patterns for $`d`$ marked coordinates. If the input moments are unknown, the triangle equations are cubic; naming the products does not make the problem linear.

There is a decisive limitation to acknowledge: the cited paper's visible signal obstruction is already an actual rational probability law. Such a law automatically passes Boolean and completely positive moment tests. Its uniform union-closed lifting can introduce private encoding coordinates. A successful universal argument must enforce the frequency cap on those coordinates too, or prove a structural inequality that charges their information and uniform counting cost. [6]

Adding positivity cuts without this global requirement does not break the existing obstruction.

The gap is explicit for the paper's particular lift. If visible atom $`a`$ has multiplicity $`k_a`$, total multiplicity is $`N`$, and $`j`$ indexes a private bit in its ordered block, direct counting gives

```math
p_{\rm priv}(a,j)
=1-\mu(X\subsetneq a)-\frac jN,
\qquad 1\le j\le k_a-1.
```

If a minimal visible atom is duplicated, its first private bit has frequency $`1-1/N`$. For example, the two-bit cube with visible multiplicities $`(9,6,6,4)`$ has both visible frequencies equal to $`0.4`$. This lift is a uniform union-closed family of 25 sets, but one private coordinate has frequency $`24/25=0.96`$. The verifier checks the full construction and all 625 unions. This diagnoses that specific lift; it is not a theorem about all possible uniformizations.

## 8. Priority for the next theorem

The best concrete target is a positive shared-block theorem with the following properties:

1. Both parents retain the exact uniform family law.
2. Couplings on blocks satisfy a common set of coordinate and union constraints.
3. Total correlation and output-label ambiguity are charged by the identity in Section 4.
4. The net gain is extensive, for example at least $`10^{-3}\log N`$, under $`p_i\le0.4001`$.

The scalar $`1\%`$ certificate and uniform-layer construction show available local slack. The joint-moment and triangle constraints identify compatibility requirements that must accompany that slack. The capacity dual gives a concrete target for a symbolic or computer-assisted certificate.

One may also combine this search with the exact upward-insertion functional from the previous investigation:

```math
\max_\pi\{H(\nu_\pi)+\Gamma_{\mathcal F}(\nu_\pi)
-\lambda I_\pi(A;B)\}.
```

It remains bounded by $`\log N`$ for uniform union-closed input and tensorizes over product ambient families. The simple power-sum capacity above describes exact union, so it should not be silently reused for arbitrary upward insertion; the resulting entropy dual would contain an extra conditional entropy term.

The work completed here supplies valid constructions, exact costs, and stronger consistency tests. The dimension-independent structural theorem connecting them remains open.

## Verification and accompanying files

The proof archive contains the three detailed notes, their three verifier scripts, this report, a requirements file, and validation output.

The exact checks cover zeta-character diagonalization on the nonempty union-closed supports of $`2^{[3]}`$, rational logarithm certificates for the scalar and uniform-layer gains, Boolean infeasibility and sharpness, the Horn separation, preservation of global correlation control on a tensor product, all 512 triangle moments for each of two finite laws, and the entropy identities.

Independent numerical primal and dual capacity optimizations on small examples provide diagnostics of normalization and tensor multiplicativity. They are distinguished from the rational proof certificates.

## Primary references

1. Baitian Li, *Semidirect sums of tensors and the matrix multiplication exponent*, ECCC TR26-298, Theorem 2.1. https://eccc.weizmann.ac.il/report/2026/298/download/
2. OpenAI, *An Upper Bound of 9/4 for the Matrix Multiplication Exponent*, 2 October 2026, Proposition 3.1 and the shared-leg entropy corollary. https://github.com/openai/math/blob/main/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex
3. SageMath, *Möbius algebras*, documentation of the classical orthogonal-idempotent decomposition and its sources. https://doc.sagemath.org/html/en/reference/algebras/sage/combinat/posets/moebius_algebra.html
4. Xuyang Peng, *Frequent elements in union-closed families via random prefixes and coupled unions*, Hexagon 2612.00255v1, Theorem 9.1. https://hexagonmath.org/2612.00255v1
5. Zachary Chase and Shachar Lovett, *Approximate union closed conjecture*, arXiv:2211.11689. https://arxiv.org/abs/2211.11689
6. Asaka Astronage, *A strict 38.50905% frequency bound for union-closed families*, Hexagon 2612.00374v1, especially Section 7. https://hexagonmath.org/2612.00374v1
