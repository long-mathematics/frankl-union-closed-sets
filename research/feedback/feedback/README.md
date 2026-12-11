# Iterating local Frankl-completeness certificates

The repository's local Frankl-completeness criterion defines an exact feedback mechanism. A positive point-weight vector produces a new weight vector. The lower and upper coordinate ratios then give a nested sequence of bounds. Crossing one yields a certificate.

This mechanism applies to arbitrary finite systems of generators with every generator of size at least two and nonempty support. A singleton already certifies its point abundant and can be handled separately. For linear systems, the map has an explicit rational formula and the repository's characterization makes both directions decisive.

## The explicit map for linear systems

Let \(\mathcal G\) be linear on its support \(S\). For positive weights \(w\), put

\[
\beta_w(v,e)=\min_{\varnothing\ne A\subseteq e\setminus\{v\}}
  \frac{w(A)}{2^{|A|}-1},
\qquad
T_v(w)=\sum_{e\ni v}\beta_w(v,e).
\]

The local characterization in the repository says that the system is Frankl-complete precisely when some nonzero \(w\ge0\) satisfies \(w\le T(w)\). Such a weight certifies an abundant point on \(S\) in every union-closed extension.

For a fixed petal and cardinality, its smallest-weight subset attains the minimum. Thus computing \(T\) requires sorting weights within petals and checking their initial sums. Rational input gives rational output.

## A general ratio theorem

Suppose \(T\) preserves coordinatewise order, is positively homogeneous, and maps positive vectors to positive vectors. Define

\[
a(w)=\min_v\frac{T_v(w)}{w_v},\qquad
b(w)=\max_v\frac{T_v(w)}{w_v}.
\]

Update \(w'=T(w)/\|T(w)\|_1\). Then

\[
\boxed{a(w')\ge a(w),\qquad b(w')\le b(w).}
\]

Indeed \(a(w)w\le T(w)\le b(w)w\). Applying monotonicity and homogeneity gives

\[
a(w)T(w)\le T(T(w))\le b(w)T(w),
\]

which proves both assertions. Normalization does not change coordinate ratios.

If \(a(w)\ge1\), the current weights satisfy the local certificate. If \(b(w)<1\), no nonzero \(u\ge0\) can satisfy \(u\le T(u)\). To prove the second assertion, set \(c=\max_v u_v/w_v>0\) and choose a vertex attaining the maximum. Then

\[
u_v\le T_v(u)\le cT_v(w)<cw_v=u_v,
\]

a contradiction. For linear systems the repository's equivalence therefore turns the lower crossing into an FC certificate and the upper crossing into a non-FC certificate.

These conclusions do not assert convergence or eventual termination. The bounds may approach one without crossing, remain separated, or approach weights on the boundary. In a disconnected system, components should be tested separately. One FC component already certifies the whole system, while a single positive vector over all components is a more restrictive sufficient test.

## Generalization through the full local capacity program

The weighted sufficient condition for arbitrary intersections gives a stronger definition of \(T\). For each fixed vertex \(v\), maximize

\[
T_v(w)=\max\sum_{g\ni v}a_{v,g}
\]

over nonnegative \(a_{v,g},B_{v,g,j}\), subject to

\[
\sum_{g\supseteq\{v,j\}} B_{v,g,j}\le w_j
\quad(j\ne v),
\]

\[
\sum_{j\in A}B_{v,g,j}\ge(2^{|A|}-1)a_{v,g}
\quad(\varnothing\ne A\subseteq g\setminus\{v\}).
\]

These linear programs are independent for different \(v\). Every variable has a finite upper bound. The singleton subset constraints bound each \(a_{v,g}\), and the capacity constraints bound each \(B_{v,g,j}\). A feasible zero solution exists, so each maximum is attained. Positive weights and a nonempty incident generator of size at least two give \(T_v(w)>0\).

Increasing \(w\) relaxes the programs, proving monotonicity. Scaling all variables with \(w\) proves homogeneity. The same ratio theorem consequently applies to this map.

If \(w_v\le T_v(w)\), select optimizers and scale the entire set of variables associated with \(v\) by \(w_v/T_v(w)\). Then their incidence allocations sum exactly to \(w_v\), and all capacity and subset constraints remain valid. Assembling the solutions over \(v\) gives precisely the sufficient certificate in the repository's general theorem. Thus \(a(w)\ge1\) proves Frankl-completeness with arbitrary intersections.

For a linear system, the petals through \(v\) are disjoint. Each capacity constraint involves at most one generator, so each incidence can achieve \(a_{v,g}=\beta_w(v,g)\) by taking \(B_{v,g,j}=w_j\). Conversely every feasible allocation is bounded by this value. Hence the program reduces exactly to the explicit map above.

For arbitrary intersections, \(b(w)<1\) excludes the stated sufficient certificate. The general theorem does not identify this with non-Frankl-completeness. Only the linear characterization supports that conclusion.

## Exact examples

Start from the all-one vector on a path of triples. Consecutive triples share one point, and all remaining points are private. The verifier records the exact ratio bounds at steps zero through six in iterations.json and replay.txt.

Four triples give, after five updates,

\[
w=(136,158,136,69,69,99,99,69,69),
\quad a(w)=\frac{395}{408},
\quad b(w)=\frac{235}{237}<1.
\]

Here the triples are \(\{0,3,4\},\{0,1,5\},\{1,2,6\},\{2,7,8\}\). This certifies non-FC.

Five triples give, after six updates,

\[
w=(421,538,538,421,210,210,318,354,318,210,210),
\quad a(w)=1,
\quad b(w)=\frac{538}{531}.
\]

The triples are \(\{0,4,5\},\{0,1,6\},\{1,2,7\},\{2,3,8\},\{3,9,10\}\). This certifies FC. The iteration recovers the repository's sharp transition between these two paths from uniform starting weights.

Run with Python 3.10 or later and assertions enabled.

```bash
python3 verify.py
```

The test uses exact fractions, checks nested bounds at every recorded iteration, and verifies both final rational certificates. It uses no numerical optimizer.

## Sources and scope

The linear characterization and its local map are in [Frankl-completeness of linear set systems](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/generators/completeness/linear-frankl-completeness.tex), Theorem 1. The generalized local capacity certificate is in [the weighted sufficient condition for Frankl-completeness](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/generators/two-laws/core.md), equation (1) and its theorem.

The ratio iteration and the exact path calculations are derived here from those inputs. They provide a certificate-search procedure and a monotone improvement theorem. They do not prove the unrestricted union-closed sets conjecture or guarantee that this iteration resolves every local certificate problem.
