# Positive coupling repair from second moments

This note gives an exact bridge from approximately balanced positive
kernels to genuine self-couplings. It preserves positive semidefiniteness
and complete positivity when those properties are present, charges rare
defects by mass rather than operator norm, and bounds the information
cost of low matrix rank. It does not establish a new universal
union-closed frequency bound.

All logarithms are natural. Let $`P`$ be a strictly positive probability
law on a finite set alphabet $`S`$, and let $`\pi`$ be any joint law on
$`S^2`$. Its marginals are denoted by $`r,s`$. Write $`C=A\cup B`$, and
let $`M`$ be the number of possible output values, including values that
can be introduced by the repair. If $`S=\mathcal F`$ is union-closed,
then $`M=|\mathcal F|`$ is valid. For an arbitrary input support of size
$`N`$, only $`M\le N^2`$ is automatic.

## 1. The correct objective before marginal repair

For an exact self-coupling, the penalized gain is

```math
H(C)-\lambda I(A;B)-H(P).
```

For a proposal whose marginals need not equal $`P`$, use instead

```math
J_{\lambda,P}(\pi)
=H(C)-\lambda D(\pi\Vert P\otimes P)-H(P).
\tag{1}
```

The reference law in (1) is fixed throughout the repair. The exact
identity

```math
D(\pi\Vert P^2)=I_\pi(A;B)+D(r\Vert P)+D(s\Vert P)
\tag{2}
```

shows why replacing this divergence by the proposal's mutual
information would be incorrect.

When $`P=U`$ is uniform on $`N`$ states, (1) is equivalently

```math
J_{\lambda,U}(\pi)
=H(C)+\lambda H(\pi)-(1+2\lambda)\log N.
\tag{3}
```

If a proposal gain was measured against the average entropy of its own
marginals, the correction is also explicit:

```math
J_{\lambda,U}(\pi)
=\left[H(C)-\lambda I_\pi(A;B)-\tfrac12(H(r)+H(s))\right]
 -(\lambda+\tfrac12)\bigl[D(r\Vert U)+D(s\Vert U)\bigr].
\tag{4}
```

## 2. Exact positive repair

### Theorem 1: arbitrary proposals

There is a nonnegative subprobability matrix $`Q\le\pi`$, entrywise,
whose row and column sums are at most $`P`$, and whose missing mass
$`\beta=1-\sum_{a,b}Q_{ab}`$ satisfies

```math
\beta\le\mathop{\mathrm{TV}}\nolimits(r,P)+\mathop{\mathrm{TV}}\nolimits(s,P)
\le\tfrac12\left(\sqrt{\chi^2(r\Vert P)}+
                       \sqrt{\chi^2(s\Vert P)}\right).
\tag{5}
```

Let $`d=P-Q\mathbf1`$ and $`e=P-Q^\mathsf T\mathbf1`$. They are
nonnegative and both have mass $`\beta`$. If $`\beta>0`$, set

```math
\widehat\pi=Q+\frac{de^\mathsf T}{\beta}.
\tag{6}
```

If $`\beta=0`$, set $`\widehat\pi=Q`$. Then $`\widehat\pi`$ has both
marginals exactly $`P`$, and

```math
\mathop{\mathrm{TV}}\nolimits(\widehat\pi,\pi)\le\beta,
\qquad
\mathop{\mathrm{rank}}\nolimits(\widehat\pi)\le\mathop{\mathrm{rank}}\nolimits(\pi)+1.
\tag{7}
```

**Construction and proof.** Multiply row $`a`$ by
$`\min(1,P_a/r_a)`$, interpreting the factor as one for a zero row.
The lost mass is exactly $`\mathop{\mathrm{TV}}\nolimits(r,P)`$. Then similarly cap
each column at $`P_b`$. The column loss is at most
$`\mathop{\mathrm{TV}}\nolimits(s,P)`$, since row capping only decreased column
masses. The resulting matrix is $`Q=D_1\pi D_2`$, so capping does not
increase rank. Formula (6) restores both marginals. The original and
repaired laws share $`Q`$, and each has remaining mass $`\beta`$, which
proves the variation bound. The added matrix has rank at most one.
Cauchy--Schwarz gives the second inequality in (5). $`\square`$

