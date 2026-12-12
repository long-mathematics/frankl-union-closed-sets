# Entropy, rank inequalities and feedback for Frankl's conjecture

Research draft for independent review, 10 December 2026.

This package gives exact certificates and transfer lemmas connecting element degrees, entropy, local rank counts, compressed column orders and generator capacities. The unrestricted conjecture remains open.

[Research note](frankl_feedback.pdf) · [LaTeX source](frankl_feedback.tex) · [Feedback inventory](feedback_inventory.md) · [Passing replay](logs/replay.txt)

The [projection argument](../restrictions/height_triple.md) strengthens the [line and trace bounds](triple-lines.md) to 11,017 members and 162 distinct nonzero incidence columns at height seven when a triple occurs. [Exact checks](../restrictions/height_triple_checks.txt)

The [triple-support argument](triple-support.md) gives isolation of triple points in a stabilized counterexample at every family size. The [omission argument](triple-support.md#disjoint-members-need-four-nonempty-levels) also forces a chain of four nonempty members disjoint from every given triple. See the [ongoing research page](../ongoing.md) for the subsequent 161-set draft and updated cap table. The numbers below describe the original feedback calculation.

## Main numerical results

1. A general induction on the maximum allowed element degree turns earlier family-size bounds into stronger directional edge counts. Those edge counts strengthen entropy and rank inequalities for the next degree cap.
2. Eight certified induction steps give the upper sizes below.
3. A strict counterexample on fifteen distinct incidence columns must have at least 27 members of sizes three through five and at least 39 of sizes three through six. The bounds increase to 33 and 59 with the fourteen-point theorem.
4. A normalized minimum counterexample at an odd size from 151 through 159 has compressed stars of at most three vertices, including their center.

| Maximum element degree D | Maximum family size certified here |
| --- | --- |
| 75 | 152 |
| 76 | 154 |
| 77 | 157 |
| 78 | 159 |
| 79 | 162 |
| 80 | 164 |
| 81 | 167 |
| 82 | 169 |

The family must be finite, union-closed and have nonempty union. Its members are distinct and the empty set counts when present. These are upper bounds on the possible family size under the indicated cap. Equality or optimality is not claimed.

The maximum relative element frequency is greater than 0.49 through 161 sets and greater than 0.48 through 172 sets. A family of size 151 or 152 with maximum degree 75 remains unexcluded by this package.

## Saturation at 151 members

The exact prefix extension reduces a normalized 151-member minimum to 16–21 distinct columns. Three tight columns imply at least seven complete and three residual edges in each tight direction (nine and four if every other degree is at most 73). The exactly-four branch and the saturation moment inequalities provide further cuts. The new numerical relaxation diagnostics do not exclude any of the six grounds. [Research note, verifier and diagnostics](saturation151/README.md)

## Further feedback mechanisms

The feedback directory supplies four additional proved transfers.

- A normalized iteration of the point-weight capacity map raises its lower ratio and lowers its upper ratio. Exact rational iteration certifies the four-triple and five-triple path cases. The generalization permits arbitrary generator intersections, with a sufficient completeness criterion.
- Every degree-cap bound gives an entire hierarchy of intersection inequalities for all closed fibers. An exact conditional-entropy decomposition constrains the same fiber populations. These inequalities have not yet been integrated into the numerical cap model.
- Enlarging a dictionary of known joins improves its degree certificate by an explicit nonnegative Schur-complement expression. The residual error identifies the next indicator to add.
- Full top faces transfer a cap bound into a lower bound on higher-dimensional projection collisions. Compression has an exact cancellation in its leading scalar entropy term, identifying the extra incidence losses required for a useful return step.

The [inventory note](feedback_inventory.md) ranks these connections, distinguishes proved steps from untested combinations, and explains how exact certificates can accumulate without circular reasoning.

## Files and proof order

- [Research note](frankl_feedback.pdf) and [source](frankl_feedback.tex) collect the main arguments.
- [Capped-degree projection](notes/capped_edge_bootstrap.md) gives the induction lemma.
- [Entropy recurrence](notes/general_entropy_proof.md) retains projected multiplicities in arbitrary dimension.
- [Cap model](notes/cap_entropy.md) explains the integer incidence model, entropy conversion and ground-size coverage.
- [Cap verifier](caps/verify_cap.py) checks 96 certificates and 394 scalar ground cases using the Python standard library.
- [Rank guide](ranks/README.md) explains the principal-filter inequalities and the 62 certificates covering all family sizes.
- [Star theorem](orders/star_note.md) proves the compressed-order restriction.
- [Projection transfers](feedback/projection_feedback.md) proves the full-face and compression bounds.
- [Logs](logs/) records the passing replays.
- [Replay driver](replay.py) runs the certificate checks, local profile enumeration and additional feedback verifiers.

The overall replay uses Python 3.10 or later and a C++17 compiler called g++. Keep Python assertions enabled. No optimization solver or array package is needed.

    python3 -B replay.py

Equivalently, run `python3 -B research/feedback/replay.py` from the repository root. The driver resolves its component paths from its own location.

The individual checks are run from their own directories.

    cd caps
    python3 -B verify_cap.py --quiet

    cd ranks
    python3 -B proof.py
    python3 -B check_profiles.py

    cd orders
    python3 -B star_test.py

## Existing inputs

The capped-degree induction starts with B(c)≤2c for c≤74, obtained by trimming from the repository's 151-set lower bound. It also uses the fourteen-point theorem, the local disjoint-triple result below 231 sets, and the rank and compression identities in the earlier manuscript. The new exact replay does not repeat the two large upstream proof archives.

The rank improvements with separation alone use the existing seven-triple bound and original trace-profile and entropy inequalities. They do not use the fourteen-point theorem. The conditional rank bounds use that theorem and the stated normalizations. The conditional K6 bound also uses the earlier 143-set result. The certificate dependency order is explicit in the proofs.

The star theorem concerns a globally minimum counterexample, then a representative with the fewest distinct nonzero columns and stable compression. Its conclusions should not be applied to arbitrary families without this normalization.

- [151-set proof and exact replay](https://github.com/long-mathematics/frankl-union-closed-sets/tree/main/entropy/finite/universal-frontier/universal151/certificates)
- [Rank and entropy proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/entropy/finite/rank-entropy/rank.tex)
- [Small members on fifteen points](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/entropy/finite/rank-entropy/small-members.tex)
- [Overlapping triple restrictions](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/entropy/finite/fourteen/context/frankl_restrictions.md)
- [Directional edge counting inequality](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/entropy/face-compression/compression.md)
- [Chase and Lovett](https://arxiv.org/abs/2211.11689)

## Interpretation and limitations

The degree-cap sequence is a genuine induction. It uses an earlier result only at a strictly smaller cap. Its error above the desired 2D bound is positive, so it does not prove Frankl's conjecture. No rate of convergence to one half is established.

The rank improvements reflect full semidefinite optimization, existing triple constraints, finer interval divisions, and new principal-filter inequalities. The experiments do not attribute the full improvement to one ingredient. Feeding the stronger K5 counts back into the K6 models did not change the integer conclusions.

The general inequalities remain applicable beyond the reported finite ranges. Their proofs and implementations merit independent mathematical review. The exact replays validate arithmetic and coverage under the written structural reductions.

The text and code were prepared with AI assistance. Independent mathematical review is still needed.
