# Toward a universal union-closed frequency bound above 0.4

**Research record — 4 December 2026**

## Status and objective

The objective is a universal constant strictly above **0.4**, with

```math
p_* = \frac{4001}{10000}=0.4001
```

as a concrete first target. **This work does not prove that target.** It proves a strictly more general controlled-coupling lemma, an explicit mechanism that produces extensive entropy gain on uniform fixed-size distributions with frequencies as high as **0.42**, exact insertion and rigidity results, and limitations of several simpler approaches. The remaining uniform structural inequality is stated explicitly below.

The most useful advance is the replacement of a local Gram-matrix restriction by an exact condition on the covariance matrix weighted by the joint history distribution. A finite example proves that this enlarges the permitted coupling class, even when the global correlation bound is kept at one half. A separate example at frequency 0.42 proves that the resulting sequential entropy comparison can succeed where every independent union comparison fails.

Those examples are **not union-closed families**. Their role is to test the strength and limitations of the entropy mechanisms. They are not counterexamples to Frankl's conjecture, nor evidence of a universal numerical bound by themselves.

| Result | Status | What it establishes |
|---|---|---|
| Exact weighted covariance criterion | Proved | A necessary and sufficient condition for preserving the stated correlation control in a sequential extension |
| Strict enlargement beyond Gram transitions | Proved and checked with rational matrices | A coupling globally controlled at one half can require an indefinite local covariance matrix |
| Latent-superset entropy amplification | Proved; explicit rational-log certificates | A sequential entropy gain at frequency 0.42, while all independent multi-unions lose entropy |
| Joint insertion / isotonic transport identity | Proved | The exact maximum upward entropy gain, with rational transport witnesses |
| Pair reserve and zero-reserve classification | Proved | Quantitative corrections and an exact product-of-clone-blocks rigidity statement |
| Universal $`c_{\rm UC}\ge0.4001`$ | **Open in this work** | Requires a uniform inequality exploiting the actual union-closed support and joint realization of all coordinates |

All logarithms below are natural. The proof notes and executable verifiers listed at the end contain the detailed derivations. The earlier refinement to 0.38509156 is preserved separately for completeness; it is not the requested result.

## 1. An exact enlargement of the controlled-coupling step

Let $`\mathcal H`$ be a finite set of histories, let $`\mu`$ be their one-parent probability law, and let $`J`$ be a symmetric joint probability matrix with both marginals $`\mu`$. Suppose the current joint law is controlled at $`\rho`$: for every real function $`g`$,

```math
0\le g^{\mathsf T}(J-\mu\mu^{\mathsf T})g
\le \rho\,g^{\mathsf T}(\mathop{\mathrm{diag}}\nolimits\mu-\mu\mu^{\mathsf T})g.
\tag{1}
```

Write $`x_a`$ for the prescribed next-bit probability after history $`a`$. This section uses presence bits. Given histories $`a,b`$, choose the next two bits with joint-one probability $`r_{ab}`$, preserving the individual probabilities $`x_a,x_b`$. Admissibility is exactly

```math
\max(0,x_a+x_b-1)\le r_{ab}\le\min(x_a,x_b).
\tag{2}
```

Define

```math
C_{ab}=r_{ab}-x_ax_b,\qquad
K=J\circ C,\qquad
D=\mathop{\mathrm{diag}}\nolimits\bigl(\mu_a x_a(1-x_a)\bigr),
```

where $`\circ`$ means entrywise multiplication.

### Theorem 1: exact extension criterion

Under (1) and (2), the extended history law is controlled at the same $`\rho`$ **if and only if**

```math
\boxed{0\preceq K\preceq\rho D.}
\tag{3}
```

**Proof.** Every function on an extended history can be written

```math
f(a,z)=g(a)+(z-x_a)d(a).
```

Preservation of both prescribed conditional marginals makes the mixed terms vanish. Thus its cross-parent covariance is

```math
\mathop{\mathrm{Cov}}\nolimits_{J'}(f,f)
=g^{\mathsf T}(J-\mu\mu^{\mathsf T})g+d^{\mathsf T}Kd,
```

and its one-parent variance is

