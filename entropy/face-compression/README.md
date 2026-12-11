# Directional faces, residual entropy and compression

These notes develop structural conditions for a hypothetical counterexample. **Frankl's conjecture and the terminating face-or-compression lemma remain open.**

| Note | Main results |
| --- | --- |
| [Recursive residual entropy](recursive.md) | Exact projected-multiplicity recursion, directional face entropy, conditional face-packing sparsity estimates, near-clone entropy loss and regular padding |
| [Directional witnesses and compression](compression.md) | Sharp directional-edge counting inequality, fixed-deficit compression, multiple-witness signatures, moment tests and affine-rank compression |
| [Determinants and conditional coupling](other-routes.md) | Regular counterexample to a sufficient auxiliary determinant-entropy inequality, Möbius matching, and sharp scalar conditional coupling |
| [Degree caps, full faces and projection losses](../../research/feedback/feedback/projection_feedback.md) | Cap bounds force additional collisions outside a known top face. An exact scalar cancellation identifies the common incidence losses required for leading-order improvement. |
| [Local intersection moments and entropy](../../research/feedback/feedback/fiber_feedback.md) | Every cap theorem yields intersection inequalities in closed fibers, coupled to an exact conditional-entropy decomposition. |

The [feedback package](../../research/feedback/README.md) implements an induction from smaller degree caps through stronger directional edge counts and entropy. It gives eight exact cap bounds and a multiplicity recurrence valid for every residual edge floor at least two. The full-face and fiber transfers above are proved separately and have not yet been combined in that numerical model.

The main open problem is a global progress theorem linking the witness moment tests to entropy-weighted deletions or frequency-safe compression. The conditional face-packing estimates do not replace the existing unconditional finite bounds. Regular padding uses the external exact regularization theorem reported by Peng; no Lean replay is included.

## Verification

Run from the repository root with Python 3.10 or newer and assertions enabled:

    python3 entropy/face-compression/verify.py

The script uses the standard library. It constructs the two finite obstruction examples directly, checks the determinant sign by exact rational products, checks the cyclic example by exact incidence counts, and verifies face transport on all nonempty union-closed families on three labeled coordinates. Numerical coefficients and the scalar threshold are floating-point diagnostics, not interval certificates. The general results depend on the proofs in the notes, not the finite tests. See [verification output](verification.txt).
