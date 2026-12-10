# Exact coupling, monotone weights, and a tensor lift for Frankl's conjecture

Research note — October 7, 2026

## Status

This note does **not** prove the union-closed sets conjecture. It proves an exact characterization of zero entropy gain under all self-couplings, a tensor-and-dyadic lifting reduction from increasing weights to ordinary unweighted families, and an equivalence between Frankl's conjecture and a precise unrestricted-coupling statement. It also records two obstructions to simpler approaches and an exact dual certificate that would finish the argument.

The mathematical arguments below are self-contained. Their novelty has not been established, and they have not received an independent external audit. No headline theorem in the OpenAI manuscript collection is assumed. The accompanying Python program performs exact finite checks of auxiliary constructions, not a verification of Frankl's conjecture.

## 1. Definitions

Let E be a finite ground set. A nontrivial family means a nonempty family F of subsets of E with union F nonempty. Frankl's conjecture asserts that a nontrivial finite union-closed family has an element belonging to at least half of its members.

For a probability law mu on 2^E, let Pi(mu,mu) denote the couplings with both marginals mu. All entropy in this note uses natural logarithms. Define

```math
\Gamma(\mu)=\max_{\pi\in\Pi(\mu,\mu)} H_\pi(X\cup Y)-H(\mu).
```

The maximum exists by compactness and continuity. The diagonal coupling Y=X shows that Gamma(mu) is nonnegative.

A law is inclusion-increasing on its support F when

```math
A\subseteq B,\quad A,B\in F\quad\Longrightarrow\quad \mu(A)\le\mu(B).
```

This is monotonicity of individual atom masses, not stochastic monotonicity and not positive association.

## 2. Exact zero-gain characterization

### Theorem 1

For every probability law mu on a finite power set, the following are equivalent:

1. Gamma(mu)=0.
2. Its support F is union-closed, and its atom masses are inclusion-increasing on F.
3. For every A,B in 2^E,
   ```math
   \mu(A\cup B)^2\ge\mu(A)\mu(B).
   ```

When these conditions hold, for every coupling and nu=Law(X union Y),

```math
H(\nu)+D(\nu\Vert\mu)\le H(\mu).
```

The only coupling attaining H(X union Y)=H(mu) is the diagonal coupling.

### Proof

First suppose A and B belong to the support but C=A union B does not. Put a=mu(A), b=mu(B), relabel so a>=b>0, and epsilon=b/2. Start from the diagonal coupling, subtract epsilon at (A,A) and (B,B), and add epsilon at (A,B) and (B,A). Both full set-valued marginals remain mu. The union law changes masses

```math
(a,b,0)\longmapsto(a-b/2,b/2,b)
```

at A,B,C.

Splitting the mass b into two equal halves increases entropy by b log 2. The further two-atom change (a,b/2) to (a-b/2,b) does not decrease entropy: the sum is fixed, and the new pair lies between the original pair and its transposition since a>=b. Hence Gamma(mu)>=b log 2>0.

Next suppose A is properly contained in B and a=mu(A)>mu(B)=b>0. The same diagonal perturbation, with

```math
0<\varepsilon<\min\{b,(a-b)/2\},
```

moves output mass epsilon from A to B. Its entropy derivative at zero is log(a/b)>0. Thus Gamma(mu)>0. These two arguments prove that (1) implies (2).

Conversely assume (2). For every coupling, U=X union Y lies in F and mu(U)>=mu(X). Therefore

```math
H(\nu)+D(\nu\Vert\mu)
=-\mathbb E\log\mu(U)
\le-\mathbb E\log\mu(X)=H(\mu).
```

Nonnegativity of relative entropy and the diagonal coupling prove (1). If equality of entropies holds, D(nu||mu)=0, so nu=mu. Since U contains X and their expected cardinalities agree, U=X almost surely. Similarly U=Y almost surely, proving uniqueness of the diagonal coupling.

