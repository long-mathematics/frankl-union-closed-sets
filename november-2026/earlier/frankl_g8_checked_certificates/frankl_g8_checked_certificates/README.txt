CHECKED HISTORICAL EIGHT-GENERATOR INSTANCES

These are the original exact M=51,n=13,g=8 and M=55,n=13,g=8 CNFs,
compressed raw DRAT proofs, result records, frozen sources, and checker logs.
Both original proofs were independently verified against the saved CNFs.
The later analytic generator bound supersedes these finite checks; neither
check alone proves Frankl or excludes unrestricted 51/55-member families.

To replay from this directory, with Python 3 and a C compiler:

  cc checker/drat-trim.c -std=c99 -D_GNU_SOURCE -O2 -o checker/drat-trim
  python3 verify_g8_certificates.py

The replay script checks the recorded CNF and compressed/uncompressed proof
hashes, decompresses one proof at a time, and runs the independent checker.
Allow at least 400 MB temporary disk space in addition to the archive contents.
No PySAT package is needed to replay the proofs. The original solver was
CaDiCaL 1.9.5 through python-sat 1.9.dev25.

Checker source: https://github.com/marijnheule/drat-trim
Revision: 2e3b2dc0ecf938addbd779d42877b6ed69d9a985
