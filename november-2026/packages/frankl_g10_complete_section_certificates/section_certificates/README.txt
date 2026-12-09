PORTABLE CHECKED AVOIDING-SECTION CERTIFICATES
24 November 2026

This bundle excludes all normalized M55,n13 candidates with at most ten actual
irreducible generators, conditional on the documented minimum-counterexample
reductions and elementary incidence counting. It does not
resolve Frankl or exclude the full55 shell; generator counts11..40 remain.

Run python3 verify.py. Only Python and a C compiler are needed. The script
checks all file hashes, freshly compiles the standalone original drat-trim
checker, and verifies all six trimmed proofs against their exact saved CNFs.
The q6 census can additionally be reproduced with graph_filter_independent.py.

For optional CNF regeneration, use Python3.12.14 and python-sat1.9.dev25, then
run python3 rebuild.py. The regenerated files go under rebuilt/ and must hash
identically. REDUCTION.txt gives the mathematical coverage argument. Original
encoder snapshots and exact model scopes are preserved beside each certificate.
The snapshots include their original runner invocation; rebuild.py is the
portable encoder-only reproduction and does not rerun a solver.

Large raw proofs, native solver binaries/source archives, original process
commands, timing/memory logs, and all interrupted or UNKNOWN runs remain in
the local campaign directory. The records here retain their raw-proof hashes
and successful check logs. The manifest does not depend on those absolute paths.
