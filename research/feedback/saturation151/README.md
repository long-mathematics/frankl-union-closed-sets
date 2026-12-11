# Saturation feedback at 151 members

The universal lower bound remains 151. The [research note](research_note.md) proves structural consequences under the existing normalization and records the exact prefix extension and numerical relaxation diagnostics. In particular the normalized 151-member case is reduced to six ground sizes, 16 through 21.

## Exact prefix replay

Compile with a C++17 compiler supporting signed 128-bit integers. Keep assertions enabled.

~~~sh
g++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined prefix151.cpp -o /tmp/frankl-prefix151
/tmp/frankl-prefix151 22 75 151 151 5
~~~

The [observed replay](prefix151_parent_replay.log) records the unsharded exclusion. The [audit](prefix151_audit.md) describes the changes and bounds. The verifier is byte-identical to the source used in the research run (SHA-256 in the research note). It relies on the existing mathematical reductions and does not repeat the earlier universal 151-set or fourteen-point certificate packages.

The [local checker](check_tight_edge_lemma.py) supplements the dimension-independent proofs; it does not enumerate 151-member families. Run:

~~~sh
python3 -B check_tight_edge_lemma.py
~~~

## Numerical diagnostics

The [reserved-three diagnostic](reserved_three_diagnostic.py) uses floating-point logarithms and the existing cap model utilities in the parent directory. Run with Python 3.10+ from this directory. The recorded entropy margins and conic diagnostic results are in the research note. Numerical feasibility does not imply the existence of an actual family.

The full original diagnostic archive (including all saved floating-point vectors) was retained separately in the research Library. The repository records the proofs, exact prefix source, finite checker and numerical diagnostic summary; the numerical experiments do not certify an exclusion.

The work builds on repository commit `a1f5ae552d37788ca96ba324942c7f660ef3bc1d` and was prepared with AI assistance. Independent review of the mathematical reductions remains appropriate.
