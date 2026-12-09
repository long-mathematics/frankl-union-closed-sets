Run: python replay.py

Requires Python 3, cc, and a C++17 compiler. Optional python-sat 1.9.dev25
enables CNF rebuilding and the exhaustive arithmetic audits. Without it, the
script still checks the saved CNF against the independent DRAT certificate.
The replay needs no network access or original handoff directory.

RESEARCH_NOTE.txt states the mathematics and every search scope.
STATUS.json is the machine-readable summary. benchmark_verified.json contains
the nine-coordinate family and its Horn rules.

The two seven-label directories contain UNKNOWN timeout records. Their
incomplete traces are deliberately not bundled and are not certificates.
Command metadata records original machine paths; replay.py uses relative
bundle paths and freshly compiled checkers.

This is a research checkpoint. Frankl remains unresolved.
