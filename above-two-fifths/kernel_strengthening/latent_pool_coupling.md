# A larger controlled-coupling method, with a concrete mechanism above 0.4

Research note, 4 December 2026.

## What is proved, and what remains open

This note gives three rigorous results relevant to improving the entropy
method substantially beyond the cited 0.3850905 certificate.

1. An exact matrix criterion for extending a globally correlation-controlled
   coupling one bit at a time. It strictly contains the Gram-amplitude
   transitions used in Lemma 2.1 of Astronage's paper.
2. A completely positive coupling on uniform fixed-size layers, controlled
   globally at rho=1/2, whose ordinary sequential union-entropy floor exceeds
   the input entropy. This works asymptotically throughout
   p<(5-sqrt(17))/2=0.438447187... .
3. Exact finite certificates for the new mechanism. A layer of density 0.42
   has a sequential entropy gain greater than 9.74 nats under this coupling,
   although every independent multiway union loses entropy.

The layers used here are **not union-closed**. They are test laws for the
strength of the coupling method. These results do not prove a universal
union-closed frequency bound above 0.4, and do not eliminate the paper's
single-survival model. A uniform structural bridge for actual union-closed
families remains unproved.

All finite numerical assertions below are certified by the standard-library
script `verify_latent_pool.py`, using rational arithmetic, outward logarithm
enclosures, and exact principal-minor tests. No floating-point optimization
is used by the verifier.

## 1. The quantitative target and an obstruction to independent multiway unions

Let phi=(1+sqrt(5))/2. The sharp independent comparison gives

```math
U_i\ge\phi(1-p)e_i.
```

If a further nonnegative block reserve R is retained in the independent
entropy budget, then R/H(X)>1-phi(1-p) would force a contradiction.
At p=0.4 the required normalized reserve is

```math
\boxed{1-\tfrac35\phi
       =\frac{7-3\sqrt5}{10}
       =0.029179606750063091077\ldots.}
\tag{1}
```

Merely taking more independent parents cannot deliver this uniformly. For
product bits of presence probability p, the k-fold union has entropy per
coordinate h((1-p)^k). For p=0.4 and every k>=2 this is at most h(0.36),
strictly below h(0.4). The independent k-parent threshold solves
(1-p)^k=p and decreases with k.

This obstruction survives uniformity. Let X be uniform on all r-subsets of
[n], where r=pn is integral. Every coordinate has frequency p, and

```math
H(X)=\log\binom nr\ge n h(p)-\log(n+1).
```

For k independent copies, subadditivity gives

```math
H(X^{(1)}\cup\cdots\cup X^{(k)})
\le n h((1-p)^k).
\tag{2}
```

For example, when n=1000 and r=400, all k>=2 satisfy

```math
H(X)-H(X^{(1)}\cup\cdots\cup X^{(k)})>9.
```

An elementary proof needs no decimal evaluation: h(.4)-h(.36)>
(1/25)log(3/2)>2/125, while log(1001)<7. The latter follows from
e>27/10 and (27/10)^7>1001.

This is a limitation of whole-input independent-union entropy budgets.
It is not a counterexample to union closure, nor to all shared-prefix
constraints: the constant-size layer is not union-closed.

## 2. An exact extension theorem for controlled couplings

Let H be a finite history space with marginal law mu. Let J be a symmetric
joint law on H x H with marginal mu, and suppose

```math
0\le\mathop{\mathrm{Cov}}\nolimits_J(f,f)
\le\rho\mathop{\mathrm{Var}}\nolimits_\mu(f)
\qquad\text{for every real }f.
\tag{3}
```

For each history a let x_a be the prescribed next-bit probability. Choose
a symmetric matrix C and, conditional on the **two** histories a,b, set

```math
r_{ab}=x_ax_b+C_{ab},
```

```math
(P_{11},P_{10},P_{01},P_{00})
=(r_{ab},x_a-r_{ab},x_b-r_{ab},1-x_a-x_b+r_{ab}).
\tag{4}
```

Assume all four probabilities are nonnegative. Thus, conditional on both
histories, each next-bit marginal is still its own one-sided rate x_a or
x_b. This premise is essential; without it the decomposition below has
additional cross terms.

