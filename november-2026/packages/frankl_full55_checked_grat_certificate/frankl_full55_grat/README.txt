GENERATOR-INDEPENDENT FULL55 CERTIFICATE — GRAT FORMAT
24 November2026, America/New_York

The full55 CNF has an independently checked refutation. Together with the
necessary reductions in the included audit, this excludes a globally
member-minimum, secondarily support-minimum, separating, empty-normalized
counterexample with M55,n13. Frankl's conjecture remains unresolved.
The mathematical reduction is internally audited, not externally peer
reviewed or fully formalized in a proof assistant.

This CNF does not fix the generator count. It uses the previously checked
g>=11 lower bound; all larger counts remain represented. The separate new
g11 exclusion and the9-point section-support result are NOT prerequisites.
The six q6/q7 section proofs that justify g>=11 are included.

The frozen general theorem M>=4n+3, odd minimum cardinality, and published
<=12-point result imply that the next possible minimum has M57,n13.
No M55-specific generator or frequency cut is transferred without a new proof.

Run python3 verify_full55_grat_portable.py. It checks all file hashes,
freshly compiles the upstream extracted Standard ML checker and the C DRAT
checker, and replays full55 plus the six finite prerequisites. Requirements:
Python, MLton, a C compiler, substantial memory and local disk space.
No optimizer or SAT solver is required for verification. Optional CNF
rebuilding uses python-sat1.9.dev25 and rebuild_full55_from_sources.py.

GRATgen conversion alone is not accepted. The separate GRATchk implementation
must print VERIFIED UNSAT against the exact saved CNF and both GRAT files.
The upstream checker was formally developed in Isabelle/HOL; this session
compiles its existing extracted ML source and does not rerun that development.
The precise trust scope is recorded in GRAT_VERIFICATION_POLICY.txt.

The complete original3.15GB DRAT proof remains preserved locally, with its
hash in the GRAT command/result records. Older DRAT traversals may still be
pending; their flags are not silently promoted. The checked GRAT certificate
is a separate sufficient proof of this exact CNF's unsatisfiability.
Exact solver commands, parameters, model mapping, source rebuild, successful
check logs and checker source identities are included.
