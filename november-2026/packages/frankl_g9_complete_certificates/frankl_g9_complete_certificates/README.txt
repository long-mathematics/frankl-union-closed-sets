COMPLETE g9 CRITICAL-PAIR CERTIFICATES — 24 NOVEMBER 2026

Result
------
All six critical-pair cases are UNSAT, with independently verified DRAT
certificates. Thus a separating, normalized minimum-(member count, support)
Frankl counterexample with M=55,n=13 cannot have exactly nine actual
irreducible generators. Combined with the handoff's analytic g<=8 exclusion,
such a 55-member minimum counterexample would need at least ten generators.

This does NOT exclude M=55 with arbitrary generator count and does NOT
resolve Frankl's conjecture. No counterexample was found.

Replay
------
From this extracted directory, run:

    python3 verify.py

Only Python's standard library and a C compiler named cc are needed. The
script hashes all six exact CNFs, their trimmed proofs, the encoder and
checker source; compiles the bundled checker; then independently checks
all six proofs. It fails if any hash or proof check fails. Each proof check
has a default 600-second limit; increase with --timeout if necessary.

    python3 verify.py --hash-only

checks just the cryptographic identities. PySAT is not required for replay.
Generating new CNFs needs the recorded python-sat==1.9.dev25 environment.

Contents and provenance
-----------------------
manifest.json is the current authoritative six-case result. Each case
directory contains its exact DIMACS, trimmed DRAT, local solve metadata,
commands, and proof-check logs. All six CNF hashes exactly match the frozen
handoff manifest; the two (2,2) cases were previously UNKNOWN and are now
independently checked UNSAT. The other four were solved and checked again
locally. Raw, untrimmed proofs remain in the local research runs directory.

encoder.py is the exact frozen pair-batch2 encoder, renamed for portability.
FROZEN_ENCODING_AND_PROOFS.md, FROZEN_PAIR_CNF_AUDIT.md, and
FROZEN_RESEARCH_NOTE.tex preserve the original mathematical reduction and
code audit. Their historical solver-status paragraphs describe the earlier
checkpoint and are superseded by manifest.json. No frozen evidence was
edited. STRUCTURAL_PROGRESS.txt records further local reductions.

Every original and trimmed proof was independently checked locally; the
assembled bundle was then replayed again with verify.py. Its recorded
results are in REPLAY_RESULT.json and each portable_replay.log.

The checker is the supplied standalone drat-trim source at revision
2e3b2dc0ecf938addbd779d42877b6ed69d9a985. These six proofs use its normal
nontrivial verification path. A separate local fix for its parse-time
trivial-UNSAT exit code was used only for certain small sanity checks;
this bundle retains the original checker unchanged.

The CNF certificates establish unsatisfiability of the exact encodings.
The transfer to set families uses the supplied mathematical reductions,
including their global member-minimality and secondary support-minimality
hypotheses. Those reductions are not proof-assistant formalized.