Put

```math
D=\mathop{\mathrm{diag}}\nolimits\{\mu(a)x_a(1-x_a)\},\qquad
M=J\odot C,
```

where the product is entrywise.

**Theorem 1.** The extended coupling satisfies (3), with the same rho, if
and only if

```math
\boxed{0\preceq J\odot C\preceq\rho D.}
\tag{5}
```

Here the old coupling is already assumed controlled as in (3).

**Proof.** Every function on an extended history can be written on its
support as

```math
F(a,B)=g(a)+(B-x_a)d(a).
```

The conditional-marginal premise in (4) eliminates the mixed terms. Hence

```math
\mathop{\mathrm{Cov}}\nolimits_{J'}(F,F)
=\mathop{\mathrm{Cov}}\nolimits_J(g,g)+d^TMd,
```

```math
\mathop{\mathrm{Var}}\nolimits_{\mu'}F
=\mathop{\mathrm{Var}}\nolimits_\mu g+d^TDd.
```

Sufficiency follows immediately. Necessity follows by taking g=0 and
varying d. Degenerate rates x_a in {0,1} cause no problem: their residual
bits vanish and the corresponding diagonal entries of D are zero. QED.

The paper's Gram condition

```math
C_{ab}=\langle u(a),u(b)\rangle,
\qquad\|u(a)\|^2\le\rho x_a(1-x_a)
```

implies (5), by the Schur product theorem and the standard 2uv<=u^2+v^2
estimate. It is a sufficient special case. The example in Section 5 shows
that C itself need not be positive semidefinite when (5) holds.

### A convex optimization formulation

Use M itself as the innovation variable. The four new joint-history masses
are

```math
J'_{a1,b1}=J_{ab}x_ax_b+M_{ab},
\quad J'_{a1,b0}=J_{ab}x_a(1-x_b)-M_{ab},
```
```math
J'_{a0,b1}=J_{ab}(1-x_a)x_b-M_{ab},
\quad J'_{a0,b0}=J_{ab}(1-x_a)(1-x_b)+M_{ab}.
```

These are linear in J and M. Nonnegativity and (5) therefore give a
semidefinite feasible set, rather than a Gram-amplitude parametrization.
The ordinary entropy contribution is the concave perspective

```math
\sum_{a,b}J_{ab}
h\left(x_ax_b+\frac{M_{ab}}{J_{ab}}\right)
```

when bits indicate absence, with the continuous zero-mass convention.
Maximizing the sum of these contributions is a convex entropy optimization
problem. Its exact state space can be large; an effective uniform proof
would need a sound compression and a dual certificate.

### Compatibility with the earlier full kernel

The feature identity

```math
B(x,y)=xh(y)+yh(x)-h(xy)
=\sum_{k\ge1}\frac{x(1-x^k)y(1-y^k)}{k(k+1)}
```

still applies. Under any coupling satisfying the lower half of (3), each
feature has nonnegative self-covariance. Thus

```math
E_J B\ge E_{\mu\otimes\mu}B=2me-U,
```

where m=E_mu x, e=E_mu h(x), and U=E_(mu x mu)h(xy). In particular,
m>=s gives E_J B>=2se-U. Enlarging the transition cone therefore does not
discard the full-kernel comparison; it supplies more admissible ways to
propagate the histories to which that comparison is applied.

## 3. A latent-superset coupling on a uniform layer

For this construction bits indicate **presence**. Let 0<r<=k<=n and
r<=n/2. Choose K uniformly from the k-subsets of [n]. Given K, choose A
and B independently and uniformly from its r-subsets.

Both A and B are uniform on the complete r-layer, by symmetry. The joint
law is completely positive: it is a mixture of product laws conditioned on
K. Its probability at a pair A,B is

```math
J(A,B)=
\frac{\binom{n-|A\cup B|}{k-|A\cup B|}}
     {\binom nk\binom kr^2}.
\tag{6}
```

The observation K is a random superset, rather than just an initial
coordinate trace.

### Exact spectral control

The Markov operator A -> K -> B has eigenvalues

```math
\lambda_j=
\frac{(r)_j(n-k)_j}{(k)_j(n-r)_j},\qquad 0\le j\le r,
\tag{7}
```

