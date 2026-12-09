# November 2026 union-closed family results

The structural reductions and finite certificate exclude a 55-member, 13-point family under the manuscript's minimal-counterexample hypotheses. The next candidate recorded in the investigation has 57 members and 13 points. The general conjecture remains open.

Start with [the manuscript](frankl_invariants_and_exact_searches.pdf), [the subsequent structural reductions](structural_reductions_3.txt), and the [full55 reduction and checker sources](packages/frankl_full55_checked_grat_certificate/frankl_full55_grat). The [earlier manuscript and verification bundle](prior_round3) cover exact lifts and cyclic certificates. The other packages contain section bounds, eight-point invariants, tensor estimates and correlation-Horn calculations. The checkpoint distinguishes certified exclusions from interrupted or inconclusive searches.

## Replaying the certificates

[Download the original certificate packages](https://github.com/long-mathematics/frankl-union-closed-sets/releases/tag/november-2026-certificates) into one directory. The full55 ZIP is split into two pieces. With both checksum lists from this directory in the download directory, run

```sh
sha256sum -c asset-sha256.txt
cat frankl_full55_checked_grat_certificate.zip.part-00 frankl_full55_checked_grat_certificate.zip.part-01 > frankl_full55_checked_grat_certificate.zip
sha256sum -c archive-sha256.txt
unzip frankl_full55_checked_grat_certificate.zip
cd frankl_full55_grat
python3 verify_full55_grat_portable.py
```

The portable verifier requires Python 3.11 or newer, MLton, and a C compiler. It checks input hashes, rebuilds the GRAT and DRAT checkers, verifies the main UNSAT certificate, and checks all six prerequisite certificates. Use the full release archives for execution. The packages directory exposes source and proof notes for browsing.

[Conditioned coverage, dense-block transfer and early generator certificate sources](earlier). The two original generator archives are included in the certificate release.

[Initial solver handoff and November campaign source archive](local-handoff/).
