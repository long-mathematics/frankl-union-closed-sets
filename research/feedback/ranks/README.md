# Rank inequalities in principal filters

For a separating counterexample on fifteen points, let K_b count members of sizes 3 through b, measured after identifying equal incidence columns.

| Hypothesis | Earlier K₅ | New K₅ | Earlier K₆ | New K₆ |
| --- | --- | --- | --- | --- |
| Separation alone | 21 | **27** | 31 | **39** |
| Frankl's conjecture through fourteen points | 30 | **33** | 55 | **59** |

The unrestricted conjecture remains open. These are necessary conditions for a counterexample. Every new bound has an exact rational certificate. The replay uses no optimizer.

## Principal filters

Fix a nonempty member A of a union-closed family on U. Write D=|U∖A| and let G_A consist of the sets B∖A for B∈F containing A.

This family is union-closed on U∖A and contains the empty set and U∖A. Let g_h(A) count its h-element members. In particular g₀(A)=g_D(A)=1.

If it contains k singletons, their unions give every subset of those k points. Consequently g_h(A)≥binom(k,h). For every nonnegative integer j and h≥2, discrete convexity gives

\[
g_h(A)\ge \binom jh+\binom j{h-1}\bigl(g_1(A)-j\bigr).
\]

This has the correct direction even when g₁(A)<j because the forward differences of the binomial sequence are nondecreasing. It supplies an infinite family of linear inequalities, uniform in the ground size.

More generally, every valid rank inequality for union-closed families containing their full ground applies to G_A. The replay adds the elementary shadow inequality

\[
(D-j)g_j(A)-j g_{j+1}(A)\le\binom D{j+1}
\]

and the checked trace-profile inequalities on three through six points. For the shadow inequality, a missing (j+1)-set contains at most one selected j-set. Count incidences between selected j-sets and all (j+1)-sets.

## Lifting into the existing incidence model

Use the repository's marked rows U,M₁,…,M₁₅ and residual family R, with L=m−17. Let Y_{abu} count ordered residual pairs with input sizes a,b and union size u. Let W_{abu} have a marked second endpoint. Then for each a and h,

\[
\sum_{\substack{A\in R\\|A|=a}}g_h(A)
=Y_{a,a+h,a+h}+W_{a,a+h,a+h},
\]

where a nonexistent residual rank has Y equal to zero. Also the sum of g₀ equals F_a. Thus every principal-filter inequality becomes linear in variables that the earlier model already contains.

The existing exterior-trace rows fix the part of a partner outside A and analyze its trace inside A. The new rows fix inclusion of A and analyze extensions outside A. Both constructions apply simultaneously.

## Exact certificates and assumptions

The rank model and its interval scaling are the same as in the repository's entropy/finite/rank-entropy/interval.py. The retained copy is included for standalone replay. It uses the original entropy inequality and full rank Gram kernels, with rational directions exported from numerical conic duals.

The certificate model adds the principal-filter rows and the following previously established inputs.

- Every fifteen-point counterexample has at most seven triples, by Pulaj's triple-system theorem.
- In a compressed counterexample with m≤230, triples are disjoint and their number is at most five.
- The K₆ certificates use the already established lower bounds K₅≥21 and K₅≥30. They do not depend on the new K₅ conclusions.
- The conditional K₆ calculation begins at L=126 using the earlier bound m≥143 under the fourteen-point theorem. It does not need the newer 151-set bound.

The separating conclusions apply to every family after adjoining the empty set if needed. The conditional conclusions apply after odd-size reduction and upward column compression. Those operations cannot increase K_b, so the lower bounds transfer to the original family. These are precisely the normalization assumptions of the earlier small-members paper.

The final folder contains 62 rational certificates. Two certificates exclude the entire interval 20000≤L≤32768. Four additional infeasibility certificates exclude small separating intervals within the K₆ calculation. The remaining certificates bound the specified K_b. The replay verifies every nonnegative multiplier, reconstructs every inequality, checks the rational coefficient residuals using the bound 0≤x≤hi+15, and checks coverage of every integer L.

| Hypothesis and target | Least rational lower bound among the selected feasible certificates |
| --- | --- |
| Separation, K₅ | >26.239745136 |
| Conditional, K₅ | >32.167227953 |
| Separation, K₆ | >38.511132965 |
| Conditional, K₆ | >58.258961049 |

Run from this directory with Python 3.10 or later and assertions enabled.

```bash
python3 proof.py
```

The hull files h3 through h6 are copied unchanged apart from blank lines from the repository. The included profile enumerator can independently check all four hulls.

```bash
python3 check_profiles.py
```

This second command requires a C++17 compiler. It enumerates 12, 71, 681 and 11981 profiles respectively, then checks every hull row against each profile.

The numerical discovery code is separate from this proof package. Optimizer feasibility and infeasibility labels contribute no proof. The archived exact arithmetic tests determine all four stated bounds.

## Interpretation

This pass introduces principal filters into the existing incidence variables. It also optimizes the entire positive semidefinite rank blocks and exports their useful directions as rational inequalities. The numerical improvements reflect both changes and the existing triple-count constraints. The tables do not isolate the contribution of any one change.

The next mathematical target is to apply full local rank cones to principal filters of dimension greater than six and to retain pair distributions inside those filters. That would make compatibility of local families visible beyond their rank counts.
