# Tensor powers, positive gluing, and joint history consistency

Research note, 4 December 2026.

The relevant lesson from tensor methods is to preserve the structure of
shared modes when combining local pieces. In a probability problem the
shared mode carries a positive cone, a uniform state, coordinate labels,
and a pointwise multiplication algebra. Ordinary tensor isomorphisms do
not preserve these automatically.

This note proves an exact limit on tensor amplification of the controlled
coupling method, and then gives genuine additional constraints for gluing
marked histories into one probability law. It does not establish a new
universal union-closed frequency bound. The missing step toward a bound
above 0.4 is stated explicitly in Section 7.

## 1. Controlled-coupling entropy is exactly additive

Let mu be a probability law on a finite family of sets. For 0<=rho<=1,
let C_rho(mu) consist of symmetric joint laws J of (A,B), each marginal
mu, such that

```math
0\le\mathop{\mathrm{Cov}}\nolimits_J(f,f)
\le\rho\mathop{\mathrm{Var}}\nolimits_\mu f\qquad\text{for all real }f.
```

Define

```math
F_\rho(\mu)=\max_{J\in\mathcal C_\rho(\mu)}H(A\cup B),
\qquad
G_\rho(\mu)=F_\rho(\mu)-H(\mu).
```

One may instead restrict to completely positive couplings, namely mixtures
of conditionally iid laws $`J=\sum_t w_t\nu_t\nu_t^T`$. The statements
below hold for either choice of coupling class.

**Theorem 1.** For independent laws on disjoint coordinate sets,

```math
\boxed{G_\rho(\mu\otimes\nu)=G_\rho(\mu)+G_\rho(\nu).}
\tag{1}
```

**Proof, upper bound.** Project any admissible coupling of the product
law onto each factor. Both projected couplings retain the same covariance
bounds, because a function on one factor is also a function on the product.
Complete positivity, when required, is also preserved by marginalization.
The two union outputs satisfy

```math
H(Z_1,Z_2)\le H(Z_1)+H(Z_2)
\le F_\rho(\mu)+F_\rho(\nu).
```

Subtract H(mu tensor nu)=H(mu)+H(nu).

**Proof, lower bound.** Take optimal couplings independently in the two
factors. The associated reversible Markov operators have eigenvalue 1 on
constants and all other eigenvalues in [0,rho]. Their tensor product has
the same property: a nonconstant eigenvalue is either an eigenvalue from
one factor or a product of two nonconstant eigenvalues. The largest bound
is rho, not rho squared. Thus the product coupling is admissible and its
output entropies add. Tensor products preserve complete positivity. QED.

In particular,

```math
G_\rho(\mu^{\otimes m})=mG_\rho(\mu).
```

Independent tensor powers and product catalysts cannot increase the
optimized gain per copy. This is a limit on amplification of the fully
optimized functional. It does not prevent a better finite-dimensional
certificate from finding more of that functional's value.

For a uniform law on N sets there is a further exact observation:
G_1(mu_F)=0 if and only if F is union-closed. Closure bounds output entropy
by log N, and identical parents attain equality. Conversely, if distinct
A,B belong to F but C=A union B does not, use the identity coupling on all
other atoms and put mass 1/(2N) on each entry of the two-by-two {A,B} block.
This coupling is completely positive. Its union has masses 1/(2N) at A
and B, 1/N at C, and 1/N at every other original atom. Its entropy is
log N+(log 2)/N. Thus the unrestricted optimizer detects nonclosure
exactly; obtaining a useful lower bound for it from a frequency hypothesis
remains the substantive problem.

### The ordinary sequential entropy floor is also additive

Fix a reading order. A coupling is bicausal here if, conditional on both
parent prefixes, the next bit on each side still has its own one-sided
conditional probability. Let S_rho(mu) be the largest value of

```math
\sum_i H((A\cup B)_i\mid A_{\lt i},B_{\lt i})-H(\mu)
```

over bicausal globally rho-controlled couplings. The weighted covariance
matrix formulation in the previous note describes this feasible class.

For a product parent law, projecting a bicausal coupling onto one factor
is still bicausal: its one-sided rate depends only on that factor's own
past. Taking conditional expectations over the other factor's histories
therefore preserves the rate. Moreover, conditioning on the additional
histories can only reduce each output entropy. The preceding proof thus
gives

```math
\boxed{S_\rho(\mu\otimes\nu)=S_\rho(\mu)+S_\rho(\nu)}
\tag{2}
```

for any interleaving that preserves the two factor orders. The same
identity holds after optimizing reading orders: any product order induces
an order in each factor, while independent optimal factor couplings attain
the reverse inequality. A terminal complete-positivity restriction may
also be included.

## 2. PSD control and common-latent moments are different requirements

