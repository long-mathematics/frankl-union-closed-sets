# A positive tensor capacity for coupled unions

## Scope

The ordinary three-leg union tensor is too algebraically simple to use
matrix-multiplication rank machinery directly. A useful transfer of the
semidirect-sum idea must preserve the positive basis, the input law, and
the cost of matching a shared label. This note supplies:

1. An exact obstruction to the ordinary rank approach.
2. A positive, basis-dependent capacity with an entropy dual and exact
   tensor multiplicativity.
3. An exact shared-label mixing identity.
4. A proved 1% scalar benchmark, an explicit uniform-layer coupling, and a
   structured mixture consequence.
5. A precise unproved type-class statement that would be sufficient for
   a universal frequency bound of at least 0.4001.

These are derived tools and reductions, **not a proof of a universal
frequency above 0.4**. In particular, the final type-class statement is
not established by its scalar special case.

There is relevant existing context. Peng's December 3 preprint,
*Frequent elements in union-closed families via random prefixes and
coupled unions*, Theorem 9.1, proves a threshold-wise equivalence between
the union-closed frequency problem and strict entropy increase under
some coupling. Thus merely optimizing the unpenalized coupled-union
entropy does not supply a new solution. The positive capacity,
quantitative penalty, tensor identity, and shared-label accounting below
provide additional structure for investigating that optimization.

All logarithms are natural.

## 1. The ordinary union tensor diagonalizes completely

Let $`\mathcal F`$ be a finite union-closed family of size $`N`$, and let
the algebra with basis $`e_A`$, $`A\in\mathcal F`$, have multiplication
$`e_Ae_B=e_{A\cup B}`$. Its multiplication tensor is

```math
T_{\mathcal F}=\sum_{A,B\in\mathcal F}
 e_A^*\otimes e_B^*\otimes e_{A\cup B}.
```

For every $`D\in\mathcal F`$, the function
$`\chi_D(A)=\mathbf1_{A\subseteq D}`$ is multiplicative:

```math
\chi_D(A\cup B)=\chi_D(A)\chi_D(B).
```

The matrix $`Z_{D,A}=\chi_D(A)`$ is triangular with diagonal one in a
linear extension of inclusion. Hence it is invertible over every field.
The zeta transform identifies the algebra with coordinatewise
multiplication on $`\mathbb K^N`$. Equivalently,

```math
T_{\mathcal F}\simeq\sum_{j=1}^N f_j^*\otimes f_j^*\otimes f_j.
\tag{1}
```

Consequently, ordinary rank, border rank, subrank, asymptotic rank and
asymptotic subrank are all exactly $`N`$. Every normalized ordinary
asymptotic spectral point has value $`N`$. This is the classical
semilattice/Möbius algebra decomposition; it is not a new structural
theorem about those algebras.

Physical frequencies are extra marked data. If coordinate $`i`$ is not
present everywhere, define
$`D_i=\bigcup\{A\in\mathcal F:i\notin A\}`$. Then $`D_i\in\mathcal F`$
and

```math
\{A\in\mathcal F:i\notin A\}=\{A\in\mathcal F:A\subseteq D_i\}.
\tag{2}
```

Thus the absence frequency is the uniform mass of a particular marked
principal ideal. Arbitrary changes of tensor basis forget which
characters have these physical meanings.

### Positivity retains more information, but balanced scaling alone does not

Write $`M_C(A,B)=\mathbf1_{A\cup B=C}`$. Every nonzero nonnegative
rank-one summand of $`T_{\mathcal F}`$ has singleton support in its output
leg: otherwise any positive input pair would be assigned two outputs.
It follows that

```math
\mathop{\mathrm{rank}}\nolimits_+(T_{\mathcal F})
=\sum_{C\in\mathcal F}\mathop{\mathrm{rank}}\nolimits_+(M_C).
\tag{3}
```

For the full Boolean cube this is $`3^n`$, although ordinary rank is
$`2^n`$. Indeed, the nonzero part of $`M_C`$ is the tensor power of
$`\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)`$, so its
ordinary and nonnegative matrix ranks both equal $`2^{|C|}`$. For an
$`N`$-element chain, (3) equals $`2N-1`$: each nonminimal output slice is
the sum of two nonnegative rectangles and has matrix rank two.

