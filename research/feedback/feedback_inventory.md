# Feedback mechanisms for Frankl's conjecture

Research draft for independent review, 10 December 2026.

The useful organizing principle is to maintain several compatible quantities and prove transfers between them. A transfer may improve another bound, which can then be returned to the original calculation. Each cycle needs a check that the objects and hypotheses survive the transfer. Monotonicity can be proved even when strict improvement or convergence remains unknown.

## The current inventory

| Quantities linked | Proved transfer | Present status |
| --- | --- | --- |
| Maximum degree, projection edges and union entropy | A smaller-cap theorem forces more directional edges. The edge floor strengthens the recursive entropy inequality and can exclude the next capped family. | Eight exact induction steps at caps 75 through 82. The excess above twice the cap remains positive. |
| Point weights and local generator capacities | Updating weights by the capacity map raises the minimum coordinate ratio and lowers the maximum ratio. | A general monotonicity theorem and exact path examples. Termination is not established. |
| Global cap bounds and local intersection moments | Every capped theorem gives an excess-degree inequality, then linear intersection inequalities in every union-closed fiber. | Proved in all dimensions. Integration into the numerical cap model remains untested. |
| Local fibers and global union entropy | An exact conditional-entropy decomposition gives an entropy budget for the same fiber populations. | Proved identity. A stronger joint model must retain compatible fiber and moment information. |
| Full faces and projected multiplicities | A full top face lowers every retained degree. Applying a smaller-cap theorem forces further collisions in other fibers. | Proved in all dimensions. The new face constraints have not yet been added to the recurrence. |
| Principal-filter ranks and global member counts | Local rank inequalities lift into the existing pair-count variables. Improved member counts can then be returned as constraints. | New fifteen-point counterexample bounds of 27, 39 and, conditionally, 33, 59. Returning the new rank-five bound did not improve the integer rank-six result. |
| Join indicators and degree certificates | The residual correlation of an added indicator gives its exact nonnegative gain in the Gram certificate. | Proved and checked on all three-point families. Full dictionaries are exact for a specified family with complete count data. |
| Compression, density and incidence losses | Degree-cap and density theorems constrain projected row losses. The leading entropy expression has a computable change. | Proved transfer and a precise cancellation. A common degree loss is needed for leading-order improvement. |

## A complete finite induction

Let $B(D)$ be the largest size of a finite union-closed family with nonempty union and maximum element degree at most $D$. Frankl's conjecture is equivalent to $B(D)\le2D$ for all $D$.

Suppose earlier bounds have the form $B(c)\le2c+b(c)$, with $b$ nondecreasing. In a hypothetical family of size $2D+s$, where $s>\max_{c<D}b(c)$, choose a representative with the fewest distinct incidence columns and apply stable compression. The proof in the accompanying note gives

\[
r_i\ge s-b(D-2)+4,
\qquad
e_i\ge s-b(D-2)+1.
\]

The quantities count full and residual edges in direction $i$. These floors strengthen the incidence and entropy constraints. An exact contradiction then improves $B(D)$ and supplies an input at the next cap.

Starting with the repository's $B(c)\le2c$ through $c=74$, the new exact upper bounds at caps 75 through 82 are

\[
152,154,157,159,162,164,167,169.
\]

This proves a usable recursive mechanism. It leaves families of sizes 151 and 152 with maximum degree 75 unexcluded. It does not improve the universal 151-set lower bound.

## Reuse each theorem on every closed fiber

For any certified cap bound $B(c)$ and any union-closed family $\mathcal H$,

\[
|\mathcal H|\le B(c)+\sum_i(d_i(\mathcal H)-c)_+.
\]

At the level of pairs this implies

\[
(2c-1)(|\mathcal H|-B(c))
\le\sum_i\binom{d_i(\mathcal H)}2.
\]

Every improvement in $B(c)$ immediately strengthens the same inequality. The full note gives an exact hierarchy for intersections of $r$ distinct members.

Fix a coordinate block $S$. The members with any one exterior pattern form a union-closed fiber. If $t_R$ is its population and $z_S$ is the number of occupied fibers, the inequalities constrain $m-B(c)z_S$ through same-fiber intersection counts.

For independent uniform members $X,X'$, let $R=X\setminus S$, $T=X'\setminus S$, $W=R\cup T$, and $Z=X\cup X'$. Let $Y_R$ be uniform on the fiber trace inside $S$. Then

\[
H(Z)=H(W)
+\sum_{R,T}\frac{t_Rt_T}{m^2}H(Y_R\cup Y_T)
+I(Z\cap S;(R,T)\mid W).
\]

