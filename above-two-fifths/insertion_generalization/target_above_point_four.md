# What the insertion extension would need to prove a frequency above 0.4

This note separates a proved insertion theorem from the still-unproved
structural statement needed for the requested numerical target. All logarithms
are natural. A nontrivial finite union-closed family is denoted by
$`\mathcal F`$, its cardinality by $`N>1`$, and its uniform law by $`U`$.

## 1. An explicit sufficient structural lemma

Let $`A,B`$ be independent uniform members of $`\mathcal F`$, and put
$`T=A\cup B`$. Write $`\mu`$ for the law of $`T`$. For a probability law
$`\rho`$ on $`\mathcal F`$, define its upward entropy gain by

```math
\Gamma_{\mathcal F}(\rho)
=\max\{H(Y)-H(X):X\sim\rho,\ X\subseteq Y\in\mathcal F\}.
```

The finite-poset theorem proved in `insertion_theorems.md` gives the exact
formula

```math
\Gamma_{\mathcal F}(\rho)
=\min_{\substack{\omega\text{ a positive probability law on }\mathcal F\\[0pt]
                  C\subseteq D\Rightarrow\omega(C)\le\omega(D)}}
 D(\rho\Vert\omega).
\tag{1}
```

Here the minimizing law is the isotonic fit of the input masses. This is a
classical isotonic optimization problem, not a claim of new isotonic theory.

Let $`\varphi=(1+\sqrt5)/2`$. The independent-union entropy inequality of
Chase and Lovett implies that if every frequency is at most $`p`$, then

```math
H(A\cup B)\ge \varphi(1-p)\log N.
\tag{2}
```

For clarity, (2) follows by applying their scalar inequality

```math
h(xy)\ge\frac{\varphi}{2}\bigl(xh(y)+yh(x)\bigr)
```

to independent one-parent histories, where $`x,y`$ are conditional absence
probabilities. Their expectations are at least $`1-p`$. The output entropy
chain is bounded below by conditioning on both input histories, and the
input conditional entropies sum to $`\log N`$.

Consequently, the following *uniform structural lemma would suffice*:

> **Open collision-law amplification lemma.** Whenever a nontrivial uniform
> union-closed family has every frequency at most $`2/5`$, its independent
> union law satisfies
> ```math
> \Gamma_{\mathcal F}(\mu)\ge\frac{3}{100}\log N.
> \tag{3}
> ```

Indeed, (2) and (3) would give an upward output $`Y\in\mathcal F`$ with

```math
H(Y)\ge
\left(\frac{3\varphi}{5}+\frac3{100}\right)\log N
>\log N,
```

contradicting its support. The exact required coefficient in (3) is any
number strictly larger than

```math
1-\frac{3\varphi}{5}
=0.029179606750063\ldots.
\tag{4}
```

The rational coefficient $`3/100`$ leaves a margin of approximately
$`0.00082039325\log N`$. Its strictness is elementary:
$`\varphi>97/60`$, since $`(97/60)^2-97/60-1=-11/3600<0`$.

### A strict universal constant requires a fixed margin

There is a distinction between proving that each individual family has
maximum frequency strictly greater than $`0.4`$, and proving that the
universal infimum

```math
c_{\rm UC}=\inf_{\mathcal F}\max_i\Pr_{A\sim U}(i\in A)
```

is strictly greater than $`0.4`$. The infimum ranges over finite
union-closed families containing a nonempty member. Family-wise strictness
at $`0.4`$ alone allows a sequence of maximum frequencies decreasing to
$`0.4`$.

A concrete target for a genuinely stronger universal constant is

```math
p_* = \frac{4001}{10000}=0.4001.
```

If the open amplification lemma (3), with the same coefficient
$`3/100`$, were proved whenever **all frequencies are at most $`p_*`$**,
then the same entropy argument would imply

```math
c_{\rm UC}\ge\frac{4001}{10000}>0.4.
\tag{4a}
```

The numerical implication has an exact rational certificate. Since

