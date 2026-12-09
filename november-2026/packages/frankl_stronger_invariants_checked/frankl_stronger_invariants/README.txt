SMALL EXACT INVARIANT BUNDLE
24 November2026 (America/New_York)

SEVEN_POINT_SHORT_PROOF.txt is a complete finite coefficient proof that
37M<=73D+2 for nontrivial normalized union-closed families on at most7 active
points, with all nonempty members of size>=3. It implies the sharp M<=4
bound when D<=M/2. Run python3 verify_seven_point_short_proof.py to recompute
all100 coefficients directly, using only standard-library exact fractions.
No optimizer or SAT solver is needed. The separate94M<=172D+125 inequality
is checked by derive_parametric_bound.py and replay_farkas.py; it also
excludes the29-member, frequency15 parameters.

UNDOMINATED_DEFICIT_INVARIANT.txt proves a general necessary witness inequality
for globally member-minimum separating counterexamples, using the crown and
graph lemmas in previous_research_note.tex. It gives every undominated point
frequency>=2n-1; with at least two noncritical undominated points, each has
frequency>=2n+1. Its M57 consequence is explicitly conditional on reaching
that frontier and uses secondary support minimality for domination gaps.

The Lean4.36 sources check all numeric coefficients and the final arithmetic
implications. They do not formalize the entire family-to-inequality reduction.
The exact logs and source hashes are included. The mathematical proofs are
internally audited and are not claimed to have external peer review.

The manifest describes the original delivered files. Replay scripts write
refreshed result JSONs, so use a copy if keeping the manifest unchanged matters.
