# Union-closed frequency research: target above 0.4

Research record, 4 December 2026.

## Start here

Read `frankl_above_0_4_research.md` for the main conclusions, proofs, and open step. The target is the universal bound c_UC >= 0.4001. This archive DOES NOT prove that bound.

The main positive result is a strictly larger sequential controlled-coupling class, with an exact weighted covariance criterion. A latent-superset construction produces a sequential entropy gain on a uniform fixed-size model with frequency 0.42, while every independent multiway union loses entropy. These test families are not union-closed. A uniform structural theorem for actual union-closed families is missing.

## Proof notes

- `kernel_strengthening/latent_pool_coupling.md`: exact matrix criterion, spectrum, overlap state, strict Gram separation, and the 0.42 model theorem.
- `insertion_generalization/insertion_theorems.md`: joint insertion, isotonic transport duality, and weighted extensions.
- `insertion_generalization/target_above_point_four.md`: explicit open amplification lemma sufficient for c_UC >= 0.4001.
- `frankl_pair_reserve/pair_reserve.md`: explicit two-coordinate correction and quantitative frequency consequence.
- `frankl_pair_reserve/global_rigidity_and_obstruction.md`: exact rigidity and quantitative obstructions.

## Verification

From this directory:

```sh
python kernel_strengthening/verify_latent_pool.py
python verify_isotonic_insertion.py --exhaustive
python frankl_pair_reserve/verify_pair_reserve.py
python kernel_strengthening/verify_stage_price_refinement.py
```

All scripts except the pair-reserve entropy checks use only Python's standard library. The pair-reserve verifier requires mpmath; the version used is in `requirements.txt`.

The small-state experiments supplement analytic proofs. They are not proofs of continuum inequalities or of the target universal constant. No new Lean formalization is included.

## Separate earlier calculation

`kernel_strengthening/stage_price_refinement.md` and its verifier/source extracts give a paper-level refinement of the supplied certificate to 0.38509156. This is below the requested target and below the author's later reported numerical bounds. It assumes the published certificate's analytic soundness and aggregate floors, and checks the new arithmetic exactly; it does not replay the original Lean proof.

The packed numerical source extracts are pinned to public repository Asaka-Astronage/frankl-3850905 at commit 67375c795007517d947ea4bf97e092bfc8dc4fb9, with original file paths and blob hashes recorded in the JSON.

`verification_summary.json` records completed checks. `MANIFEST.sha256` records file hashes for this archive.