```math
\left(\frac{1618033}{10^6}\right)^2
-\frac{1618033}{10^6}-1
=-\frac{2210911}{10^{12}}<0,
```

we have $`\varphi>1618033/10^6`$. Therefore

```math
\varphi(1-p_*)+\frac3{100}
>
\frac{1618033\cdot5999}{10^{10}}+\frac3{100}
=1+\frac{6579967}{10^{10}}>1.
\tag{4b}
```

Thus the extended hypothesis would rule out every family with maximum
frequency at most $`0.4001`$. Taking an infimum yields the non-strict bound
in (4a), which is already strictly above $`0.4`$. The needed structural
lemma for this enlarged frequency range remains unproved.

**Status.** Equation (1) is proved. Equation (3) is not proved here. In
particular, a finite example of improved insertion, or an exact algorithm
for (1), does not establish (3). The numerical threshold has not been
raised above $`0.4`$ by this work.

### A concrete combinatorial form of the missing lemma

Define the union collision count

```math
c(C)=\#\{(A,B)\in\mathcal F^2:A\cup B=C\},
\qquad \mu(C)=c(C)/N^2.
```

All these counts are positive. Compute the increasing isotonic fit of the
integer vector $`c(C)`$, with equal weights. If its constant pools are
$`P`$, the fitted value on a pool is
$`\bar c_P=|P|^{-1}\sum_{C\in P}c(C)`$. Then (3) becomes the explicit
combinatorial inequality

```math
\frac1{N^2}\sum_P\sum_{C\in P}
c(C)\log\frac{c(C)}{\bar c_P}
\ge\frac3{100}\log N.
\tag{5}
```

This is a finite, independently checkable target involving the actual
uniform family's union table. A candidate proof must exploit union-closed
support and these collision counts; an arbitrary relaxed posterior law
cannot be substituted for them.

A single disjoint collection of two-state pooling certificates cannot
supply an extensive lower bound of this type. A pair with masses $`a,b`$
contributes at most $`(a+b)\log2`$, so all disjoint pairs together contribute
at most $`\log2`$. One needs a hierarchy of operations, large pools, or a
different structural estimate to obtain a multiple of $`\log N`$.

## 2. Which law is being inserted matters

The paper's ordered insertion is applied to a projected original uniform
member. The proposed application in Section 1 instead inserts *after a
union coupling*. Those are different laws and different entropy budgets.

For the original law on the whole family, $`\rho=U`$, the gain in (1) is
exactly zero: the input already has maximal entropy on its support.
Projection or a nonuniform output law is essential for a positive gain.

For a trace $`R`$, put $`\rho_R=\mathcal L(A\cap R)`$ and
$`\mathcal F_R=\{C\cap R:C\in\mathcal F\}`$. Its exact insertion gain obeys

```math
\Gamma_{\mathcal F_R}(\rho_R)
\le \log|\mathcal F_R|-H(A\cap R)
\le H(A\setminus R\mid A\cap R).
\tag{6}
```

An additional union-law gain must therefore be derived from the union-law
entropy budget. It cannot simply be appended to an existing original-law
insertion row.

## 3. A precise local-support obstruction

Let $`n`$ be divisible by five and let $`r=2n/5`$. Consider the genuine
uniform law on

```math
\mathcal L_{n,r}=\{A\subseteq[n]:|A|=r\}.
```

Every coordinate has frequency exactly $`2/5`$. This family is **not**
union-closed. Nevertheless, every unconditional trace on $`k\le r`$
coordinates has support $`2^{[k]}`$: for each trace pattern of size $`j`$,
the remaining $`r-j`$ elements can be chosen outside the trace, because
$`k\le r\le n-r`$.

Thus every valid insertion inequality for that trace law is satisfied,
including the fully optimized joint-block inequality. This is an exact
support statement, not a product-law approximation. In particular,

```math
H(A\cap R)+\Gamma_{2^R}(\rho_R)
\le k\log2
\le\log\binom nr.
\tag{7}
```