However, imposing uniform distributions on all three tensor legs is
again trivial. If $`C=A\cup B`$ and $`A,B,C`$ all have the uniform law
on $`\mathcal F`$, then $`C\supseteq A`$ and
$`\mathbb E|C|=\mathbb E|A|`$, so $`C=A=B`$ almost surely. The only
such distribution is diagonal. Moreover, the diagonal tensor is already
a positive monomial degeneration: the weight

```math
2|C|-|A|-|B|=|A\mathbin\triangle B|
```

on union triples kills every nondiagonal triple. A useful positive
capacity must therefore retain a cost for input correlation.

## 2. A correlation-penalized capacity

Let $`P`$ be any probability law on a finite family of sets; it need not
be uniform and its support need not be union-closed. Let $`\Pi(P,P)`$
denote its self-couplings. For $`\lambda>0`$, define

```math
\Lambda_\lambda(P)
=\max_{(A,B)\sim\pi\in\Pi(P,P)}
\bigl[H(A\cup B)-\lambda I(A;B)\bigr],
```

```math
\Psi_\lambda(P)=\Lambda_\lambda(P)-H(P).
\tag{4}
```

The output alphabet is the set of possible unions, so it may be larger
than the input support. This convention is essential for conditional
laws and type classes below. For a uniform law on a union-closed family,
$`\Psi_\lambda(P)\le0`$ by the support entropy bound.

The optimization is a finite convex optimization problem in the usual
sense of maximizing a concave objective over a polytope:

```math
\Lambda_\lambda(P)
=\max_{\pi\in\Pi(P,P)}
\bigl[H(C)+\lambda H(\pi)-2\lambda H(P)\bigr],
\qquad C=A\cup B.
\tag{5}
```

### Theorem 1: exact tensor additivity

For laws $`P,Q`$ on disjoint coordinate blocks,

```math
\Lambda_\lambda(P\otimes Q)
=\Lambda_\lambda(P)+\Lambda_\lambda(Q),
\qquad
\Psi_\lambda(P\otimes Q)
=\Psi_\lambda(P)+\Psi_\lambda(Q).
\tag{6}
```

**Proof.** A product of optimal couplings gives the lower bound. For any
coupling of $`A=(A_1,A_2)`$ and $`B=(B_1,B_2)`$ with both parent laws
$`P\otimes Q`$, each marginal pair $`(A_j,B_j)`$ is an admissible
self-coupling of its component law. The output entropy is subadditive.
Also

```math
I(A_1A_2;B_1B_2)
\ge I(A_1;B_1)+I(A_2;B_2),
```

because the two coordinates of each individual parent are independent
and joint entropy is subadditive. Subtracting the nonnegative correlation
penalty proves the upper bound. Alternatively, apply subadditivity to
both entropy terms in (5). Subtracting the additive input entropy proves
the statement for $`\Psi`$. $`\square`$

## 3. An explicit positive tensor formula

Put $`\theta=\lambda/(1+\lambda)\in(0,1)`$. For positive input weights
$`x_A,y_B`$, define

```math
S_C(x,y)=\sum_{A\cup B=C}x_Ay_B.
```

The law-weighted capacity is

```math
\mathop{\mathrm{Cap}}\nolimits_{\theta,P}(T)
=\inf_{x,y>0}
\frac{\sum_C S_C(x,y)^\theta}
 {\left(\prod_A x_A^{P(A)}\prod_B y_B^{P(B)}\right)^\theta}.
\tag{7}
```

Zero-probability input states are removed. This is basis-dependent and
is not asserted to be an ordinary Strassen spectral point or to be
monotone under arbitrary tensor isomorphisms.

### Theorem 2: entropy duality

```math
(1+\lambda)\log\mathop{\mathrm{Cap}}\nolimits_{\theta,P}(T)
=\max_{\pi\in\Pi(P,P)}[H(C)+\lambda H(\pi)].
\tag{8}
```

In particular,

