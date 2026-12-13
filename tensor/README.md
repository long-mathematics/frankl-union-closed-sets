# Tensor methods for the union-closed frequency problem

This archive contains the new tensor investigation from 4 December 2026.
Read frankl_tensor_methods.md first.

**No universal bound above 0.4 is claimed.** The report distinguishes
proved identities and benchmarks from the missing global structural theorem.

## Contents

- [Amplification and projection](amplification/README.md) includes rare-coordinate constructions and rational reweighting. [Strict descent](amplification/descent/) rules out attainment of a sub-half infimum. [Exact regular sizes](amplification/descent/sizes.md) gives a criterion for Frankl at frequency half.

- frankl_tensor_methods.md: integrated assessment, mathematical results,
  limitations, proposed sufficient target, and primary references.
- tensor_capacity/: positive capacity, exact duality, shared-label costs,
  scalar and uniform-layer certificates, type-assembly target.
- tensor/: Boolean realization cuts, simultaneous triangle moments,
  independent-source entropy bounds and shared-label costs.
- kernel_strengthening/: tensor additivity, completely positive literal
  lift, Horn witness, marked uniform algebra, and exact private-bit
  frequencies in the paper's particular uniformization.
- insertion_generalization/insertion_theorems.md and
  verify_isotonic_insertion.py: earlier exact insertion result referenced
  by the new capacity extension.
- validation.json: outputs of the three new verifiers run for this report.
- SHA256SUMS.txt: hashes of the included substantive files.

## Run the checks

Use Python 3.10 or later from the archive root:

    python tensor_capacity/verify_tensor_capacity.py
    python tensor/verify_boolean_consistency.py
    python kernel_strengthening/verify_tensor_consistency.py

The exact rational certificates use only the Python standard library.
NumPy and SciPy are optional for independent numerical capacity diagnostics:

    python -m pip install -r requirements.txt

The diagnostic optimizer results are not used to certify the scalar or
layer gains. Those margins use rational logarithm intervals with explicit
tail bounds and outward dyadic rounding.

The optional earlier insertion verifier can be run separately:

    python verify_isotonic_insertion.py

General theorems are established by the proofs in the notes. Finite
checks audit identities, witnesses, and constants; they are not a
substitute for a dimension-independent proof of the open target.

