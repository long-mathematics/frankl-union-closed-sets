Frankl tensor research checkpoint -- 25 November 2026

Frankl is unresolved. Read RESEARCH_NOTE.txt before interpreting the data.

Finite replay (Python 3, C and C++17 compilers, no Python dependencies):
    python3 verify_research_bundle.py
This checks hashes, the four-point algebra identities, the exact four-point
enumeration list, the five-point retraction experiment, the two negative
sanity certificates twice each, and the positive sanity family. It does not
prove Frankl or validate the complete new Euclidean-price preprint.

The elementary algebraic deductions in the note are independent of that
preprint. The Euclidean evaluations use its claimed theorem as an input.
The general sufficient retraction statement is not proved.

Rebuild the M57 necessary CNF in a fresh copy of the archive:
    python3 -m venv venv
    venv/bin/pip install python-sat==1.9.dev25
    mv m57/model m57/saved_model
    venv/bin/python m57/build_instance.py
Compare the rebuilt instance.cnf SHA-256 with the manifest and saved model.
The source snapshots are supplied in m57/sources. The mathematical scope
and unformalized dependencies are explicit in the research note.

Repeat the bounded real search with CaDiCaL 1.9.5:
    cadical -t 300 --seed=0 m57/model/instance.cnf new-proof.drat
Preserve its output and return code. Any SAT model needs direct verification;
any UNSAT result needs independent proof checking and the reduction audit.
The saved result is UNKNOWN. The original incomplete 235 MB proof trace is
retained locally under work/m57/cadical_300/proof.drat and is NOT a certificate.
It is omitted from this archive; its SHA-256 is in m57/search/result.json.

The saved native_run.py and sanity.py record the exact original orchestration
and local paths. They are provenance, not path-independent replay entry points.
Use verify_research_bundle.py for the portable finite replay.

Earlier notes are frozen historical sources and have older status text.
STRUCTURAL_PROGRESS.txt section 27 and RESEARCH_STATUS_LOCAL.json record
that full55 was subsequently checked. Its large certificate is not included
or rerun here. The 116 original frozen-file hashes were checked again today.
No M55-specific generator or frequency cuts were silently applied to M57.

The C++ enumerator uses Next-Closure over the union-closure operator on
families, with empty forced. It searches possible next absent sets from
largest to smallest and accepts a closure only if its earlier prefix agrees.
This enumerates all closed families in lectic order. The four-point list was
independently compared with brute force; the five-point result remains a
finite computational check, not a general proof or a Lean formalization.

The randomized experiment uses a fixed seed but a 60-second stopping rule.
A replay on a different machine may examine a different number of cases.
Repeated generated presentations are counted. No exclusion follows from it.