```math
\mathop{\mathrm{Var}}\nolimits_{\mu'}f
=g^{\mathsf T}(\mathop{\mathrm{diag}}\nolimits\mu-\mu\mu^{\mathsf T})g+d^{\mathsf T}Dd.
```

The inequalities follow from (1) and (3). Conversely, set $`g=0`$ and vary $`d`$. This proves necessity. Degenerate next bits cause no difficulty: admissibility forces their covariance rows to vanish. ∎

The supplied paper uses the sufficient construction $`C_{ab}=\langle u_a,u_b\rangle`$, with a pointwise norm bound. The Schur product theorem supplies the lower inequality in (3), and a quadratic estimate supplies the upper inequality. The exact criterion does not require $`C`$ itself to be positive semidefinite. It constrains the covariance after weighting by the probability of the history pair. This is the mathematical distinction that the finite witness below makes strict. [1, Lemma 2.1]

For fixed $`J,\mu,x`$, (2) and (3) form a semidefinite feasible set. The sequential union entropy objective is

```math
\sum_{a,b}J_{ab}\,h(x_a+x_b-r_{ab}).
\tag{4}
```

It is concave in the transition probabilities. Thus one can optimize the actual entropy increment over the enlarged feasible set. A global proof must also propagate the history law to the next stage; independent optimizations on unrelated marginal states are not enough.

The earlier full-kernel representation remains usable. In absence-rate notation,

```math
B(x,y)=xh(y)+yh(x)-h(xy)
=\sum_{j\ge1}\frac{x(1-x^j)y(1-y^j)}{j(j+1)}.
```

Every globally controlled coupling has nonnegative self-covariance for each feature in this sum. Consequently

```math
\mathbb E_J B\ge\mathbb E_{\mu\otimes\mu}B
=2me-U,
```

where $`m=\mathbb E_\mu x`$, $`e=\mathbb E_\mu h(x)`$, and $`U=\mathbb E_{\mu\otimes\mu}h(xy)`$. The enlargement preserves this positive-feature argument while admitting more ways to evolve the histories.

## 2. A latent-superset construction with global control

Fix integers $`0\lt r\le k\lt n`$. Choose $`S`$ uniformly among the $`k`$-subsets of $`[n]`$, and then choose $`A,B`$, conditionally independently, as uniform $`r`$-subsets of $`S`$.

By symmetry, each parent is uniform on

```math
\mathcal L_{n,r}=\{A\subseteq[n]:|A|=r\}.
```

The coupling is conditionally independent given $`S`$, so its covariance form is positive semidefinite. Its nonconstant eigenvalues are

```math
\lambda_j=
\frac{(r)_j(n-k)_j}{(k)_j(n-r)_j},\qquad j\ge1,
\tag{5}
```

on the nonzero degree spaces, where $`(a)_j=a(a-1)\cdots(a-j+1)`$. They are nonnegative and bounded by

```math
\rho=\lambda_1=\frac{r(n-k)}{k(n-r)}.
\tag{6}
```

The accompanying proof derives (5) from the inclusion-indicator degree filtration; it does not assume a numerical eigenvalue calculation for the enormous state space.

This coupling has a finite sequential description. After $`\ell`$ coordinates, let $`a,b`$ be the two parent presence counts and $`c`$ their overlap count. Put

```math
m=n-\ell,\quad u=a+b-c,\quad \alpha=r-a,\quad\beta=r-b.
```

If $`z`$ is the number of prefix positions that belong to the latent superset but to neither parent, its conditional weights are proportional to

```math
W_z=\binom{\ell-u}{z}\binom{m}{k-u-z}
\binom{k-u-z}{\alpha}\binom{k-u-z}{\beta}.
\tag{7}
```

The next marginal rates are $`\alpha/m,\beta/m`$, even after both histories have been observed. The joint-one probability is

```math
r_{\rm next}=\frac{\alpha\beta}{m}
\mathbb E_W\frac1{k-u-z}.
\tag{8}
```

Exchangeability of the remaining coordinates and their fixed parent counts justify the marginal assertion. The overlap $`c`$ affects (8); the two next marginal rates do not determine the coupling.

### Strict separation from Gram transitions

