# Union-closed sets: inverse and moment methods

Research package dated 4 December 2026.

Start with frankl_inverse_moment_methods.md. It explains the source mechanisms, the new auxiliary results, the exact certificates at the scalar frequency 0.4001, and the structural theorem that remains missing.

## Status

This package does not prove a universal union-closed frequency bound above 0.4. It contains proofs of finite coupling, information, repair, optimization, and robustness results. The scalar biased-parent witnesses and the structured layer model are explicitly distinguished from uniform union-closed families.

## Contents

- frankl_inverse_moment_methods.md — integrated report.
- kernel_strengthening/cohen_lenstra_coupling_bridge.md — centered union-surprisal interaction, four-fiber identity, spectral trace, adaptive balancing, convergence, and obstructions.
- kernel_strengthening/verify_cohen_lenstra_bridge.py — exact identities and scalar certificate; a separately labeled floating-point iteration trace.
- coupling_repair/positive_repair.md — positive marginal repair, its KL cost, low-rank information, and support/correlation limitations.
- coupling_repair/verify_positive_repair.py — exact repair and robustness checks.
- littlewood/inverse_transport.md — quantized posteriors, reveal-order energy, robust model transport, and the missing inverse classification.
- littlewood/verify_inverse_transport.py — exact finite checks and a layer-neighborhood certificate.
- inverse_moment_validation.json — recorded successful verification output.
- source_manifest.json — primary-source locations and hashes of the two locally inspected arithmetic PDFs; the source PDFs are not redistributed.

## Reproduce the checks

Use Python 3.10 or newer. All dependencies are in the standard library.

Run each command from the extracted package's root:

    python kernel_strengthening/verify_cohen_lenstra_bridge.py
    python coupling_repair/verify_positive_repair.py
    python littlewood/verify_inverse_transport.py

Strict numerical inequalities use exact rational logarithm enclosures. Decimal printouts of those enclosures are for readability. The iterative scalar trace uses floating point and is not treated as an exact certification of the transcendental iterates.

The finite checks support the explicit constructions and arithmetic. The general results depend on their written proofs, and the inverse classification needed for a universal frequency improvement is not asserted.
