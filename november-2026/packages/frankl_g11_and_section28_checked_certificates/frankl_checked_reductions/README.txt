CHECKED G11, SECTION, AND STRUCTURAL REDUCTIONS
24 November 2026 (America/New_York)

This bundle does not claim a proof of Frankl's conjecture. Its complete g11
exclusion is for a globally member-minimum, secondarily support-minimum,
separating, empty-normalized M55,n13 counterexample. The three disjoint
critical-pair cases use >=9 maximal types and >=8 critical points. The
overlap exclusion and the maximal8 boundary proof are in STRUCTURAL_PROGRESS.
The endpoint boundary also has two independent exhaustive enumerations,
with a sharp 255-member minimum, and a separate checked incidence refutation.

The 32 maximal9 incidence cases give a further structural bound >=10 maximal
types for the stated eleven-generator incidence class. The fixed-universe
section certificates concern the isolated 28-member section of the same
minimum-counterexample setup, including its >=8 actual irreducibles and
deletion cuts. They show at least9 active points, and minimum nonempty size3
when there are exactly9 active points. No arbitrary section is claimed to
extend to a full counterexample.

The seven-point exact rational certificate is a separate theorem: normalized
union-closed families on <=7 active points, minimum nonempty size>=3, and
maximum frequency <=half have <=4 members. Its companion invariant is
94*M<=172*D+125. The undominated-deficit invariant is general under member
minimality and is stated separately. Lean checks arithmetic portions only.

Run python3 verify_portable_checked.py --workers 3 to check all file hashes,
compile the unmodified standalone checker, and replay every listed proof.
Only Python and a C compiler are required. Expect substantial checking time.
Each exact CNF is paired with its already checked trimmed proof. Original
raw proofs remain preserved locally; their hashes and check logs are included.
No commercial optimizer or SAT solver is needed for proof replay.

For optional exact linear replay, run replay_size_bound.py, replay_farkas.py,
and derive_parametric_bound.py. The finite endpoint and fibre replays are
replay_endpoint_enumeration.py and verify_catalog_fibres.py. They use only
standard Python. These write refreshed result JSONs, so use a separate copy
if you wish to keep this archive's manifest unchanged. CNF rebuilding needs
the recorded python-sat1.9.dev25 environment. Original source snapshots,
parameters, mappings, commands, and byte-rebuild records are preserved.

The prior six q6/q7 section certificates are included as prerequisites.
The frozen mathematical note relies on the published <=12-point theorem:
https://ipsitransactions.org/journals/papers/tir/2017jan/p9.pdf
This is an internally audited research checkpoint, not external peer review
or a full proof-assistant formalization. UNKNOWN runs remain unresolved and
are preserved in the local campaign; they are not among these certificates.

ADDITIONAL EXACT STRUCTURE CHECKS
SEVEN_POINT_SHORT_PROOF.txt reduces the sharp seven-point proof to six
symmetric inequality classes and derives37M<=73D+2 for nontrivial families.
verify_seven_point_short_proof.py independently reconstructs all100 numeric
coefficients without reading any solver output. SevenPointShortArithmetic.lean
also checks these coefficients and the arithmetic implication in Lean's
kernel; the set-family reduction is still the accompanying written proof.
check_small_type_catalog_independently.py compiles a separate C++ enumeration
using edge augmentation and all permutations; it recovers all184 graph orbits.
The recorded_portable_replay directory contains a completed fresh upstream
checker replay of all45 listed certificates. New replays write to a separate
portable_replay directory and do not overwrite those recorded logs.