where (a)_j denotes a falling factorial. Its largest nonconstant eigenvalue
is

```math
\rho=\lambda_1=\frac{r(n-k)}{k(n-r)}.
\tag{8}
```

In particular, the coupling satisfies (3) globally on the entire r-layer.

For completeness, an elementary proof of (7) is as follows. Let V_j be
the span of inclusion indicators 1{S subset A} with |S|<=j. For |S|=j,

```math
E[1\{S\subseteq B\}\mid A]
=\frac{(r)_j}{(k)_j}\,P(S\subseteq K\mid A).
```

The coefficient of 1{S subset A} after expanding the right-hand side in
inclusion indicators is

```math
\frac{(r)_j}{(k)_j}
\sum_{b=0}^j(-1)^b\binom jb\frac{(k-r)_b}{(n-r)_b}
=\lambda_j.
```

The last equality is inclusion-exclusion for avoiding k-r marked points
in a j-sample from n-r points. Thus the operator acts by lambda_j modulo
V_(j-1). Self-adjointness makes V_j intersect V_(j-1)^perp an eigenspace.
Since V_r contains every point indicator, these spaces exhaust all
functions. Every nonconstant eigenvalue is nonnegative and at most
lambda_1, proving (3). This is also the standard spectrum of the
Bernoulli--Laplace up-down walk; see Khare--Zhou, Theorem 4.19(3).

## 4. The additional sequential state is overlap

The global coupling is sequentially realizable with the conditional
marginals required by Theorem 1. After ell coordinates, write

```math
a=|A_{[\ell]}|,\quad b=|B_{[\ell]}|,\quad
c=|A_{[\ell]}\cap B_{[\ell]}|,\quad u=a+b-c,
```

and put m=n-ell, alpha=r-a, beta=r-b. Given both prefixes, permutation
symmetry of the remaining m coordinates and the fixed remaining parent
counts imply

```math
P(A_{\ell+1}=1\mid A_{[\ell]},B_{[\ell]})=\alpha/m,
\quad
P(B_{\ell+1}=1\mid A_{[\ell]},B_{[\ell]})=\beta/m.
\tag{9}
```

These are exactly the respective one-sided posterior rates.

Let z count the already-read positions in K that are absent from both
parent prefixes. Conditional on the two prefixes, z has weights

```math
w_z=\binom{\ell-u}{z}\binom m{k-u-z}
       \binom{k-u-z}{\alpha}\binom{k-u-z}{\beta}.
\tag{10}
```

Writing t_z=k-u-z, the next joint-one probability is

```math
P(A_{\ell+1}=B_{\ell+1}=1\mid\text{prefixes})
=\frac{\alpha\beta}{m}
  \frac{\sum_z w_z/t_z}{\sum_z w_z}.
\tag{11}
```

When alpha*beta=0 the value is zero and no division by a zero t_z is used.
Equations (9)--(11) show that the occupancy state (ell,a,b,c) is sufficient.
The two one-sided rates alone do not retain c.

Every projected prefix coupling inherits global control (3) from (7).
Theorem 1 therefore guarantees the weighted matrix inequalities at each
step, even when the unweighted covariance kernel is not Gram.

## 5. Exact separation from all Gram-amplitude transitions

Take n=35, r=14, k=20. Then every coordinate has frequency 0.4 and
rho=1/2. At ell=2 consider the histories 10 and 01, both with one parent
one. In all cases x=y=13/33.

If the two histories are distinct, c=0, equation (11) gives joint-one
probability 169/594. If they are identical, c=1, it gives 2873/10593.
Consequently, on the two histories {10,01}, the transition covariance
matrix C has the form

```math
\begin{pmatrix}d&o\\o&d\end{pmatrix},\qquad
d=\frac{13520}{116523},\quad o=\frac{845}{6534}.
```

Its antisymmetric eigenvalue is

```math
\boxed{d-o=-\frac{845}{63558}<0.}
\tag{12}
```

Thus C is not positive semidefinite and cannot be represented as a Gram
amplitude kernel, even with arbitrary full-history vector amplitudes.
This does not contradict global positive semidefiniteness: the innovation
block that must be positive semidefinite is J_prefix entrywise-multiplied
by C, not C alone.