Take $`(n,r,k)=(35,14,20)`$. Then $`\rho=1/2`$. At prefix length two, the histories $`10`$ and $`01`$ both have next marginal rate $`13/33`$. On these two histories the unweighted covariance matrix has the form

```math
\begin{pmatrix}d&o\\o&d\end{pmatrix},\qquad
d=\frac{13520}{116523},\quad o=\frac{845}{6534}.
```

Its smaller eigenvalue is

```math
d-o=-\frac{845}{63558}<0.
\tag{9}
```

It therefore cannot be a Gram matrix, even if arbitrary history-dependent vectors are allowed. Also

```math
\frac{o}{(13/33)(20/33)}=\frac{13}{24}>0.53.
```

Nevertheless the full history-weighted matrix satisfies $`0\preceq J\circ C\preceq\tfrac12D`$. Every principal minor of both four-by-four matrices was checked exactly. The spectral argument proves global control as well.

For this finite model, rational logarithm enclosures give

```math
1.97989528050634344
\lt H(A\cup B)-H(A)
<1.97989528050634345,
```

and the **ordinary sequential output floor**, conditioning on both parent prefixes, exceeds the input entropy by more than $`0.8117185`$ nats. The latter calculation checks 9,625 occupancy states with exact probability normalization. The useful gain is therefore not entirely information lost by the sequential entropy bound.

This small example establishes strict enlargement of the coupling class. Its independent union also has positive entropy gain; the following larger examples establish a separation from independent comparisons on the same law.

## 3. The enlarged coupling works on a model beyond 0.4

Let $`p=r/n`$, $`t=k/n`$, and

```math
q=2p-\frac{p^2}{t}.
```

Thus each output union bit has presence probability $`q`$. Let

```math
L=\sum_i H((A\cup B)_i\mid A_{\lt i},B_{\lt i})
```

be the usual sequential entropy lower bound.

### Theorem 2: an explicit sequential lower bound

```math
\boxed{L-H(A)\ge
n[h(q)-h(p)]-\log(n+1)-2\log(k+1).}
\tag{10}
```

**Proof.** First generate independent triples across coordinates. In each coordinate, select the latent superset bit with probability $`t`$, and, when it is selected, select the two parent bits independently with probability $`p/t`$. Condition on the event

```math
\mathcal E=\{|S|=k,\ |A|=|B|=r\}.
```

The conditioned distribution is exactly the latent-superset construction. Moreover,

```math
\Pr(\mathcal E)=
\Pr(\mathop{\mathrm{Bin}}\nolimits(n,t)=k)
\Pr(\mathop{\mathrm{Bin}}\nolimits(k,p/t)=r)^2
\ge\frac1{(n+1)(k+1)^2},
```

because each displayed integer mean is a mode of its binomial distribution.

Write $`W_i=(A_i,B_i)`$. Conditioning leaves the individual $`W_i`$ marginals equal to their reference marginals. Relative-entropy data processing therefore gives

```math
\mathop{\mathrm{TC}}\nolimits(W)
=\sum_iH(W_i)-H(W)
\le-\log\Pr(\mathcal E)
\le\log(n+1)+2\log(k+1).
```

As the union bit is a function of $`W_i`$,

```math
H((A\cup B)_i\mid W_{\lt i})
\ge H((A\cup B)_i)-I(W_i;W_{\lt i}).
```

Summing proves $`L\ge nh(q)-\mathop{\mathrm{TC}}\nolimits(W)`$. Finally $`H(A)=\log\binom nr\le nh(p)`$. ∎

For global control $`\rho=1/2`$, choose

```math
t=\frac{2p}{1+p}.
```

Then

```math
q=\frac{3p-p^2}{2}.
```

The strict inequality $`h(q)>h(p)`$ holds for

```math
0\lt p<\frac{5-\sqrt{17}}2
=0.438447187\ldots.
\tag{11}
```

Indeed $`p\lt q<1-p`$ is equivalent to this range when $`p<1/2`$. Consequently (10) is positive for all sufficiently large compatible integers, and its gain is linear in $`n`$. This is a theorem about uniform fixed-size distributions extending well beyond frequency $`0.4`$, under global correlation control $`1/2`$.