Finally, (3) forces closure because a missing union would give zero on the left and a positive quantity on the right. For A contained in B within the support, (3) becomes mu(B)^2>=mu(A)mu(B), hence mu(B)>=mu(A). Conversely, (2) gives mu(A union B)>=max(mu(A),mu(B)) for supported A,B, which implies (3); when either atom is unsupported, the right side is zero. QED.

### Corollary: an exact uniform escape amount

If mu is uniform on a family of size M that is not union-closed, the perturbation above gives entropy gain exactly

```math
\frac{\log 2}{M}.
```

This uses one missing union, not a positive proportion of missing unions. It does not assert a dimension-free gain.

### Other concave uncertainty functionals

Let Phi(mu)=sum_A phi(mu(A)), with phi continuously differentiable and strictly concave on (0,1], continuous at zero. The same zero-gain classification holds for maximizing Phi(Law(X union Y)) over all self-couplings.

For the necessity, the missing-union perturbation is a strict majorization improvement, and transferring mass between a misordered comparable pair strictly increases a strictly concave sum. For sufficiency, restrict to the closed support, where all masses are positive. Concavity gives

```math
\Phi(\nu)-\Phi(\mu)
\le\sum_A\phi'(\mu(A))(\nu(A)-\mu(A))
=\mathbb E[\phi'(\mu(U))-\phi'(\mu(X))]\le0.
```

Thus replacing Shannon entropy by the concave power sum sum sqrt(mu(A)), for example, does not remove the exact zero-gain obstruction when *all* couplings are allowed.

## 3. Increasing weights can be converted to an unweighted counterexample

### Theorem 2: tensor-and-dyadic lift

Suppose F is a nontrivial finite union-closed family on [n], and w:F to (0,infinity) is inclusion-increasing. Put

```math
\mu(A)=\frac{w(A)}{\sum_{B\in F}w(B)},\qquad p_i=\Pr_\mu(i\in A).
```

If max_i p_i<1/2, there is a nontrivial finite *unweighted* union-closed family all of whose element frequencies are strictly less than 1/2.

More quantitatively, write delta=1/2-max_i p_i. The construction works with any integer r>delta^{-2}.

### Proof

Scale weights so min w=1. Take r disjoint copies of [n]. For a tuple A=(A_1,...,A_r) in F^r, define

```math
W(\mathbf A)=\prod_{j=1}^r w(A_j),\qquad
k(\mathbf A)=\lfloor\log_2 W(\mathbf A)\rfloor,
\qquad K=\max_{\mathbf A} k(\mathbf A).
```

Let [K] be a further, disjoint auxiliary ground set. Define

```math
\mathcal G_r=\{\mathbf A\sqcup S:\mathbf A\in F^r,
\ S\subseteq[k(\mathbf A)]\}.
```

Every auxiliary fiber is a full Boolean cube on an initial segment, not merely a chain of initial segments.

**Closure.** If C_j=A_j union B_j, then C_j belongs to F and w(C_j)>=max(w(A_j),w(B_j)). Consequently k(C)>=max(k(A),k(B)). Thus S union T is an allowed auxiliary subset above C whenever S and T are allowed above A and B. Therefore G_r is union-closed.

**Bounded distortion of base masses.** The fiber above A has size 2^{k(A)}. Let nu_r be the projection of the uniform law on G_r to F^r. Since

```math
\frac12W(\mathbf A)<2^{k(\mathbf A)}\le W(\mathbf A),
```

comparison of normalizing constants gives

```math
\frac12\le\frac{\nu_r(\mathbf A)}{\mu^{\otimes r}(\mathbf A)}\le2.
```

Both laws are invariant under permutations of the r blocks. For each original coordinate i, put

```math
Z_i(\mathbf A)=\frac1r\sum_{j=1}^r1_{\{i\in A_j\}}.
```

Every copy of i under nu_r has inclusion probability E_nu_r Z_i. Moreover

