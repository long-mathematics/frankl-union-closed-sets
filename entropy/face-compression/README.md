# Directional faces, residual entropy and compression

These notes develop structural conditions for a hypothetical counterexample. **Frankl's conjecture and the terminating face-or-compression lemma remain open.**

| Note | Main results |
| --- | --- |
| [Recursive residual entropy](recursive.md) | Exact projected-multiplicity recursion, directional face entropy, conditional face-packing sparsity estimates, near-clone entropy loss and regular padding |
| [Directional witnesses and compression](compression.md) | Sharp directional-edge counting inequality, fixed-deficit compression, multiple-witness signatures, moment tests and affine-rank compression |
| [Determinants and conditional coupling](other-routes.md) | Regular counterexample to a sufficient auxiliary determinant-entropy inequality, Möbius matching, and sharp scalar conditional coupling |

The main open problem is a global progress theorem linking the witness moment tests to entropy-weighted deletions or frequency-safe compression. The conditional face-packing estimates do not replace the existing unconditional finite bounds. Regular padding uses the external exact regularization theorem reported by Peng; no Lean replay is included.

## Verification

Run from the repository root with Python 3.10 or newer and assertions enabled:

    python3 entropy/face-compression/verify.py

The script uses the standard library. It constructs the two finite obstruction examples directly, checks the determinant sign by exact rational products, checks the cyclic example by exact incidence counts, and verifies face transport on all nonempty union-closed families on three labeled coordinates. Numerical coefficients and the scalar threshold are floating-point diagnostics, not interval certificates. The general results depend on the proofs in the notes, not the finite tests. See [verification output](verification.txt).
