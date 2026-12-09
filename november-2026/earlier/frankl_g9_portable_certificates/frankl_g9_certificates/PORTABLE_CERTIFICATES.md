# Portable critical-pair certificates

This package records **four independently verified UNSAT cases and two unresolved
cases** in a search for a globally member-minimal Frankl counterexample with
55 members, 13 ground points and exactly nine nonempty irreducible generators.
It is not a proof of Frankl and does not exclude the whole nine-generator case.

The six cases classify the incidence types of a necessary pair of critical
points whose residual columns intersect in one row. Their possible sizes and
intersection sizes are:

| Type sizes | Intersection | Outcome |
|---|---:|---|
| 2,2 | 0 | UNKNOWN at 90-second wall limit |
| 2,2 | 1 | UNKNOWN at 90-second wall limit |
| 2,3 | 0 | UNSAT; proof independently verified |
| 2,3 | 1 | UNSAT; proof independently verified |
| 3,3 | 1 | UNSAT; proof independently verified |
| 3,3 | 2 | UNSAT; proof independently verified |

Thus any such minimum counterexample must realize its necessary pair with both
incidence types of size two. Every overlap-one critical pair has that property.

## Replaying the certificates

Extract the archive and work in its `frankl_g9_certificates` directory. A C
compiler and Python 3 are sufficient; the proof replay does not need a SAT
solver or Python packages.

```bash
cc checker/drat-trim.c -std=c99 -D_GNU_SOURCE -O2 -o checker/drat-trim
python verify_portable_certificates.py
```

The script first checks the SHA-256 hashes of all six exact DIMACS inputs, the
frozen encoding source and all four trimmed proofs. It then invokes the
independent DRAT checker on the four proved cases. To use an already installed
checker, pass `--checker /absolute/path/to/drat-trim`. To check only the file
hashes, pass `--hash-only`.

The checker source and its license are included. The exact upstream revision
is recorded in `checker/REVISION.txt` and the case manifest. Each trimmed proof
was checked separately against the same full CNF after proof trimming. The
original checker logs and the compact-proof checker logs are retained.

## What is included

- All six exact CNF files, including the two cases that timed out.
- The four small trimmed DRAT proofs and their verification logs.
- Individual solver result JSON files and `six_case_manifest.json`, with
  per-case mathematical cut profiles, hashes, sizes, timing and statuses.
- The frozen encoding source, an independently written mathematical audit,
  and an independent direct-set SAT-model verifier.
- Proof notes establishing the exact dual representation, its symmetry
  reductions, and every minimum-counterexample condition used in the search.

The underlying mathematical reductions require global minimum member count,
with support minimized next. The pair enumeration is exhaustive under those
hypotheses. The individual cases deliberately use different valid lower bounds
on critical and maximal-type counts; those values are recorded in each JSON.
The encoding never assumes all coordinate frequencies are equal.

## Regenerating an input

Regeneration uses Python 3 and `python-sat==1.9.dev25`; the replay above remains
independent of PySAT. For example, the case with type sizes two and three and
intersection one was generated with:

```bash
python dual_types_sat_pair_batch2_snapshot.py \
  --m 55 --n 13 --g 9 --min-critical 4 --min-maximal 5 \
  --require-triple --min-size 3 --exact-min-size --irreducible-types \
  --exact-generators --minimum-pair-cuts --maximal-filter-cut \
  --critical-pair 3 13 --timeout 90 \
  --output regenerated.json --cnf regenerated.cnf --proof regenerated.drat
```

Use each result JSON's `critical_pair_types`, `min_critical` and
`min_maximal_types` to regenerate its other case. The frozen source is audited
in `PAIR_CNF_AUDIT.md`. The clauses encode full union closure via an exact dual
bijection; a bounded run returning UNKNOWN establishes no exclusion.