```math
\begin{aligned}
|\mathbb E_{\nu_r}Z_i-p_i|
&\le\mathbb E_{\nu_r}|Z_i-p_i|\\[0pt]
&\le2\mathbb E_{\mu^{\otimes r}}|Z_i-p_i|\\[0pt]
&\le2\sqrt{p_i(1-p_i)/r}\le r^{-1/2}.
\end{aligned}
```

For r>delta^{-2}, every original coordinate copy is therefore still present with probability strictly below 1/2.

**Auxiliary coordinates.** Conditional on A, S is uniform on 2^{[k(A)]}. The inclusion probability of auxiliary coordinate ell is exactly

```math
\Pr(\ell\in S)=\frac12\nu_r\{\mathbf A:k(\mathbf A)\ge\ell\}.
```

There is an A_0 with w(A_0)=1. The tuple (A_0,...,A_0) has k=0 and positive nu_r mass. Hence every auxiliary coordinate that exists also has inclusion probability strictly less than 1/2. If K=0, there are no auxiliary coordinates to check.

Finally, F contains a nonempty member, so G_r is nontrivial. This gives the required ordinary counterexample. QED.

### Why replication is necessary

Rounding a single weight to a power of two can noticeably change a marginal. After replication, the density distortion remains bounded by two, while a fixed coordinate's block average has variance O(1/r). Exchangeability turns this average control into control of each original coordinate copy. The auxiliary cube construction places the new coordinates at **strictly** less than one half, which is essential: a coordinate exactly at one half would destroy the counterexample.

## 4. Exact equivalence with unrestricted entropy growth

### Theorem 3

The following universal statements are equivalent:

- **UC:** Every nontrivial finite union-closed family satisfies Frankl's one-half conclusion.
- **W:** Every positive inclusion-increasing probability law on a nontrivial finite union-closed support has an element of probability at least one half.
- **E:** For every random finite set X with H(X)>0 and every coordinate probability below one half, some self-coupling (X,Y) satisfies H(X union Y)>H(X).

### Proof

UC implies W by the contrapositive of Theorem 2. W implies E by Theorem 1: failure of strict gain would give precisely an increasing law on a union-closed support. E implies UC by taking X uniform on a hypothetical counterexample. A nonempty singleton family trivially satisfies Frankl, so that counterexample has H(X)>0. Every union stays in the same support, whose maximum entropy is H(X), contradicting E. QED.

The equivalence does not prove any of these three universal statements. It shows that the unrestricted-coupling proposal is neither a casually strengthened conjecture nor an already-available consequence of a scalar entropy inequality. The exact missing assertion concerns the coordinate marginals of inclusion-increasing laws on union-closed supports.

## 5. A concrete obstruction to a restricted one-letter strategy

A tempting relaxation keeps two conditional-mean histories independent, then optimizes only the coupling of the current bits. That relaxation cannot yield a universal half-threshold local inequality by itself.

Let P,Q be independent and identically distributed with

```math
\Pr(P=1/3)=9/10,\qquad\Pr(P=1)=1/10.
```

Given P,Q, allow *any* pair of Bernoulli bits B,C with respective means P,Q. The average input mean is 2/5. The average conditional input entropy is

```math
\mathbb E h(P)=\frac9{10}h(1/3).
```

Whenever P=1 or Q=1, the OR bit is deterministic. The only branch with possible OR entropy is P=Q=1/3, of probability 81/100. Its entropy is at most log 2. Therefore

```math
\mathbb E H(B\lor C\mid P,Q)\le\frac{81}{100}\log2
<\frac9{10}h(1/3).
```

The strict inequality is exact: h(1/3)=log3-(2/3)log2, so it is equivalent to 3^{30}>2^{47}.

This is **not** a counterexample to unrestricted entropy growth and not a barrier for every Bellman profile. It rules out an inequality based only on these independent mean histories and the displayed averaged conditional OR entropy.

For actual coupled binary sequences put Z=X OR Y and W_i=(X_{<i},Y_{<i}). The chain rule gives exactly