A symmetric nonnegative matrix J can be a perfectly legitimate two-parent
coupling and satisfy global correlation control, while failing to be a
mixture of conditionally iid laws. Conversely, if M records moments of
nonnegative observables on one common probability space,

```math
M_{ij}=E[v_i v_j],\qquad v_i\ge0,
```

then M is necessarily completely positive. These are different uses of a
matrix, and their constraints must not be conflated.

A symmetric matrix H is copositive if x^T H x>=0 for every x>=0. Every
common nonnegative moment matrix therefore satisfies the linear cut

```math
\boxed{\langle H,M\rangle\ge0.}
\tag{3}
```

These cuts can strictly strengthen positive semidefiniteness and entrywise
nonnegativity.

### An explicit five-history witness within the paper's correlation range

Index five vertices cyclically. Let H have diagonal entries 1, entries -1
on cycle edges, and entries 1 on the remaining off-diagonal positions.
For x>=0,

```math
x^THx=\left(\sum_i x_i\right)^2
-4\sum_{i=0}^4 x_i x_{i+1}\ge0.
```

Here is an elementary proof of the inequality. Normalize sum x_i=1.
If two nonadjacent vertices carry positive weight, move all their combined
weight to whichever of them has the larger weighted neighbor sum. The
edge sum does not decrease. Repeating leaves a clique; the five-cycle has
no triangle, and the edge product on at most two vertices is at most 1/4.
Thus H is copositive.

Now put

```math
J_{ii}=\frac{31}{375},\qquad
J_{i,i\pm1}=\frac{19}{375},\qquad
J_{i,i\pm2}=\frac3{375}.
\tag{4}
```

Its row sums are 1/5. The nonconstant eigenvalues of its Markov operator
5J are

```math
\frac{20+8\sqrt5}{75},\qquad
\frac{20-8\sqrt5}{75},
```

each with multiplicity two. Both are positive, and the first is
approximately 0.50518, below 0.53. Thus J passes the paper's global PSD and
correlation-control requirements. Nevertheless,

```math
\boxed{\langle H,J\rangle=-1/75<0.}
\tag{5}
```

It cannot be a common-latent second moment E[vv^T] with v>=0, or a
conditionally iid history coupling. The exact verifier checks the global
PSD inequalities, (5), and preservation of the same correlation cap on
the 25-state tensor product J tensor J.

The restriction to common-latent/moment interpretations matters: J in
(4) is still an admissible optimized two-parent coupling. Rejecting it
merely because it is not completely positive would unnecessarily narrow
that coupling optimization.

### The same inconsistency at absence means 0.6

Try to interpret (4) as moments of a simplex-valued vector v, with
E v_i=1/5 and sum v_i=1, and define Q_i=(1+v_i)/2. The proposed absence
means are all 0.6, and their proposed second moments are

```math
E[Q_iQ_j]=\frac7{20}+\frac14J_{ij}.
```

Their covariance matrix is positive semidefinite and obeys the elementary
variance bound for [1/2,1]-valued variables. But the nonnegative features
2Q_i-1 would violate (3). Equivalently, the valid common-law inequality

```math
\langle H,E[QQ^T]\rangle\ge7/4
```

is violated by 1/300. This is a finite, exact example of mutually
incompatible posterior-feature data that a covariance-only relaxation
would accept at the desired frequency scale.

It is a witness of a relaxation gap, not an actual union-closed family or
a proof that the cited survival model violates this particular cut.

## 3. An exact completely positive lift for Boolean marked histories

For m Boolean marks, use the literal vector

```math
z(b)=(1,1-b_1,b_1,\ldots,1-b_m,b_m).
```

Denote its two literal positions for mark i by i0 and i1.

**Theorem 2.** A symmetric matrix M is the literal moment matrix of a
joint Boolean law if and only if all of the following hold:

- M is completely positive.
- M_00=1.
- For every i and every column j,
  M_(i0,j)+M_(i1,j)=M_(0,j).
- M_(i0,i1)=0 for every i.

**Proof.** Necessity is immediate from M=E[z(B)z(B)^T]. For sufficiency,
write M=sum_t w_t w_t^T with each vector w_t nonnegative. The literal-sum
constraints give zero quadratic form for e_i0+e_i1-e_0, hence

```math
(w_t)_{i0}+(w_t)_{i1}=(w_t)_0
```

for each factor t. The complementary-entry constraint is a sum of
nonnegative products, so each factor also satisfies
(w_t)_(i0)(w_t)_(i1)=0. Therefore each nonzero factor is
(w_t)_0 z(b_t) for a Boolean atom b_t. The weights (w_t)_0^2 sum to one,
as M_00=1, and give the required joint law. QED.

Thus a completely positive literal lift is an exact finite representation
of common Boolean atomic realizability. Replacing complete positivity by
PSD plus entrywise nonnegativity is a relaxation.

