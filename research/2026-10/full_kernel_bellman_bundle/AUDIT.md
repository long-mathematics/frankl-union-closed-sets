# Audit report: full-kernel Bellman theorem for Liu's Example 4

## Verdict

The proof survives the audit **after several repairs**.  The resulting
argument is a computer-assisted proof of

```math
K_4(x,y)\ge C_*\bigl(xH(y)+yH(x)-H(xy)\bigr)
\qquad (x,y\in[0,1]),
```

and hence of

```math
c_{\mathrm{UC}}\ge
0.3828852599667977965582045552029098018703\ldots.
```

The supplied verifier rigorously encloses this constant and proves that it
is strictly larger than Costa--Sadhu's published
`0.3828852549667978` bound.

This is not an independent peer review.  It is an adversarial internal
audit of the formulas, reductions, source usage, interval implementation,
and compiled manuscript.

## 1. External-source checks

The audit checked the argument against the primary sources.

- Liu's Example 4 gives

  ```math
  \Pi_{s,t}(0,0)=\bar s\bar t+a(s)a(t)
  (\bar s\wedge\bar t-\bar s\bar t),
  ```

  with the stated piecewise choice of `a`.  Under `x=1-s`, `y=1-t`,
  this is exactly the manuscript's `r_4(x,y)`.
- Liu's conditionally IID construction places the induced law in
  $`\mathcal C_3(P)`$, the weak closure of convex combinations of
  square product measures with the prescribed common marginal.
- Liu's entropy criterion has exactly the infimum direction used in the
  manuscript.
- Costa--Sadhu prove the current bound
  `0.3828852549667978` and define their product ceiling by

  ```math
  J(x)=xH(x)-\tfrac12H(x^2),\qquad
  \widehat m=\tfrac12+\max J/\log2.
  ```

  These are exactly the constants appearing here.

## 2. Analytic checks

The following identities and reductions were independently recalculated.

1. **PSD identity.**

   ```math
   xH(y)+yH(x)-H(xy)
   =xy\sum_{k\ge1}\frac{(1-x^k)(1-y^k)}{k(k+1)}.
   ```

   The series is nonnegative and uniformly dominated by
   $`\sum 1/(k(k+1))`$, so the endpoint and monotone-convergence passages
   are valid.

2. **Critical constants.**  Direct differentiation gives

   ```math
   J'(x)=-[(1-x)\log(1-x)+x\log(1+x)],
   ```

   and `J'''<0`; hence `J` has one interior maximizer.  The formulas for
   `m_*`, `C_*`, `w_0`, `w_4`, and `w_4 C_*=w_0` are correct.

3. **Conditionally IID Jensen passage.**  For a finite mixture
   $`\rho=\sum_i\lambda_iQ_i^{\otimes2}`$, Jensen applies separately to
   every PSD feature.  Bounded continuity handles weak limits; monotone
   convergence handles the infinite feature sum.

4. **Example 4 geometry.**  Symbolic differentiation confirmed

   ```math
   aL-1=\frac{2x^2-1}{4x^2(x-1)},
   ```

   the exact formulas for `L^2` and `(L^2)'`, and the monotonicity needed
   on `[0.685,0.697]`.

5. **Region coverage.**  The proof exhausts the square by:
   - the analytic strip `min(x,y)<=0.1`;
   - the analytic equality neighborhood;
   - the three compact low/middle parameter boxes;
   - the high region `max(x,y)>=1/sqrt(2)`, reduced to two scalar
     inequalities plus analytic tails.

6. **Union-closed deduction.**  Complementing a measure of mean at most
   `c` produces `P` of mean at least `1-c`; the Bellman factor is therefore
   at least `(1-c)/m_*`, which is greater than one for every
   `c<1-m_*`.  Liu's criterion then gives the claimed bound.

## 3. Repairs made during the audit

### Proof repairs

- Added a proof that
  $`0\le r_4(x,y)\le1/2`$ on `[0,1/sqrt(2)]^2`; this is needed before
  intersecting interval evaluations with `[0,1/2]`.
- Added the missing sign chain proving that `L` is increasing on the local
  equality interval.
- Added the elementary justification for `G''<0` and expanded the
  small-`t` scalar tail argument.
- Clarified the one-sided derivative hull used across the nondifferentiable
  locus of `min(x,y)`.

### Verifier repairs

- Corrected a dormant reciprocal-order issue for negative intervals.
  No certified box used a negative denominator, but the interval class is
  now correct in that case.
- Removed an unjustified derivative clamp in the middle-branch
  parameterization.  The proof still passes with the unrestricted computed
  derivative interval.
- Set all ordinary `Decimal` scalar arithmetic to the 85-digit guard
  context.  The earlier script otherwise inherited Python's 28-digit
  default for stray operations such as complements and midpoints.
- Added rigorous enclosures of `q_*`, `J_*`, `m_*`, `C_*`, and `1-m_*`,
  including the strict numerical improvement over Costa--Sadhu.

After these changes, the box counts remained the same and all margins
remained positive.

## 4. Interval-verification results

At 55 output digits with 30 guard digits:

```text
verified exact full-kernel Bellman inequalities
q* [ 0.6909077387254077545572611165046429183807812349958 ,
     0.6909077387254077545572611165046429183807812349960 ]
1-m* [ 0.3828852599667977965582045552029098018703202309718970947 ,
       0.3828852599667977965582045552029098018703202309722539462 ]
LL boxes 63 depth 6 analytic-local 0
LM boxes 139 depth 7 analytic-local 0
MM boxes 2549 depth 16 analytic-local 135
H1 boxes 41 depth 6
H2 boxes 89 depth 11
```

The smallest directly certified margin is approximately
`2.9449615e-9` in the middle--middle compact region.

The verifier was also rerun at 70 output digits with 40 guard digits.  It
produced the same box counts, depths, and signs, with compatible tighter
margins.

The final verifier checksum is recorded in `verifier_sha256.txt`.

## 5. Rendering and compilation

- `pdflatex -> biber -> pdflatex -> pdflatex` completes without errors.
- The final log has no overfull boxes, underfull boxes, or package warnings.
- The 12-page PDF was rendered at 180 dpi and visually inspected.  No text
  is clipped or overlapped, and all mathematical glyphs render correctly.

## 6. Remaining caveats

- The pointwise theorem is computer-assisted; the compact regions depend on
  the supplied verifier.
- The verifier relies on CPython's documented correctly rounded `decimal`
  implementations of `exp` and `ln`, and widens guard-precision evaluations
  by one output ulp in each direction.
- Novelty has been checked against Liu and Costa--Sadhu, but a broader
  literature search and independent expert audit remain advisable before
  public release.

## 7. Reproduction

From this directory:

```bash
python3 verify_full_kernel.py
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```