### Explicit separation at frequency 0.42

The exact verifier proves the following lower bounds. In the independent column, the claim applies simultaneously to every integer number $`j\ge2`$ of independent parents.

| Parameters | Parent frequency | Sequential latent-superset gain | Independent-union loss |
|---|---:|---:|---:|
| $`n=1400,r=560,k=800`$ | $`0.4`$ | $`L-H(A)>6.45275667`$ | $`H(A)-H(A_1\cup\cdots\cup A_j)>20.18591955`$ |
| $`n=3550,r=1491,k=2100`$ | $`0.42`$ | $`L-H(A)>9.74067367`$ | $`H(A)-H(A_1\cup\cdots\cup A_j)>139.76526000`$ |

Both couplings have $`\rho=1/2`$. To see the independent bound, use

```math
H(A_1\cup\cdots\cup A_j)
\le n h(1-(1-p)^j)\le n h(2p-p^2),
```

for these values of $`p`$, while

```math
H(A)\ge nh(p)-\log(n+1).
```

The resulting strict inequalities were certified by rational bounds for logarithms. They do not depend on floating-point signs.

## 4. What this does not yet remove

The paper's single-survival relaxation has an obstruction near $`0.385116`$. That is a limitation of its retained information, not a counterexample family. In that model, a live pair is already granted the maximal binary entropy $`\log2`$; increasing the covariance cone cannot improve that upper allowance. Its middle and low limiting comparisons likewise have obstructions that survive a purely local enlargement. [1, Section 7]

Accordingly, Theorem 1 is not by itself a proof that the paper's entire scalar relaxation can reach $`0.4`$. The important additional feature is the consistent evolution of the joint history state. Every signal that changes a designated coordinate's posterior must be a real coordinate of the same uniform family and must satisfy the frequency hypothesis when it is itself designated. The scalar obstruction does not supply this full joint realization.

The layer examples demonstrate that the larger coupling mechanism has capacity beyond $`0.4`$. They do not provide the uniform structural estimate that would make it work for every hypothetical union-closed counterexample.

The examples also do not show that the paper's existing Gram constructions fail on fixed-size layers. Strict containment of feasible coupling classes and separation from independent unions are the two claims established here; a comparison of their optimal universal bounds remains open.

## 5. A precise sufficient target using joint insertion

For a positive law $`\nu`$ on a finite inclusion poset $`\mathcal F`$, define

```math
\Gamma_{\mathcal F}(\nu)
=\max_{X\sim\nu,\ X\subseteq Y\in\mathcal F}
\{H(Y)-H(X)\}.
```

The proved finite-poset identity is

```math
\boxed{
\Gamma_{\mathcal F}(\nu)
=\min_{\omega\text{ inclusion-increasing}}D(\nu\Vert\omega).
}
\tag{12}
```

The minimizing probability masses are the isotonic least-squares fit of $`\nu`$. Rational input masses admit an exact certificate: an increasing fitted law, an upward transport from $`\nu`$ to that law, and transport only between equal fitted masses. The proof and its extension to arbitrary positive reference laws are in the insertion note. The isotonic ingredients are classical; the application and explicit transport formulation are what is used here. [3]

For any valid coupling $`\theta`$ of uniform members of a union-closed family of size $`N`$, let $`\nu_\theta`$ be its union law and let $`L_\theta\le H(\nu_\theta)`$ be a proved entropy lower bound. Then

```math
\boxed{\log N\ge L_\theta+\Gamma_{\mathcal F}(\nu_\theta).}
\tag{13}
```

A certified decoder gain may replace the exact $`\Gamma`$. This combines stronger coupling with entropy amplification by legal insertions. It must use the actual output law of that coupling; independent-union bounds cannot be silently reused for dependent parents, and gains for different laws cannot simply be added.

### An explicit open lemma sufficient for 0.4001

For independent uniform parents, Chase–Lovett gives

```math
H(A\cup B)\ge\varphi(1-p)\log N,
\qquad \varphi=\frac{1+\sqrt5}{2}.
\tag{14}
```

It would suffice to prove the following statement:

> Whenever all coordinate frequencies are at most $`p_*=0.4001`$, the independent union law $`\nu`$ satisfies
> ```math
> \Gamma_{\mathcal F}(\nu)\ge0.03\log N.
> \tag{15}
> ```

Indeed,

```math
\varphi(1-p_*)+0.03
>1+\frac{6579967}{10^{10}}>1,
```

where the exact rational estimate $`\varphi>1618033/10^6`$ suffices. Equations (13)–(15) would contradict the support ceiling and prove $`c_{\rm UC}\ge0.4001>0.4`$. Equation (14) is the known independent entropy estimate; (12) is proved here; **(15) is unproved**. [2]

The required coefficient at exactly $`p=0.4`$ is

```math
1-\frac35\varphi=\frac{7-3\sqrt5}{10}
=0.02917960675006309\ldots.
```

At $`p_*=0.4001`$ it is approximately $`0.02934141015`$. A constant-size improvement, or one that vanishes relative to $`\log N`$, cannot meet this target uniformly.

There is an explicit combinatorial form of (15). Let

```math
c(C)=\#\{(A,B)\in\mathcal F^2:A\cup B=C\}.
```

Then $`\nu(C)=c(C)/N^2`$. If $`P`$ are the constant pools in the increasing isotonic fit of the count vector and $`\bar c_P`$ is the average count on a pool, the left side of (15) is exactly

```math
\frac1{N^2}\sum_P\sum_{C\in P}
c(C)\log\frac{c(C)}{\bar c_P}.
\tag{16}
```

Thus the missing estimate concerns actual union multiplicities and inclusion relations, rather than an arbitrary collection of posterior marginals. An alternative is to prove a uniform contradiction directly from (13) using the enlarged coupling class, without passing through the particular independent-law conjecture (15).

## 6. What the pair calculations rule out

The companion pair note proves an explicit positive correction for two coordinates. In absence-bit notation, let a conditional pair table have means $`a,b`$, covariance $`c`$, and off-diagonal masses $`\alpha=P(10),\beta=P(01)`$. For two independent parent tables $`P,Q`$, with primed quantities for the second table,

```math
R_{12}(P,Q)
\ge8(c^2\beta'^2+c'^2\beta^2)
+32(a'c\beta'-ac'\beta)^2.
\tag{17}
```

Here $`R_{12}`$ is the exact difference between joint output-pair entropy and the ordinary sequential independent-output floor. The coefficient (8) is sharp in this form. Averaging independent histories and both coordinate orientations gives a nonnegative polynomial certificate $`\Psi`$. A paired order with

```math
\frac{\sum\Psi}{H(A)}>1-\frac35\varphi
```

would force that family's maximum frequency above $`0.4`$.

There is also an exact rigidity theorem: if the fair-orientation reserve is zero for every pair after every possible prefix set, the law is a product of independent clone blocks and deterministic coordinates. Uniformity then forces each nonconstant block to be fair. This gives a frequency at least (1/2), but it supplies no dimension-free quantitative stability by itself.

For every Boolean law, the total exact gain from arbitrary independent block readings is bounded by

```math
2\mathop{\mathrm{TC}}\nolimits(A)
=2\left[\sum_iH(A_i)-H(A)\right].
\tag{18}
```

Uniform fixed-size layers have total correlation only $`O(\log n)`$ and entropy of order $`n`$, so all these normalized gains vanish. More elaborate near-clone countermodels also satisfy global Reimer and many projection-support tests while retaining vanishing normalized independent reserve. Those countermodels are not union-closed. They show precisely why a successful conversion must use large-scale closure and consistency, rather than only marginal frequencies, total correlation, and local support tests.

One exact identity that can link posterior evolution to the coordinates carrying information is

```math
\mathbb E\left[(\mathbb E[X_i\mid X_S,X_j]
-\mathbb E[X_i\mid X_S])^2\mid X_S\right]
=\frac{\mathop{\mathrm{Cov}}\nolimits(X_i,X_j\mid X_S)^2}
{\mathop{\mathrm{Var}}\nolimits(X_j\mid X_S)},
\tag{19}
```