Thus local entropy lower bounds constrain the same profiles through $H(Z)\le\log m$. This is the most direct opportunity to combine the new global cap theorems with the principal-filter and incidence models. Both transfer statements are proved. A numerical improvement from their combination has not yet been demonstrated.

Minimum-counterexample edge floors do not automatically apply inside a fiber. Residual families may lose closure after marked rows are removed. The implementation must restore the rows or prove that the particular fiber remains closed. Separate entropy corrections also require a proof that their contributions can be added.

## Use full faces to constrain several projection steps together

If the full top face on $t$ directions is present, put $r_0=2^t-1$. Let $R_T$ be the number of rows lost when all those directions are deleted. Every retained degree loses at least $r_0$, giving

\[
R_T\ge m-B(D-r_0).
\]

For a hypothetical family with $m=153,D=75$, a full top three-face therefore forces at least 17 collisions. Seven come from the face itself, leaving ten in other fibers. A top five-face forces at least 65, including 34 outside that face.

These are constraints on a whole projection block. They can couple stages that a one-coordinate recurrence otherwise treats separately. The remaining structural problem is to force enough useful faces or an alternative projection with comparable multiplicities.

## A monotone iteration for generator weights

For a monotone, positively homogeneous capacity map $T$, positive on positive vectors, put

\[
a(w)=\min_v\frac{T_v(w)}{w_v},\qquad
b(w)=\max_v\frac{T_v(w)}{w_v},\qquad
w'=\frac{T(w)}{\sum_vT_v(w)}.
\]

Then $a(w')\ge a(w)$ and $b(w')\le b(w)$. This follows by applying $T$ to $a(w)w\le T(w)\le b(w)w$.

For the repository's linear generator characterization, $a(w)\ge1$ proves Frankl-completeness and $b(w)<1$ proves non-completeness. Starting with uniform weights, the four-triple path reaches $b=235/237$ after five updates, while the five-triple path reaches $a=1$ after six. Non-completeness concerns the designated generator support and gives no counterexample to the unrestricted conjecture.

With arbitrary generator intersections, local allocation programs define a map with the same monotonicity. A lower crossing still gives a sufficient completeness certificate. An upper crossing rules out this sufficient criterion only.

## A useful obstruction to a scalar iteration

Suppose a family contains all co-singletons. A projection deletes $k$ coordinates, loses $k+s$ rows, and lowers every retained degree by at least $k+u$. Set

\[
N=m-n-1,\qquad a=D-n,\qquad
P=\varphi a-(\varphi-1)N,
\qquad \varphi=\frac{1+\sqrt5}{2}.
\]

For the transported cap, the leading sparse-entropy expression satisfies

\[
P'-P=(\varphi-1)s-\varphi u.
\]

Deleting only the shell redundancies leaves $P$ unchanged. A strict leading-order gain requires $u>(3-\sqrt5)s/2$. Smaller output support can still improve the finite bound in the invariant case.

The relevant information is therefore the common incidence loss together with the number of discarded rows. Maximum frequency alone does not record it. This is an example of a proposed feedback loop whose effectiveness can be tested mathematically before a large computation.

## How to accumulate certificates without circular reasoning

For each stage keep an outer feasible region containing the incidence data of every family under consideration. Add only inequalities proved for all such data, or proved conditionally after recording the condition as a separate branch. Exact certificates then either exclude a branch or give a valid bound to return to the model. Retaining earlier inequalities makes the feasible regions nested.

The degree-cap induction has a particularly simple dependency order because each projection theorem invokes only strictly smaller caps. Iteration of the weight map is justified by a monotonicity theorem. Expanding a Gram dictionary is justified by a Schur-complement identity. These are three different reasons that feedback is sound, and they need not imply the same kind of convergence.

Numerical optimization can select useful cuts and rational directions. Acceptance requires exact verification of the exported combination and its hypotheses. The package follows this separation in its reported numerical results.

## Research priorities supported by this pass

1. Combine the cap-derived fiber intersection inequalities with the existing rank and entropy variables. This reuses every improved theorem across many local families and has explicit transfer formulas in both directions.
2. Retain block collision counts from full faces and common incidence losses from compression in the entropy recurrence. These are the additional quantities identified by the proved face bound and the scalar cancellation.
3. Use the monotone capacity iteration and adaptive join dictionaries to search for local certificates. Each supplies an exact progress measure, although neither has a general termination theorem.

The package also records the strengthened finite rank and order results. They show that the current models have room for improvement. No result here establishes convergence to half frequency or resolves Frankl's conjecture.