```math
\Psi_\lambda(P)
=(1+\lambda)\log\mathop{\mathrm{Cap}}\nolimits_{\theta,P}(T)
 -(1+2\lambda)H(P).
\tag{9}
```

**Proof.** Set $`x_A=e^{u_A},y_B=e^{v_B}`$. The logarithm of the
numerator in (7) is a nested log-sum-exp. Its finite entropy variational
formula is

```math
\log\sum_C\left(\sum_{A\cup B=C}e^{u_A+v_B}\right)^\theta
=\max_\pi\left[
H(C)+\theta H(A,B\mid C)
+\theta\mathbb E_\pi(u_A+v_B)\right],
```

where the maximum on this line is over all pair laws. Subtract the
denominator's logarithm. Minimization over $`u,v`$ imposes the two
marginal constraints $`P`$. Finite-dimensional entropy duality has no
gap; the product coupling is strictly positive on every input pair.
Finally,

```math
H(C)+\theta H(A,B\mid C)
=(1-\theta)H(C)+\theta H(A,B),
```

because the union is a deterministic function of the pair. Multiplying
by $`1+\lambda`$ gives (8). $`\square`$

Equations (6), (8) and additivity of input entropy imply exact
multiplicativity of the capacity on product laws and union tensors.

### The normalization at the requested target

For the uniform law on $`\mathcal F`$, $`H(P)=\log N`$. At
$`\lambda=1/10`$, $`\theta=1/11`$, so

```math
\Psi_{1/10}(U_\mathcal F)
=\frac{11}{10}\log\mathop{\mathrm{Cap}}\nolimits_{1/11}(T_\mathcal F)
-\frac65\log N.
\tag{10}
```

Every actual union-closed family satisfies
$`\mathop{\mathrm{Cap}}\nolimits_{1/11}(T_\mathcal F)\le N^{12/11}`$.
A sufficient, still unproved, structural assertion under the assumption
that all frequencies are at most $`p_*=4001/10000`$ would be

```math
\mathop{\mathrm{Cap}}\nolimits_{1/11}(T_\mathcal F)
\ge N^{1201/1100}.
\tag{11}
```

It would imply $`\Psi_{1/10}(U_\mathcal F)\ge(1/1000)\log N>0`$,
a contradiction. Hence (11) would yield
$`c_{\rm UC}\ge0.4001>0.4`$. The particular positive margin
$`1/1000`$ is a proposed target, not a consequence of the scalar theorem.

## 4. A proved scalar benchmark with a 1% margin

### Theorem 3

For every $`0\le p\le4001/10000`$,

```math
\Psi_{1/10}(\mathop{\mathrm{Bernoulli}}\nolimits(p))\ge\frac1{100}h(p).
\tag{12}
```

The same conclusion with both sides zero holds for a deterministic one.

**Proof.** For $`p\le27/100`$, use independent inputs. The
Chase--Lovett inequality gives

```math
H(A\lor B)-h(p)
\ge[\varphi(1-p)-1]h(p)\ge[.73\varphi-1]h(p)>.01h(p).
```

For $`.27\le p\le.4001`$, choose the explicit joint table

```math
\begin{array}{c|cc}
 &B=0&B=1\\\hline
A=0&.46&.54-p\\[0pt]
A=1&.54-p&2p-.54
\end{array}.
\tag{13}
```

The marginals are $`p`$, all entries are nonnegative, and the union has
one-probability $`.54`$. Its penalized gain is

```math
g(p)=h(.46)+\tfrac1{10}H(.46,.54-p,.54-p,2p-.54)
-\tfrac65h(p).
\tag{14}
```

On $`[.27,.3]`$, joint entropy is at least output entropy, so

```math
g(p)\ge1.1h(.46)-1.2h(.3)>.01\log2\ge.01h(p).
```

On $`[.3,.4001]`$,

```math
g'(p)=-1.2\log\frac{1-p}{p}
+ .2\log\frac{.54-p}{2p-.54}<0.
```

For the last sign, the second ratio is at most four, the first is at
least $`5999/4001`$, and $`(5999/4001)^6>4`$. Thus it suffices to check
the upper endpoint. Exact rational logarithm intervals certify

```math
g(.4001)=0.008064130757086929\ldots
>.01\log2,
```

