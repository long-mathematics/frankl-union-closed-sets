# Full55 model: audit and limits

## Scope

The two real instances cover canonical minimum-counterexample families
with 55 members and 13 active coordinates. Both use the independently
proved critical-pair normal form and impose no bound on the number of
join-irreducibles. The strengthened instance additionally uses the proved
first-shell frequency-band restriction. See `ENCODING.md` for the
mathematical reduction and complete clause semantics.

The scope is conditional on the mathematical normalizations of a smallest
counterexample. A satisfying assignment nevertheless has a stronger,
unconditional interpretation: after the independent mathematical replay,
it is an actual counterexample to Frankl. An UNSAT result would exclude
the canonical shell only after an independently checked proof and the
mathematical reduction have both been accepted.

## Independent source audit

The separate incidence-recursion agent read the encoder and confirmed all
of the following before the strengthened run finished:

- The L-block normal form consists of the empty trace, eleven principal
  downsets, and one extra distinct trace.
- The complement of the maximal original row avoiding z is exactly the
  principal downset of z in the coordinate-implication order. Critical
  x and y are excluded from these principal complements.
- A linear extension gives the imposed natural labeling without losing
  isomorphism classes. The principal rows make the chosen order exactly
  the implication order of the ordinary coordinates.
- Boolean constants in cardinality constraints, the pair frequency 27,
  the ordinary complement lower bound 28, and the minimum member size
  constraints have the correct signs and bounds.
- Q inequalities and strict sorting enforce distinct rows; the global
  bottom and top have the intended meanings.
- The intersection selectors require actual matching output rows and
  impose every necessary intersection, with only automatic cases omitted.
- The optional frequency band is justified under the recorded
  member/support minimality assumptions.
- Neither instance imposes a generator-count restriction or assumes a
  classification of equality families.

The independent auditor's verdict was that the encoding audit passed.
This is a mathematical/code audit, not a proof of an UNSAT conclusion.

## Source identities at audit

| File | SHA-256 |
|---|---|
| block_sat.py | `2e9552f6d12368ca4dd67f5fbe3bdebeb996f2a1e51f50a6a2b0e592f44b8884` |
| verify_blocks.py | `4379fd60ead40ff3b080bfc4480c55233347d9033afa14a8b8c618140ba6a3c0` |
| sanity.py | `c5a17bbe868e2cb84dad184201b250c04c5fe951df429761b3bcca63e7a4fa49` |

Runtime: Python 3.12.14; python-sat 1.9.dev25; CaDiCaL 1.9.5.

## Sanity evidence

`sanity_results.json` records four completed checks. Two known positive
families were decoded and checked by a separate standard-library verifier:
the Boolean family on four coordinates (16 members, 256 ordered
intersections and unions), and a pinned 10-member closed family (100
ordered intersections and unions). Two negative tests returned UNSAT:
an impossible fixed-pair frequency cap and an explicitly missing
within-block intersection. These small negative results are test outcomes,
not substantive exclusions of an unknown Frankl case.

## Interpretation of time limits

Each real run has a 90-second worker wall-time budget. If that budget is
reached, the parent process terminates the worker and records `unknown`.
No conclusion about satisfiability, no partial proof, and no exclusion of
55-member counterexamples may be inferred from this outcome. Proof files
are written only on completed UNSAT results and must then be independently
checked; model replay is mandatory for completed SAT results.

The final run statuses and hashes of the concrete inputs and outputs are
recorded separately in `STATUS.json`.