```math
\begin{aligned}
H(Z)-H(X)=\sum_i\bigl[&H(Z_i\mid W_i)-H(X_i\mid X_{\lt i})\\[0pt]
&+I(Z_i;W_i\mid Z_{\lt i})\bigr].
\end{aligned}
```

The last term is often discarded in local lower bounds. Retaining it, or coupling the histories differently, is necessary to escape the elementary obstruction above. This note proves no sufficient lower bound on that reserve term.

## 6. A stronger Hall-injection claim is false

Another tempting sufficient statement is that some coordinate i admits an injection

```math
\{A\in F:i\notin A\}\longrightarrow\{B\in F:i\in B\}
```

that maps each A to a superset B. This would prove Frankl immediately and would also handle every inclusion-increasing weight. It is stronger than necessary and false.

On ground set {1,...,6}, encode a subset A by sum_{i in A} 2^{i-1}. Consider the 22-member family with masks

```
7,14,15,17,19,23,27,31,44,46,47,49,51,53,55,56,57,59,60,61,62,63.
```

It is union-closed. Its coordinate counts are (16,14,14,14,16,14), so it is not a Frankl counterexample.

For each coordinate the following table gives a collection L of absent-side sets and its entire neighborhood N(L) on the present side, under inclusion. In all six rows, |L|=|N(L)|+1, obstructing the injection.

| Coordinate | L (bitmasks) | N(L) (bitmasks) |
|---|---|---|
| 1 | 44,46,60,62 | 47,61,63 |
| 2 | 56,57,60,61 | 59,62,63 |
| 3 | 17,19,27,49,51,57,59 | 23,31,53,55,61,63 |
| 4 | 17,19,23,49,51,53,55 | 27,31,57,59,61,63 |
| 5 | 14,15,46,47 | 31,62,63 |
| 6 | 7,15,23,31 | 47,55,63 |

These are exact finite witnesses checked by the supplied program; the matching discovery itself is not relied upon. Adding the empty set leaves all six displayed obstructions intact.

## 7. A precise mixed-coordinate certificate

Fix a nontrivial finite union-closed F on E. Call U a relative upper family if U is a nonempty subset of F and A in U, A contained in B in F implies B in U.

Consider the certificate assertion: there are numbers a_i>=0 with sum_i a_i=1 such that

```math
\sum_{A\in U}\left(2\sum_{i\in A}a_i-1\right)\ge0
\quad\text{for every relative upper family }U.
\tag{C}
```

For this fixed F, (C) is equivalent to saying that every nonnegative inclusion-increasing probability mass on F has some coordinate marginal at least 1/2. Thus the universal validity of (C) is equivalent to Frankl by Theorem 3. It remains **unproved** here.

### Duality proof

Every nonnegative increasing mass function is a nonnegative linear combination of indicators of relative upper families: order its distinct values and take successive superlevel sets. After normalization, the corresponding probability law is a convex combination of uniforms on such upper families. Consequently, for any coordinate weight a,

```math
\min_{\mu\text{ increasing probability}}\sum_i a_i\Pr_\mu(i\in A)
=\min_{U\text{ relative upper}}\frac1{|U|}\sum_{A\in U}\sum_{i\in A}a_i.
```

The two domains (coordinate weights and increasing laws) are finite-dimensional compact convex polytopes. Finite minimax for their bilinear pairing gives

```math
\min_{\mu\text{ increasing}}\max_i\Pr_\mu(i\in A)
=\max_{a\in\Delta_E}\min_{U\text{ relative upper}}
\frac1{|U|}\sum_{A\in U}\sum_{i\in A}a_i.
```

This proves the equivalence with (C). Allowing zero masses causes no issue: add a positive constant to every mass and renormalize, then pass to the limit.

### Equivalent flow certificate

By finite-dimensional cone duality, (C) is equivalent to finding a as above, nonnegative flows f_{A,B} for comparable pairs A properly contained in B in F, and nonnegative residuals r_A such that

```math
2\sum_{i\in A}a_i-1
=\sum_{B\subsetneq A}f_{B,A}-\sum_{C\supsetneq A}f_{A,C}+r_A
\quad(A\in F).
\tag{F}
```