The last inequality follows, for example, by choosing one element from
each of $`r`$ disjoint pairs: there are at least $`2^r`$ different
$`r`$-subsets. No single such trace can violate the original support
entropy ceiling.

For $`k\le n-2r+1`$, the value of the optimal original-trace insertion is
even explicit:

```math
\Gamma_{2^R}(\rho_R)=k\log2-H(A\cap R).
\tag{8}
```

To prove (8), reveal the trace sequentially. Every next conditional input
one-probability is at most $`r/(n-k+1)\le1/2`$. Using independent uniforms
to couple each conditional input bit below a fresh fair bit produces an
upward coupling to the uniform cube. Its entropy is the upper bound in
(7).

This obstruction applies to **unconditional trace support tests**. It does
not apply to arbitrary conditional fibers. For example, a two-coordinate
fiber of the layer, after fixing the other coordinates to contain exactly
$`r-1`$ elements, has support $`\{10,01\}`$, which already fails union
closure. That distinction prevents this example from proving an
impossibility theorem for all bounded-block or all adaptive methods.

### A separate obstruction using actual union-closed families

Given any union-closed family $`\mathcal F`$, replace each coordinate by
$`L`$ identical copies and replace every member $`A`$ by $`A\times[L]`$.
This produces a genuine uniform union-closed family and preserves every
coordinate frequency. A nontrivial admissible insertion requires adding
all $`L`$ copies of some coordinate.

Therefore an ordered insertion scheme whose physical coordinate blocks
all have size less than $`L`$ has optimal gain zero, for every law on this
support. Each admissible local output is the input itself, so its local
partition sum is at most one; the identity decoder attains one.

This shows why a universal fixed block-size assertion must at least
remove duplicate columns or permit whole structural groups. It does not
rule out these remedies, and group insertion is already considered in
the author's work.

## 4. Composition with a stronger union coupling

The insertion theorem is compatible with the proposed matrix-controlled
latent-superset coupling. Let $`\theta`$ specify any coupling of two
uniform members, with whatever proved matrix constraints its construction
requires, and let $`\mu_\theta`$ be its union law. If the coupling analysis
provides a certified lower bound $`L_\theta\le H(\mu_\theta)`$, then

```math
\log N\ge H(\mu_\theta)+\Gamma_{\mathcal F}(\mu_\theta)
\ge L_\theta+\Gamma_{\mathcal F}(\mu_\theta).
\tag{9}
```

One may replace the exact gain by any valid joint-decoder lower bound
$`G_\theta\le\Gamma_{\mathcal F}(\mu_\theta)`$. This gives the joint search
objective $`L_\theta+G_\theta`$. The coupling must preserve the uniform
parent marginals, the output law used in the decoder must be the actual
coupled union law, and all outputs of the insertion must remain in the
same family. Under these conditions, (9) is immediate from the proved
entropy-gain theorem.

For a nonindependent coupling, the independent-union estimate (2) cannot
automatically be reused. Its entropy lower bound must be established for
that coupling. A uniform lower bound making (9) exceed $`\log N`$ under
the frequency assumption $`p_i\le2/5`$ remains the central open step.

## References and scope

- Z. Chase and S. Lovett, *Approximate union closed conjecture*,
  https://arxiv.org/abs/2211.11689, Corollary 3.2 and the subsequent entropy
  argument. Their golden-ratio notation uses the reciprocal convention.
- A. I. Jordan, A. Mühlemann and J. F. Ziegel, *Optimal solutions to the
  isotonic regression problem*, https://arxiv.org/abs/1904.04761, for
  classical isotonic regression on partial orders and consistent losses.
- The supplied paper: https://hexagonmath.org/2612.00374v1. Its ordered
  insertion, group insertion, projection, and conditional-information
  developments must be distinguished from the proposed composition (9).

The conclusions here are a proved framework, a quantitatively specified
missing structural lemma, and explicit limitations of some local tests.
They are not a proof of a universal frequency above $`0.4`$.