There is also a strict failure of the paper's local norm cap:

```math
\frac{o}{x(1-x)}=\frac{13}{24}>0.53,
```

although the entire coupling is controlled at rho=0.5. The verifier
constructs the four-by-four prefix matrix and verifies
0<=J_prefix odot C<=D/2 by checking every principal minor exactly.

### Entropy gain is already visible in the ordinary sequential floor

Let Z=A union B. The intersection size is hypergeometric:

```math
P(|A\cap B|=j)
=\frac{\binom rj\binom{k-r}{r-j}}{\binom kr}.
```

Conditioned on |Z|, the union is uniform on that layer. The verifier
therefore obtains the exact logarithmic enclosure

```math
1.97989528050634344
\lt H(Z)-H(A)
<1.97989528050634345.
\tag{13}
```

More strongly, it sums the ordinary sequential floor over 9,625 occupancy
states, using (10)--(11) and exact state probabilities. It verifies

```math
\boxed{
0.8117185
<\sum_{i=1}^{35}H(Z_i\mid A_{\lt i},B_{\lt i})-H(A)
<0.8117186.}
\tag{14}
```

The useful gain is therefore not confined to the parent-history information
that ordinary coordinatewise entropy arguments discard.

The n=35 example is used here to certify the strict matrix enlargement.
At this small dimension, independent union also happens to increase
entropy. The larger examples below give the separation from independent
unions on the same input law.

## 6. A range extending beyond 0.4

Write p=r/n and t=k/n, and let

```math
q=P(i\in A\cup B)=2p-p^2/t.
```

Let W_i=(1{i in A},1{i in B}). Its marginal distribution tau is

```math
\tau_{11}=p^2/t,\quad
\tau_{10}=\tau_{01}=p-p^2/t,\quad
\tau_{00}=1-2p+p^2/t.
```

There is a particularly simple upper bound on its total correlation:

```math
\boxed{\mathop{\mathrm{TC}}\nolimits(W)
\le\log(n+1)+2\log(k+1).}
\tag{15}
```

To prove it, first generate independent coordinate triples: K_i has
Bernoulli(t) law; conditional on K_i=1, let A_i and B_i be independent
Bernoulli(p/t), and otherwise set both to zero. Condition on

```math
\mathcal E=\{|K|=k,\ |A|=|B|=r\}.
```

This gives exactly the latent-pool law. Each binomial count is conditioned
at its integer mean and hence at a mode, so

```math
P(\mathcal E)\ge[(n+1)(k+1)^2]^{-1}.
```

The conditioned W_i marginal is still tau, because the parent inclusion
probabilities are r/n and the joint inclusion probability is r^2/(nk).
Data processing for relative entropy therefore gives

```math
\mathop{\mathrm{TC}}\nolimits(W)
=D(P_W\Vert\tau^{\otimes n})
\le-\log P(\mathcal E),
```

proving (15).

Since Z_i is a function of W_i, data processing for mutual information
gives

```math
\begin{split}
\sum_i H(Z_i\mid W_{\lt i})
&=nh(q)-\sum_i I(Z_i;W_{\lt i})\\[0pt]
&\ge nh(q)-\mathop{\mathrm{TC}}\nolimits(W)\\[0pt]
&\ge nh(q)-\log(n+1)-2\log(k+1).
\end{split}
\tag{16}
```

Meanwhile H(A)=log binom(n,r)<=n h(p).

Choose t=2p/(1+p), with integral r and k. Formula (8) gives rho=1/2,
and q=(3p-p^2)/2. For 0<p<1/2, we have q>p, and

```math
h(q)>h(p)
\quad\Longleftrightarrow\quad q<1-p
\quad\Longleftrightarrow\quad
p<\frac{5-\sqrt{17}}2.
```

We have therefore proved:

**Theorem 2.** Fix rational p with
0<p<(5-sqrt(17))/2. For all sufficiently large compatible n, the uniform
p-layer admits a completely positive coupling, globally controlled at
rho=1/2, for which

```math
\sum_iH((A\cup B)_i\mid A_{\lt i},B_{\lt i})>H(A).
```