with a surplus exceeding $`0.00113265895148`$. The accompanying verifier
checks these bounds using the atanh series and a rational tail bound.
$`\square`$

By Theorem 1, every product of these Bernoulli laws has the same 1%
relative entropy gain. **This is not a union-closed theorem:** a biased
product law is not the uniform law on its support. A uniform law on a
Boolean box has probability $`1/2`$ at each nonconstant coordinate.

## 5. A genuine uniform structured input: constant-weight layers

The scalar coupling can be lifted exactly to a uniform type class.
Let $`P_{m,r}`$ be uniform on the $`r`$-subsets of $`[m]`$. Choose an
integer $`s`$ with $`r\le s\le\min(2r,m)`$, and draw a pair uniformly
from all coordinate words with joint counts

```math
(n_{00},n_{01},n_{10},n_{11})=(m-s,s-r,s-r,2r-s).
\tag{15}
```

Permutation symmetry makes both parents exactly uniform on the
$`r`$-layer and makes the union exactly uniform on the $`s`$-layer.
The pair is uniform on a set of size

```math
E_{m,r,s}=\frac{m!}{(m-s)!(s-r)!^2(2r-s)!}.
```

Consequently,

```math
\Psi_{1/10}(P_{m,r})\ge
\log\binom ms+\frac1{10}\log E_{m,r,s}
-\frac65\log\binom mr.
\tag{16}
```

This is an exact finite statement, not an asymptotic independence
approximation. At $`(m,r,s)=(100,40,54)`$, its right-hand side is

```math
0.6322789955373761\ldots>\frac35,
```

certified using exact integer cardinalities and rational logarithm
intervals. The inputs are genuinely uniform and have every frequency
equal to $`.4`$. Their support is not union-closed, so the positive gain
is consistent with the entropy ceiling for union-closed families.

There is also an exactly certified example at the stronger target itself.
For $`(m,r,s)=(10000,4001,5400)`$, the parent law is uniform and every
frequency equals $`.4001`$. The joint counts are
$`(4600,1399,1399,2602)`$. The right side of (16) lies in the rigorous
interval

```math
80.231849092089
\;<\;\log\binom{10000}{5400}
+\frac1{10}\log\frac{10000!}{4600!\,1399!^2\,2602!}
-\frac65\log\binom{10000}{4001}
\;<\;80.231849092090.
\tag{16a}
```

Thus the tensor/type construction has a substantial verified gain for
this genuine uniform input above $`.4`$, while the general union-closed
application still requires the structural step described below.

For $`.27\le r/m\le.4001`$ and $`s=.54m`$ integral, the standard
type-class bounds
$`(m+1)^{-d}e^{mH(q)}\le|\mathcal T_q|\le e^{mH(q)}`$ give

```math
\Psi_{1/10}(P_{m,r})
\ge .01H(P_{m,r})-\frac{12}{5}\log(m+1).
\tag{17}
```

Indeed the output binary type costs at most $`2\log(m+1)`$, the joint
four-symbol type costs at most $`4\log(m+1)`$, weighted by $`1/10`$,
and the input binomial coefficient is bounded above by $`e^{mh(r/m)}`$.
Products of independent layer blocks add these bounds exactly.

## 6. Shared-output labels: an exact positive analogue of the issue

Suppose the input alphabet is partitioned by a recoverable label $`L`$,
with law $`w`$, and $`P_l`$ is the conditional input law. Couple the two
parents by first choosing the **same** label $`L`$ and then using an
arbitrary self-coupling $`\pi_l`$ of $`P_l`$. Write $`C=A\cup B`$, and
let

```math
G_l=H(C\mid L=l)-\lambda I(A;B\mid L=l)-H(P_l).
```

### Theorem 4: exact shared-label loss

For this particular assembled coupling,

```math
H(C)-\lambda I(A;B)-H(P)
=\sum_l w_lG_l-\lambda H(L)-H(L\mid C).
\tag{18}
```

**Proof.** Since each parent determines $`L`$,

```math
I(A;B)=H(L)+\sum_lw_l I(A;B\mid L=l),
```