### Theorem 2: symmetric, PSD and completely positive repair

Suppose $`\pi`$ is symmetric, and define

```math
f_a=\min(1,P_a/r_a),\qquad Q=D_f\pi D_f.
```

Then $`Q\mathbf1\le P`$, and

```math
\beta=1-\mathbf1^\mathsf TQ\mathbf1
\le2\mathop{\mathrm{TV}}\nolimits(r,P)\le\sqrt{\chi^2(r\Vert P)}.
\tag{8}
```

The repair $`\widehat\pi=Q+dd^\mathsf T/\beta`$ is symmetric. If
$`\pi`$ is positive semidefinite, so is $`\widehat\pi`$. If $`\pi`$
is completely positive, so is $`\widehat\pi`$.

Here completely positive means a sum of matrices $`vv^\mathsf T`$ with
$`v\ge0`$, equivalently a mixture of conditionally independent
identically distributed parent laws after normalization.

**Proof.** Row $`a`$ of $`Q`$ has mass at most $`f_ar_a\le P_a`$.
Since $`0\le f\le1`$,

```math
1-f_af_b\le(1-f_a)+(1-f_b),
```

so the total loss is at most
$`2\sum_ar_a(1-f_a)=2\mathop{\mathrm{TV}}\nolimits(r,P)`$. Diagonal congruence
preserves PSD and complete positivity, as does addition of the
nonnegative rank-one matrix $`dd^\mathsf T/\beta`$. $`\square`$

### Second-moment normalization for a proposed kernel

Suppose the raw nonnegative symmetric kernel is $`W(a,b)`$, and let

```math
z=\mathbb E_{P^2}W>0,
\qquad \pi_{ab}=P_aP_bW(a,b)/z,
\qquad R(a)=\mathbb E_{B\sim P}W(a,B).
```

Then the exact row defect is

```math
\chi^2(r\Vert P)=\mathbb E_P\left(\frac{R(A)}z-1\right)^2
=\frac{\mathbb E_PR(A)^2}{z^2}-1.
\tag{9}
```

Thus a first moment and a second moment of row masses are sufficient for
the quantitative repair. An entrywise bound on the kernel is not
required. Normalization by $`z`$ must not be omitted.

## 3. A sharper information bound than dimension-based continuity

### Theorem 3: repair cost

For either construction above,

```math
D(\widehat\pi\Vert P^2)
\le D(\pi\Vert P^2)+h(\beta)+2\beta\log(1/\beta),
\tag{10}
```

and

```math
H(\widehat C)\ge H(C)-\beta\log M-h(\beta).
\tag{11}
```

As usual $`\beta\log(1/\beta)=0`$ at $`\beta=0`$. Consequently,

```math
\boxed{\displaystyle
\Psi_\lambda(P)
\ge J_{\lambda,P}(\pi)
 -\beta\log M-(1+\lambda)h(\beta)
 -2\lambda\beta\log(1/\beta).}
\tag{12}
```

**Proof.** Write $`\alpha=1-\beta`$,
$`q=Q/\alpha`$, $`u=(\pi-Q)/\beta`$, and
$`v=(d/\beta)\otimes(e/\beta)`$, with endpoint cases interpreted by
continuity. Then
$`\pi=\alpha q+\beta u`$ and
$`\widehat\pi=\alpha q+\beta v`$.

For any reference law $`R`$, the mixture identity gives

```math
\alpha D(q\Vert R)+\beta D(u\Vert R)
\le D(\pi\Vert R)+h(\beta).
```

In particular $`\alpha D(q\Vert P^2)\le D(\pi\Vert P^2)+h(\beta)`$.
Both residual marginals satisfy
$`d_a/\beta\le P_a/\beta`$ and $`e_a/\beta\le P_a/\beta`$, so

```math
D(v\Vert P^2)
=D(d/\beta\Vert P)+D(e/\beta\Vert P)
\le2\log(1/\beta).
```

Convexity of relative entropy proves (10). The two output laws share
the pushforward of $`Q`$, of mass $`\alpha`$. The entropy upper bound
for the original mixture and entropy concavity for the repaired mixture
give (11), since an output law has entropy at most $`\log M`$.
Finally $`D(\widehat\pi\Vert P^2)=I_{\widehat\pi}(A;B)`$, because
the repaired marginals equal $`P`$. This proves (12). $`\square`$