with value zero when the denominator vanishes. It follows by writing the binary conditional expectation as an affine function of (X_j). Any use of (19) toward the target must also account for the frequencies, entropy, and support of the revealing coordinates. The identity alone does not establish the required uniform gain.

## 7. The next proof obligation

The next useful task is to enforce joint consistency of the designated coordinate, its revealing signals, and the evolving coupled histories, while retaining the exact weighted matrix condition (3). The critical questions are:

1. Can the scalar survival obstruction be lifted to such a jointly consistent state under a cap of (0.4001) on **every** coordinate? If it can, the proposed state is still too weak.
2. Can a uniform dual inequality make the combined score in (13) exceed $`\log N`$, or can the collision-count estimate (15) be proved?
3. Can that inequality be represented with rational positive-semidefinite and entropy witnesses that remain valid for every state arising from an actual uniform union-closed family?

A finite collection of successful examples cannot substitute for the second step. The current results justify pursuing the enlarged state and identify several inadequate shortcuts. They do not complete the universal (0.4) argument.

## Reproducibility and accompanying files

The verification archive includes:

- `kernel_strengthening/latent_pool_coupling.md`: complete coupling, spectrum, sequential entropy, and separation proofs.
- `kernel_strengthening/verify_latent_pool.py`: exact rational matrix checks, logarithm enclosures, the 9,625-state sequential check, and the (0.42) separation certificate; Python standard library only.
- `insertion_generalization/insertion_theorems.md`: block decoder identity, monotone block hierarchy, exact isotonic transport duality, weighted extension, and a strict local example.
- `insertion_generalization/target_above_point_four.md`: the precise open amplification lemma and its scope.
- `verify_isotonic_insertion.py`: exact rational transport witnesses and 13,120 exhaustive small-support checks; Python standard library only.
- `frankl_pair_reserve/pair_reserve.md` and `global_rigidity_and_obstruction.md`: pair correction, exact rigidity, and quantitative obstructions.
- `frankl_pair_reserve/verify_pair_reserve.py`: 7,056 exact rational identities, 984 high-precision entropy checks, and 40 mixture checks; requires `mpmath`.
- The earlier `stage_price_refinement` note, verifier, and pinned source extracts. They prove a paper-level corollary at (0.38509156), conditional on the published certificate's established inputs, and are retained only as a separate completed calculation.

Typical commands from the extracted archive root are:

```sh
python kernel_strengthening/verify_latent_pool.py
python verify_isotonic_insertion.py --exhaustive
python frankl_pair_reserve/verify_pair_reserve.py
python kernel_strengthening/verify_stage_price_refinement.py
```

The verifiers supplement the analytic proofs; finite experiments do not prove continuum statements. No new Lean formalization or universal (0.4) certificate is claimed. The isotonic and inclusion-operator ingredients are classical, and no literature-priority claim is made for them.

## References

1. Asaka Astronage, *A strict 38.50905% frequency bound for union-closed families*, [Hexagon 2612.00374v1](https://hexagonmath.org/2612.00374v1), 4 December 2026. In particular, Lemma 2.1 and Section 7. Published certificate snapshot: [67375c795007517d947ea4bf97e092bfc8dc4fb9](https://github.com/Asaka-Astronage/frankl-3850905/tree/67375c795007517d947ea4bf97e092bfc8dc4fb9).
2. Zachary Chase and Shachar Lovett, *Approximate union closed conjecture*, [arXiv:2211.11689](https://arxiv.org/abs/2211.11689), Corollary 3.2 and Claim 4.1.
3. Alexander I. Jordan, Anja Mühlemann, and Johanna F. Ziegel, *Optimal solutions to the isotonic regression problem*, [arXiv:1904.04761](https://arxiv.org/abs/1904.04761).
4. David Reimer, *An Average Set Size Theorem*, [Combinatorics, Probability and Computing](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/an-average-set-size-theorem/88D85977CB6F33F1FED3827D995E09DD), 2003.
5. Yunjiang Jiang, *Entropy bounds and global couplings for union-closed families*, [arXiv:2609.08291](https://arxiv.org/abs/2609.08291), 2026. Global coupling is already part of the literature; the present calculation concerns the exact history-weighted transition condition and the explicit latent-superset test.