Indeed the cone of nonnegative increasing mass vectors is defined by mu(A)>=0 and mu(B)-mu(A)>=0 for comparable A<B. Its dual is generated by the coordinate vectors and the differences e_B-e_A, giving exactly (F).

For verification of sufficiency, multiply (F) by an increasing mass mu(A) and sum:

```math
2\sum_i a_i\Pr_\mu(i\in A)-1
=\sum_{A\subsetneq B}f_{A,B}(\mu(B)-\mu(A))+\sum_A r_A\mu(A)\ge0.
```

This is an exact candidate interface for an amended pruning/rank argument. Unlike a coordinatewise upward injection, it permits mixing coordinate directions. No construction of these flows for arbitrary F is supplied.

## 8. Relation to the starting pool

The Courtade–Kumar manuscript (family 119) motivates optimizing over coupled laws while retaining full constraints; its actual joining cost is not the OR cost, so its low-support optimizer is not imported. The discrete-convexity manuscript (family 175) motivates exact union constraints and carefully controlled couplings. Its coordinatewise categorical construction preserves Bernoulli product laws, not arbitrary uniform family laws. The diagonal perturbations in Theorem 1 preserve the entire family law exactly.

The Seymour manuscript (family 173) motivates a pruning problem with costs paid by the surviving configuration, but the coordinatewise matching version fails by Section 6. Section 7 is the mixed-coordinate replacement that would require a genuinely new structural argument.

None of these methodological connections certifies the main theorem of a source manuscript, and none is used as a premise of Theorems 1–3.

## 9. Reproducibility and limitations

Run `python3 verify_exact.py` in the same directory. The script uses only the standard library, integer arithmetic, and `fractions.Fraction`. It checks:

- all 6,560 nonzero mass vectors in {0,1,2}^8 for the algebraic equivalence in Theorem 1;
- exact full marginals and output masses of a missing-union diagonal perturbation;
- three finite dyadic lifts, including closure, fiber sizes, block exchangeability, density distortion, and auxiliary-coordinate rarity;
- the exact integer inequality for the one-letter obstruction;
- the six exact Hall witnesses of Section 6.

The script writes `exact_checks.json`. These tests supplement the proofs; they do not prove a universal marginal inequality or improve an unconditional Frankl constant. Earlier exploratory numerical searches are deliberately not included in the release bundle.

## References and source locations

1. Justin Gilmer, *A constant lower bound for the union-closed sets conjecture*, arXiv:2211.09055, v2 (2022). https://arxiv.org/abs/2211.09055
2. Zachary Chase and Shachar Lovett, *Approximate union closed conjecture*, arXiv:2211.11689 (2022). https://arxiv.org/abs/2211.11689
3. Lei Yu, *Dimension-Free Bounds for the Union-Closed Sets Conjecture*, arXiv:2212.00658, v2; Entropy 25 (2023), 767. https://arxiv.org/abs/2212.00658
4. Jingbo Liu, *Improving the Lower Bound for the Union-closed Sets Conjecture via Conditionally IID Coupling*, arXiv:2306.08824 (2023). https://arxiv.org/abs/2306.08824
5. OpenAI, *Sharp binary-information contraction on the discrete cube* (September 24, 2026), particularly `build/sections/canonical.tex`. https://github.com/openai/math/tree/main/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026
6. OpenAI, *Talagrand's discrete-convexity conjecture* (September 23, 2026), particularly `build/source/sections/03_density.tex`. https://github.com/openai/math/tree/main/preprints/Talagrands-discrete-convexity-conjecture-September-23-2026
7. OpenAI, *A proof of Seymour's second-neighborhood conjecture* (September 23, 2026), particularly `build/source/02-pruning.tex`. https://github.com/openai/math/tree/main/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026

The historical references situate the entropy and coupling approaches; they are not claimed to establish or refute the specific equivalence theorem in this note. No priority claim is made.