The proof uses the actual removed mass $`\beta`$; it does not require
monotonicity of a continuity bound at a larger variation estimate. If
only $`\beta\le b\le1/e`$ is known, every loss term in (12) is increasing
on this interval and one may safely replace $`\beta`$ by $`b`$.

For comparison, the simpler entropy-continuity calculation in the
uniform case gives the valid but weaker loss

```math
\beta\log M+2\lambda\beta\log N+(1+\lambda)h(\beta).
\tag{13}
```

The leading loss in (12) for an actual union-closed support is only
$`\beta\log N`$; the information overhead is dimension-free.

### Explicit quantitative criterion

For uniform input and actual union-closed output, if
$`J_{.1,U}(\pi)\ge\delta\log N`$ and $`\beta\le b\le1/e`$, then

```math
\Psi_{.1}(U)
\ge(\delta-b)\log N-1.1h(b)-.2b\log(1/b).
\tag{14}
```

Thus the right side being positive is a concrete sufficient criterion.
For example $`\delta=.002,b=.0001`$ makes it positive for every
$`N\ge2`$. The verifier certifies the limiting case $`N=2`$ exactly.
The row moment condition $`\chi^2\le10^{-8}`$ supplies this $`b`$ in
the symmetric construction, or when both row and column defects satisfy
that bound.

This criterion is a bridge for a proposed construction, not a proof that
such a proposal exists. A positive (1) with union-closed output would
itself already violate the entropy ceiling; exact repair is needed to
make proposals compatible with coupling-based iteration, tensor
assembly, and prescribed input laws rather than to manufacture entropy
gain from balance alone.

## 4. Low matrix rank pays only logarithmic information

### Theorem 4

Every joint probability matrix $`\tau`$ of ordinary matrix rank $`k`$
satisfies

```math
I_\tau(A;B)\le\log k.
\tag{15}
```

Consequently, if the proposal $`\pi`$ has matrix rank $`k`$, its repair
has

```math
I_{\widehat\pi}(A;B)\le\log(k+1),
```

and hence

```math
\Psi_\lambda(P)
\ge H(C)-H(P)-\lambda\log(k+1)-\beta\log M-h(\beta).
\tag{16}
```

**Proof.** Remove zero marginal states and write
$`T_{ab}=\tau_{ab}/\sqrt{r_as_b}`$. This is the matrix of conditional
expectation between the two weighted $`L^2`$ spaces. Jensen's
inequality gives $`\|T\|_{\rm op}\le1`$. Its rank is $`k`$, so

```math
\sum_{a,b}\frac{\tau_{ab}^2}{r_as_b}
=\|T\|_F^2\le k.
```

Jensen's inequality under $`\tau`$ now gives

```math
I_\tau(A;B)
\le\log\sum_{a,b}\frac{\tau_{ab}^2}{r_as_b}
\le\log k.
```

Apply this to the rank-at-most-$`k+1`$ repair, then use (11).
$`\square`$

More generally, the squared Frobenius norm of the normalized conditional
matrix supplies an effective second-moment bound in place of its rank.
The rank here is that of the **positive pair-probability matrix**. It is
not the rank of the bare union multiplication tensor. The proof does not
interpret a signed rank decomposition as a mixture of probability laws.

### A mixture-to-coupling consequence

Suppose a proposal is a mixture of certified block couplings, with
label $`L`$, common mixture marginal $`r`$, and conditional gains at
least $`\delta H(P_l)-e_l`$. Let $`P=U`$ be the desired uniform law.
The conservative label-entropy bound and (2) give

```math
J_{\lambda,U}(\pi)
\ge\delta\log N
 -(1+\lambda+\delta)H(L)
 -(1+2\lambda+\delta)D(r\Vert U)-\mathbb E e_L.
\tag{17}
```

Since $`D(r\Vert U)\le\log(1+\chi^2(r\Vert U))`$, (12) turns (17)
into an explicit lower bound for a genuine uniform-parent coupling.
Thus a small number of positive, entropy-producing components, together
with second-moment row balance, suffices to retain an extensive gain.
Neither ordinary rank alone nor the row second moment alone supplies
the required component entropy gains.