For example, the companion analysis gives three proposed marks with
E B_i=2/5 and E B_iB_j=1/25 for i!=j. Their literal matrix passes that
PSD/nonnegative relaxation, yet the valid Boolean inequality

```math
1-\sum_iE B_i+\sum_{i\lt j}E B_iB_j
=P(000)+P(111)\ge0
```

has value -2/25. This is also the expectation of
((sum B_i)-1)((sum B_i)-2)/2, which is nonnegative at every Boolean atom.
The verifier checks all assertions exactly.

Higher-order nonnegative moments can be organized as tensors
E[z(B)^{tensor d}]. All contractions must arise from the same Boolean
law. This is stronger than separately supplying a feasible covariance
matrix for each designated coordinate or reading order.

## 4. The marked uniform algebra that must be retained

For a genuine family F of N distinct sets, let the coordinate projections
on R^F be

```math
P_i e_A=1\{i\in A\}e_A,
\qquad \tau(T)=\mathop{\mathrm{Tr}}\nolimits(T)/N.
```

The P_i commute, are idempotent, and tau(P_i) is the frequency of i. Their
full joint atoms are either zero or rank-one projections, because distinct
family members have distinct coordinate patterns. This records the
uniform law, including its atom multiplicities.

Union closure gives a nonnegative basis-preserving multiplication map

```math
V(e_A\otimes e_B)=e_{A\cup B}
```

with one nonzero entry in each basis column. It is associative, commutative,
and satisfies the marked identities

```math
\boxed{
P_iV=V(P_i\otimes I+I\otimes P_i-P_i\otimes P_i).
}
\tag{6}
```

In terms of absence projections Q_i=I-P_i, this becomes
Q_iV=V(Q_i tensor Q_i). Partial atoms count trace fibers; their normalized
traces and all overlapping marginalizations must agree. For two reading
orders this includes the ordinary Bayes diamond identity

```math
P(i=a\mid h)P(j=b\mid h,i=a)
=P(j=b\mid h)P(i=a\mid h,j=b),
```

or, more conveniently, one shared unnormalized mass for the joint event
(h,i=a,j=b).

This marked object carries more information than the bare union tensor.
In particular, a positive unital algebra isomorphism of the observable
algebra R^F permutes its primitive atoms. If it preserves every P_i, it
must be the identity because the coordinate marks separate those atoms.
If only some coordinates are marked, such isomorphisms can permute atoms
only within the corresponding trace fibers.

This identifies a precise obstruction to importing tensor untwisting
without modification. The untwisting lemma permits isomorphisms that act
nontrivially on a shared tensor mode. A probabilistic application must
also preserve, or explicitly charge for changing, its positive marked
algebra and uniform trace. Abstract isomorphism of local blocks does not
supply this compatibility.

## 5. A three-leg union tensor with shared physical labels

Let A,B,C be independent copies of one law, and set

```math
U=A\cup B,\quad V=B\cup C,\quad W=C\cup A.
```

Their pairwise unions coincide. Write
q_I=P(X avoids I) and chi_I(Y)=1{Y avoids I}. Then the full marked
three-leg moments obey

```math
\boxed{
E[\chi_I(U)\chi_J(V)\chi_K(W)]
=q_{I\cup K}\,q_{I\cup J}\,q_{J\cup K}.
}
\tag{7}
```

The proof simply groups the avoidance requirements by their original
parent. Under conditional iid sampling given a latent state Z, the right
side becomes the expectation of the same product of conditional q's.
All three factors must be measured on the same latent law.

At a single coordinate with parent presence probability p, the allowed
presence patterns of (U,V,W) are only

```math
000,\quad110,\quad101,\quad011,\quad111,
```

with probabilities (1-p)^3, p(1-p)^2 for each of the three two-one
patterns, and 3p^2-2p^3 for 111. In particular, the three one-one patterns
are forbidden. These are explicit positive tensor constraints, not merely
separate bounds on three output entropies.

Equation (7), literal moment realizability, and (6) can be imposed in one
common marked state. The coordinate labels in the unions I union J are
part of the data; independently relabeling output modes would destroy
the identity.

## 6. A concrete finite hierarchy to test

A useful next computational problem is a common-state lift of the
designated-coordinate relaxation, with a small number of actual signal
coordinates marked simultaneously.

1. Record one joint literal moment array for those coordinates, their
   information flags, and the relevant conditional histories. Use shared
   unnormalized atom masses for overlapping marginals and different
   reading orders.
2. Enforce Boolean atomic cuts and copositive cuts on common nonnegative
   posterior features, in addition to covariance PSD. For small marked
   sets, exact atom enumeration supplies the Boolean separation oracle;
   the Horn cut is an explicit continuous-feature separator.
3. Introduce three parent copies and their pair unions. Enforce (7), the
   forbidden atomic patterns, and the marked multiplication identities.
