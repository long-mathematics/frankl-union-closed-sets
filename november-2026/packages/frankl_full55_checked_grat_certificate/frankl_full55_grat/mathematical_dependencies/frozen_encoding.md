# Generator-independent 55-member SAT model

This directory searches the entire canonical `M=55, n=13` shell. It places
**no restriction on the number of irreducible generators**. The mathematical
normalizations are recorded below. A timeout means **UNKNOWN**. A solver
UNSAT report is not treated as certified until its proof has been checked.

## Mathematical completeness argument

Choose a globally member-minimum counterexample, with support minimized
after its member count, and arrange that the empty set belongs to it.
The independently audited invariant argument gives `M >= 4n+3`; the
established support bound gives `n >= 13`. Thus the first remaining member
count is `M=55`, and its canonical support has exactly `n=13` points.

The critical overlap-one theorem supplies critical coordinates `x,y`,
both of frequency 27, with full codegree 13. Their original joint counts
are `(neither, x only, y only, both) = (14,14,14,13)`.

Let `W` be the other 11 coordinates. Work with complements of the original
members. A complement's two fixed bits record absence of `x,y`:

| Block | x absent | y absent | Row count |
|---|---:|---:|---:|
| L | 0 | 0 | 13 |
| R | 0 | 1 | 14 |
| S | 1 | 0 | 14 |
| T | 1 | 1 | 14 |

The original family has the canonical crown consisting of its top and
the maximal avoiding rows `Z_i`. All crown rows other than `Z_x,Z_y`
contain both `x,y`. There are 12 such rows: the top and the eleven `Z_i`
for `i in W`. Their complements are empty and the eleven principal
downsets `D(i)` of the coordinate-implication poset on `W`. The residual
intersection of the two critical columns has one row, so the entire L
block is exactly

`L = {empty, D(0), ..., D(10), Q}`.

Here `Q` is nonempty and different from every principal downset. Every
complement trace on `W` is a downset of the same poset. Relabeling `W`
by a linear extension permits a natural labeling: `i < j` whenever
`i` is strictly below `j` in the poset. This does not restrict isomorphism
classes. Within each of `R,S,T`, rows can independently be sorted by
their unsigned bit-mask value.

The original empty member places the full `W` trace in T. The original
top places the empty trace in L. Every nonempty original member has
size at least 3. Consequently:

* L traces have size at most 10.
* R and S traces have size at most 9.
* The last T trace is all of W; every other T trace has size at most 8.

Every ordinary coordinate has original frequency at most 27, equivalent
to appearing in at least 28 of the 55 complements. The fixed block sizes
already give `x,y` frequency 27. There must be at least one additional
critical ordinary coordinate, since a member-minimum counterexample has
at least three critical coordinates.

These properties are necessary for a smallest 55-member counterexample.
Conversely, **any satisfying assignment in the real instance decodes to
an actual union-closed family of 55 distinct sets in which every point
has frequency at most 27**. Mathematical replay checks this directly.

## Exact closure encoding

The complement family is intersection-closed. The block of an intersection
is the bitwise AND of its two absence-bit labels:

| Input blocks | Output block |
|---|---|
| L with any block | L |
| R with R | R |
| S with S | S |
| T with T | T |
| R with S | L |
| R with T | R |
| S with T | S |

For every unordered nontrivial pair of input rows, a clause selects at
least one row in the required output block. For each selector `s` and
each coordinate, three clauses encode

`s => (output_bit <=> (left_bit AND right_bit))`.

All selectors refer to existing output rows; no anonymous or duplicate
outputs are counted. Self-intersections and intersections with the global
empty or full complement are automatic and are omitted. Distinctness
within L follows from the natural principal rows and the explicit Q
inequalities. Strict sorting makes rows distinct within R, S, and T.
Different blocks have different absence-bit patterns, hence cannot collide.

The real baseline has 32,444 variables and 475,363 clauses, including
18,538 intersection selectors. Exact intersection closure accounts for
442,016 clauses. These are build counts, not solver conclusions.

## Optional frequency-band strengthening

With `--frequency-band`, the additional audited first-shell/projection
cut is imposed: among the eleven ordinary points, at most one can have
original frequency 25 or 26; every other ordinary point has frequency
27 or at most 24. Equivalently, complement counts are 28 or at least 31,
except for at most one count of 29 or 30.

This strengthening uses the theorem that at most one undominated point
is noncritical in the first shell, together with the coordinate-deletion
degree-gap bound. It therefore requires the recorded support-minimality
premise or independently verified smaller-support cases. It is a separate
flag, so the baseline can be examined without this additional cut.

No `g=9` results, rank restrictions on generator types, lower bounds of
six critical points, or generator-count-specific symmetry assumptions are
included in either version.

## Independent checks

`verify_blocks.py` uses only the Python standard library. It reconstructs
all complement and original members, checks every ordered intersection and
union, checks counts and all coordinate frequencies, verifies the exact
poset and its principal downsets, and checks separation. It does not use
SAT selectors, auxiliary counter variables, or the closure-building code.

`sanity.py` checks four cases:

1. With two ordinary coordinates and all four blocks of size four, the
   relaxed cap-8 model is SAT and decodes to the full Boolean family
   on four points. All 256 intersections and 256 unions are replayed.
2. Lowering its frequency cap to seven is UNSAT.
3. A pinned 10-member intersection-closed example is SAT and all 100
   ordered intersections and unions are replayed.
4. Pinning R to the two singleton ordinary traces, while omitting their
   intersection from R, is UNSAT. This checks a closure-specific failure,
   independent of the fixed critical-pair frequency cap.

All four checks passed; the record is `sanity_results.json`.

## Commands

```bash
python round4/full55_solver/sanity.py

python round4/full55_solver/block_sat.py \
  --timeout 90 \
  --output round4/full55_solver/full55_base_90s.json \
  --cnf round4/full55_solver/full55_base.cnf \
  --proof round4/full55_solver/full55_base.drat
```

The strengthened run adds `--frequency-band` and uses separate output,
CNF, and proof paths. On SAT, mathematical replay is mandatory. On UNSAT,
the DRAT text is saved with `proof_independently_checked: false` until
the checker has completed. Worker termination at the time limit records
`status: unknown` and makes no mathematical claim.

## Completed real searches

| Instance | Variables | Clauses | Worker wall time | Result |
|---|---:|---:|---:|---|
| Baseline | 32,444 | 475,363 | 90.111 seconds | UNKNOWN |
| Frequency-band strengthening | 50,010 | 510,570 | 90.125 seconds | UNKNOWN |

Both workers reached their prescribed wall-time limits. Neither run
produced a counterexample, an UNSAT certificate, or an exclusion of the
55-member case. No 57-member search was attempted. `STATUS.json` records
the exact run metadata, commands, and file hashes. `AUDIT.md` records the
independent source audit and its scope.