## 5. Rare-event deletion and two necessary cautions

### Rare exceptional input classes

Start from an exact self-coupling $`\pi_0`$. For any retained
subprobability $`Q\le\pi_0`$, the missing row and column marginals can
be filled as in (6); the same bounds hold with the actual removed mass.
If $`Q=D_f\pi_0D_f`$, then

```math
\beta\le2\mathbb E_P(1-f).
```

PSD and complete positivity are preserved. In particular, an
exceptional input class of $`P`$-mass $`\varepsilon`$ can be removed
from both parents and repaired at mass cost at most $`2\varepsilon`$.
The fill may revisit the exceptional class; this is unavoidable if its
prescribed marginal mass is positive. Its total contribution is charged
by (12).

### Caution 1: small moment defects do not guarantee supported Sinkhorn scaling

Consider the bipartite graph
$`K_{2,1}\sqcup K_{N-2,N-1}`$, and let $`\pi`$ be uniform on its
$`m=N^2-3N+4`$ edges. All row and column masses are positive. The first
two rows have only one common neighbor, so no coupling with uniform
marginals can be supported on these edges.

Nevertheless the row and column second-moment defects tend to zero:

```math
\chi^2(r\Vert U)=\frac{2(N-2)^3}{m^2},
\qquad
\chi^2(s\Vert U)=\frac{(N-1)(N-4)^2}{m^2}.
\tag{18}
```

The matrix even has rank two. Repair may therefore need to introduce
new pairs. In a union-closed family every introduced pair still has a
legal union, but a separate restricted-edge model must account for the
new edges or verify its own feasibility conditions.

### Caution 2: the original maximal-correlation bound is not preserved

Start from independent uniform parents and remove all pairs touching an
$`\varepsilon`$-fraction of the states. Then
$`Q=U^2\mathbf1_{G\times G}`$, with $`P(G)=1-\varepsilon`$, and the
removed mass is $`\beta=\varepsilon(2-\varepsilon)`$. Apply the rank-one
residual repair. Its stochastic kernel has a nonconstant eigenvalue

```math
\frac{1-\varepsilon}{2-\varepsilon}\longrightarrow\frac12.
\tag{19}
```

The initial kernel had maximal correlation zero, while the altered mass
tends to zero. Formula (19) follows from the two-class transition
probabilities
$`P(G\to G^c)=\varepsilon/(2-\varepsilon)`$ and
$`P(G^c\to G)=(1-\varepsilon)/(2-\varepsilon)`$.

Thus global entropy robustness can coexist with a large local
operator-norm change. The construction preserves PSD/CP, not a prescribed
small maximal-correlation parameter.

## 6. Exact entropy witness at a marginal of 0.4001

Take the target law $`P=(.5999,.4001)`$, and the symmetric proposal

```math
\pi=\begin{pmatrix}.4601&.1399\\.1399&.2601\end{pmatrix}.
```

Its marginal is $`(.6,.4)`$, its determinant is positive, and
$`\chi^2(r\Vert P)=1/24001999`$. Symmetric capping uses
$`f=(5999/6000,1)`$ and removes exactly

```math
\beta=\frac{71995399}{360000000000}
=0.000199987219444444\ldots.
```

The rank-one residual repair is an exact PSD self-coupling of $`P`$.
Rational logarithm enclosures certify:

- the corrected proposal objective (1) exceeds $`0.00808254509`$;
- the full loss in (12) is less than $`0.00257292986`$;
- the certified repaired gain is therefore greater than $`0.00550961523`$;
- its actual penalized gain lies near $`0.0080646259392694`$.

This is a robustness certificate for a nonuniform Bernoulli source, not
a uniform union-closed family. It verifies both the marginal-reference
correction and the positive repair with substantial remaining gain.

The accompanying `verify_positive_repair.py` checks these statements
using exact rational matrices and outward rational logarithm bounds. It
also checks arbitrary and PSD repairs, the Hall-defect formulas, the
rank bound on small examples, and the two-class spectral obstruction.