while
$`H(P)=H(L)+\sum_lw_lH(P_l)`$ and
$`H(C)=H(L)+\sum_lw_lH(C\mid L=l)-H(L\mid C)`$.
Substitution proves the identity. $`\square`$

The output-sharing loss is exactly $`H(L\mid C)`$. Matching the input
labels additionally costs $`\lambda H(L)`$. Forgetting either term is
invalid. If the output determines the label, the former cost vanishes.
With arbitrary output overlap it is at most $`H(L)`$.

This is the useful analogy to semidirect-sum untwisting. It is an exact
positive entropy statement; it does not assert that the unrestricted
linear maps in the matrix-multiplication theorem preserve these laws.

### A proved structured-mixture consequence

If each conditional law satisfies
$`\Psi_\lambda(P_l)\ge\varepsilon H(P_l)-e_l`$, then

```math
\Psi_\lambda(P)
\ge\varepsilon H(P)
 -(\varepsilon+\lambda)H(L)-H(L\mid C)-\sum_lw_le_l
\tag{19a}
```

for the assembled conditional couplings. In particular,

```math
\Psi_\lambda(P)
\ge\varepsilon H(P)
 -(\varepsilon+1+\lambda)H(L)-\sum_lw_le_l.
\tag{19}
```

The conservative bound (19) also holds for an overlapping latent mixture,
where the input does not determine $`L`$. In that case use
$`H(P)\le H(L)+\mathbb E H(P_L)`$,
$`I(A;B)\le H(L)+\mathbb E I(A;B\mid L)`$, and
$`H(C)\ge\mathbb E H(C\mid L)`$. Recoverability is needed for the
exact identity (18), not for this conservative consequence.

At $`\lambda=.1,\varepsilon=.01`$, the label coefficient is exactly
$`1.11`$. One concrete application takes conditional laws that are
products of large constant-weight layers as in (17), possibly with
deterministic marker coordinates. The error is
$`e_l=(12/5)\sum_j\log(m_{lj}+1)`$. Therefore such a uniform
union-closed family must satisfy the structural necessary condition

```math
.01\log N\le1.11H(L)
+\frac{12}{5}\sum_lw_l\sum_j\log(m_{lj}+1).
\tag{20}
```

This is a genuine quantitative restriction on a proposed decomposition.
It gives a contradiction whenever the label entropy and type-class
errors are smaller than the left side. It does not show that every
potential extremal family admits such a decomposition.

In particular, conditioning a uniform law on a disjoint block leaves a
uniform law. If that conditional law is a product on a Boolean box,
each nonconstant bit has rate $`1/2`$, so the biased-product benchmark
cannot be applied to it. The layer blocks above avoid that mistake:
they are uniform but are not coordinate products. Deterministic marker
bits carry no conditional entropy, but their global label information
is charged in (18)--(20).

## 7. Type-class assembly and the precise missing lemma

Take $`m`$ independent copies of an arbitrary finite input law $`P`$,
and let $`L_m`$ be the empirical type of the sequence of **whole sets**.
There are at most $`(m+1)^{|\mathop{\mathrm{supp}}\nolimits P|}`$ types, so
$`H(L_m)=O(\log m)`$ for each fixed source. Conditional on a type, the
input is exactly uniform on its type class.

If couplings on these type classes satisfy

```math
\sum_lw_l\Psi_\lambda(P^{\otimes m}\mid L_m=l)
\ge\varepsilon\sum_lw_lH(P^{\otimes m}\mid L_m=l)-o(m),
\tag{21}
```

then Theorem 4 and exact tensor additivity imply
$`\Psi_\lambda(P)\ge\varepsilon H(P)`$. Indeed, the total label cost
is only $`O(\log m)`$, and
$`H(P^{\otimes m})=mH(P)`$. Divide by $`m`$ and pass to the limit.

Only typical types need satisfy the lower bound: for any type, the
diagonal coupling gives $`\Psi_\lambda\ge-\lambda H`$, and atypical
types have vanishing total contribution per copy. At a boundary
frequency $`.4001`$, the required type statement must tolerate empirical
frequencies $`.4001+o(1)`$, or be proved with a fixed small frequency
slack. It is not legitimate to assume every finite type remains below
the exact original threshold.