The construction is compatible with the exact weighted extension criterion
(5). Its required sequential state includes overlap, as in (9)--(11).

Two explicit same-law separations are certified without a large dynamic
program, directly from (2) and (16):

| n,r,k | Parent frequency | Union marginal | Sequential gain above H(A) | Loss for every independent multiway union |
|---|---:|---:|---:|---:|
| 1400,560,800 | 0.4 | 0.52 | >6.45275667 nats | >20.18591955 nats |
| 3550,1491,2100 | 0.42 | 0.5418 | >9.74067367 nats | >139.76526000 nats |

The last column holds for every number of independent parents >=2. Their
absence probabilities are at most (1-p)^2<1/2, where h is increasing.

## 7. Extension to arbitrary families, and the missing uniform theorem

A valid latent-superset coupling can be defined for any uniform family:
sample A, add each absent coordinate independently with probability theta
to obtain K, and then sample B independently from the posterior law given
K. Both parents retain their original marginal distribution. Bayes' rule
gives

```math
P(A=C\mid K)
\propto\theta^{-|C|}\,1\{C\in\mathcal F,\ C\subseteq K\}.
```

If the original family is union-closed, the posterior support is also
union-closed. However, for a general family neither the simple spectral
formula nor the exchangeable overlap state is available. The correct
conditional marginal premise in Theorem 1 must be proved for any proposed
sequential implementation; it cannot be assumed from equality of the
unconditional parent marginals.

There are concrete obstacles to deriving a universal gain just from total
correlation. Replicating each coordinate many times leaves H(A) and every
frequency unchanged but inflates coordinate total correlation. Independent
superset noise on all copies then almost reveals each cloned bit, making
the posterior coupling nearly identical. Exact clones should be quotiented
out; a useful quantitative argument must also handle approximate clones.

The missing statement is a uniform structural result: under an explicit
cap p<=0.4+eta, with eta>0, construct an admissible coupling or another
support-sensitive certificate whose entropy output exceeds input for every
actual uniform union-closed family. The layer calculation proves that a
strictly larger controlled-coupling class has enough entropy power on a
nontrivial class of low-frequency laws. It does not prove that all candidate
families must fall into this class or a comparably favorable one.

## 8. What happens to the paper's survival ceiling

No defeat of that ceiling is claimed. Its high live-pair comparison already
allows the maximum possible binary entropy log(2), so changing the local
covariance cone cannot improve that ceiling while holding the model's
history and live-pair masses fixed.

The middle one-active-rate obstruction also persists on independent
histories. The weighted positive-semidefinite constraint forces the mean
innovation covariance to be nonnegative; when the active rate r satisfies
r^2>=1/2, concavity and the decreasing branch of h still bound the average
output by h(r^2). The low comparison law used in the model has zero mass
on its ambiguous-one pair and only O(a^2) mass on ambiguous-ambiguous pairs,
so any admissible transition still yields only O(a^2) entropy there.

To change these conclusions one must supply additional information about
the joint histories or prevent the scalar pseudo-history from being
realized simultaneously for all coordinates and auxiliary signals. The
weighted matrix method provides a place to encode that information; the
uniform realization theorem is the substantive remaining task.

## Sources and provenance

- Asaka Astronage, *A strict 38.50905% frequency bound for union-closed
  families*, https://hexagonmath.org/pdf/2612.00374v1, especially Lemma 2.1,
  the covariance-control definition in Section 2, and the restricted models
  in Section 7.
- Kshitij Khare and Hua Zhou, *Rates of convergence of some multivariate
  Markov chains with polynomial eigenfunctions*, Annals of Applied
  Probability 19 (2009), 737--777, Theorem 4.19(3),
  https://doi.org/10.1214/08-AAP562. The spectrum is reproved above.
- Zachary Chase and Shachar Lovett, *Approximate union closed conjecture*,
  https://arxiv.org/pdf/2211.11689, Corollary 3.2, for the independent entropy
  comparison used in (1).

The weighted extension theorem, the explicit strict Gram separation, the
finite occupancy calculation, and the conditioning proof of (15)--(16)
are the derivations developed in this research session. No claim of priority
in the literature is made.