4. Retain uniform trace counts and frequency caps for the signal and
   auxiliary coordinates, as well as the designated coordinate. At full
   resolution, nonzero input atoms have mass 1/N and the output support
   belongs to that same family.
5. Optimize a valid entropy budget or its dual on this enlarged state.
   An exact positive dual inequality would be the substantive result.
   A feasible countermodel identifies which higher-order consistency or
   support constraint is still missing.

Complete positivity is computationally difficult. The purpose of the
finite cuts is to strengthen a tractable relaxation, not to assume access
to a free exact CP oracle. Nor should a CP constraint be imposed on an
arbitrary chosen two-parent coupling unless the protocol actually requires
conditional iid extendibility. It belongs automatically on common-law
nonnegative feature moments.

## 7. The remaining theorem required for a universal bound

Neither tensor additivity nor a new moment cut supplies a universal
frequency improvement by itself. For a concrete target such as p*=0.4001,
one still needs a dimension-independent argument that every uniform
union-closed family with all frequencies at most p* violates one of the
valid common-state entropy inequalities. A finite uniform dual certificate
would suffice; its existence is not established here.

There is a specific obstacle to overstating the CP idea. The paper's
visible signal construction is an actual rational probability law, and
its discussion constructs uniform union-closed lifts using additional
private coordinates. The genuine visible law already obeys every Boolean
and CP moment constraint. Moment cuts alone cannot refute it. The missing
frequency restriction must be enforced on the auxiliary/private
coordinates as well, or a new uniform structural inequality must charge
their cost. A model assembled from incompatible marginal histories could
be excluded by the cuts above; a genuinely realizable visible law needs
additional information.

### An explicit frequency charge for the paper's particular uniform lift

This limitation can be quantified for the construction in Section 7 of
the source paper. Let the rational visible law assign mass k_x/N to x,
where N=sum_x k_x. Its private block for a visible atom a has k_a-1 bits.
Visible x strictly contained in a uses none of that block; x not contained
in a uses the full block; and the k_a lifts of x=a use the initial
segments of lengths 0,...,k_a-1.

For the j-th private bit, 1<=j<=k_a-1, the exact frequency is

```math
\begin{split}
p_{\mathrm{priv}}(a,j)
&=1-\sum_{x\subseteq a}\mu(x)+\frac{k_a-j}{N}\\[0pt]
&=\boxed{1-\mu(X\subsetneq a)-\frac jN.}
\end{split}
\tag{8}
```

Indeed every x not contained in a contributes all k_x lifts, and exactly
k_a-j lifts of a contain that bit. The first private bit has the largest
frequency. Consequently, keeping every private frequency at most a target
p* requires

```math
\mu(X\subsetneq a)\ge1-p_*-1/N
```

for every duplicated atom a with k_a>=2. At p*=0.4001 the right side is
0.5999-1/N. If a is minimal in the visible support and k_a>=2, its first
private bit instead has frequency 1-1/N, which is at least 1/2.

For a small exact example, take the full two-bit cube with multiplicities
(k_empty,k_{1},k_{2},k_{12})=(9,6,6,4). The visible law is a product of
two Bernoulli(0.4) bits. The construction gives a uniform union-closed
family of 25 sets; both visible frequencies remain 0.4, but the first
private bit over the empty atom has frequency 24/25. The verifier
enumerates all 25 lifts, checks all 625 pairwise unions, and verifies (8)
for every private bit.

Equation (8) diagnoses this particular construction. It is not a lower
bound on private-coordinate frequencies in every possible uniformization.

The new concrete content is therefore:

- an exact no-amplification theorem for both full and sequential globally
  controlled coupling entropy;
- a globally 0.53-controlled matrix that fails common-latent positivity,
  with an explicit separating inequality;
- an exact CP lift of common Boolean marked histories;
- a positive marked gluing framework that retains the uniform trace,
  coordinate labels, and shared union relations that ordinary tensor
  transformations can erase.

## Sources

- Baitian Li, *Semidirect sums of tensors and the matrix multiplication
  exponent*, arXiv:2611.04175, Theorem 2.1 and Section 2,
  https://arxiv.org/pdf/2611.04175. This is the primary source for the
  untwisting mechanism discussed here. The probability results in this
  note are proved independently of a matrix-multiplication exponent claim.
- Asaka Astronage, *A strict 38.50905% frequency bound for union-closed
  families*, https://hexagonmath.org/pdf/2612.00374v1, Section 2 for
  covariance control and Section 7 for the scope of the signal/lift models.
- Companion derivations in this workspace: `latent_pool_coupling.md` for
  the larger controlled-coupling cone, and `tensor/boolean_consistency.md`
  for the three-signal Boolean obstruction and union-triangle identities.

The exact finite checks are in `verify_tensor_consistency.py`. No claim
of literature priority or a new universal numerical record is made.