**The missing higher-dimensional type lemma.** Prove (21), for example
with $`\lambda=.1,\varepsilon=.001`$, whenever the original law has all
coordinate frequencies at most $`.4001`$. It is enough for the intended
application to handle original laws uniform on union-closed families.
This would imply (11) and hence $`c_{\rm UC}\ge.4001`$.

The scalar type calculation in Section 5 proves the one-bit source case.
It does not prove the general case. A type of whole set patterns retains
dependencies between physical coordinates. Separately prescribing good
binary pair couplings for each coordinate does not ensure a joint
coupling with the prescribed whole-set marginals, nor does it control
the total mutual information. A common global mixing label can match
the individual binary moments while paying an extensive correlation
cost. A useful new untwisting lemma would have to overcome precisely
this compatibility and entropy-cost problem.

## 8. Adding exact upward insertion

For a fixed ambient finite union-closed family $`\mathcal F`$, define

```math
\Lambda^\uparrow_\lambda(P)
=\max_{A,B\sim P,\,Y\supseteq A\cup B,\,Y\in\mathcal F}
[H(Y)-\lambda I(A;B)].
```

For each parent coupling with union law $`\mu_\pi`$, the exact isotonic
insertion theorem gives

```math
\Lambda^\uparrow_\lambda(P)
=\max_{\pi\in\Pi(P,P)}
[H(\mu_\pi)+\Gamma_{\mathcal F}(\mu_\pi)-\lambda I_\pi(A;B)].
\tag{22}
```

This is at least $`\Lambda_\lambda(P)`$, tensorizes exactly over product
ambient families by the proof of Theorem 1, and remains at most
$`\log|\mathcal F|`$ for uniform inputs. It is the precise way to combine
the positive capacity search with the insertion extension.

The simple power-sum formula (7) represents **exact union**, not (22).
Replacing its tensor by the support relation $`A\cup B\subseteq Y`$
would insert an extra $`\lambda H(Y\mid A,B)`$ term in the entropy dual
and would therefore be a different optimization. Equation (22) or the
direct joint convex program should be used for the upward variant.

## 9. Verification and references

`verify_tensor_capacity.py` performs:

- Exact zeta-character checks on all 121 nonempty union-closed supports
  in $`2^{[3]}`$.
- Rational logarithm enclosure certificates for the scalar 1% theorem
  and the finite 100- and 10000-coordinate layer examples. Large integer
  arguments are range-reduced and enclosed by 100-bit dyadic mantissas
  before applying the rational atanh series.
- Independent numerical primal and dual optimizations for the two-point
  cube, four-point cube and four-point chain; their objectives agree to
  better than $`10^{-8}`$, and the cube product identity is checked
  independently. These numerical diagnostics are not substitutes for
  the proofs above.

At $`\lambda=.1`$, the computed logarithmic capacities are
$`0.7214357028936386`$ for the two-point cube,
$`1.4428714057872774`$ for its square, and
$`1.4569724202407341`$ for the four-point chain. Thus the positive
capacity distinguishes two union tensors that are both ordinarily
isomorphic to the four-term diagonal tensor.

Primary sources and authoritative mathematical documentation:

- Baitian Li, *Semidirect sums of tensors and the matrix multiplication
  exponent*, Theorem 2.1, ECCC TR26-298:
  https://eccc.weizmann.ac.il/report/2026/298/download/ .
- Xuyang Peng, *Frequent elements in union-closed families via random
  prefixes and coupled unions*, Theorem 9.1:
  https://hexagonmath.org/2612.00255v1 .
- Z. Chase and S. Lovett, *Approximate union closed conjecture*,
  Corollary 3.2: https://arxiv.org/abs/2211.11689 .
- SageMath's Möbius-algebra documentation states the classical
  orthogonal-idempotent decomposition and identifies its historical
  sources, including Solomon (1967):
  https://doc.sagemath.org/html/en/reference/algebras/sage/combinat/posets/moebius_algebra.html .

The entropy dual and shared-label formulas are derived above. No claim
of a literature-level novelty search for these general information
functionals is made.
