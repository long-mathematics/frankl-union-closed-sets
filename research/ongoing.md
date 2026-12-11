# Ongoing research on Frankl’s conjecture

[Repository overview](../README.md) · [Finite proof and replay](finite161/README.md) · [Height manuscripts](height/README.md) · [Approaches to the full conjecture](full-conjecture/README.md)

Frankl’s conjecture remains open. This page tracks the latest research drafts, their computational checks and the cases still to be decided. The [submitted manuscripts](../README.md#hexagon-submissions) retain their original claims and version numbers.

## 11 December 2026 — A proposed lower bound of 161 sets

The [newest calculation](finite161/README.md) closes all remaining branches at 159 members. Deleting a minimal member then excludes 160. Every counterexample would have at least **161 members** and at least **three distinct columns of degree 80 or more**. The [36 additional integer certificates](finite161/replay.txt) passed. The mathematical reductions still need independent review.

Three ideas made the difference. On seven points we count all the unions forced by the triples and fours. For a triple in the family we reveal its three columns together. Either their entropy rules out the candidate or their possible joint counts constrain the rank equations. A [direct convolution check](finite161/audit.txt) reproduced all six tables. In the remaining 19-column case without triples we retain the empty member's weight even after other rows can share its projected history.

### First stage at 159 sets

The [new draft](finite159/README.md) extends the [151-set argument](../entropy/finite/universal-frontier/universal151/README.md). Under the stated inputs, every union-closed family with nonempty union and at most **158 distinct members** has an element in at least half its members. Count the empty set when present. On at most 17 distinct nonzero incidence columns, the exclusion goes through 160 members.

**What changed.** If a member admits several partitions into two disjoint members, points that stay together in every partition form blocks. Taking unions of opposite sides forces the complement of each block inside the member. Counting the ordered pairs that produce these unions sharpens the entropy bound. On eight points, 25 minimal profiles suffice. [Proof of the counting rules](finite159/proof.md#3-complementary-partitions) · [Independent table check](finite159/logs/audit.txt)

**What was checked.** The [integer replay](finite159/logs/extension.txt) covers 132 exclusions at sizes 151–157, 54 further certificates at size 159 and 96 degree-cap certificates with 359 scalar cases. MOSEK proposed certificates. Verification uses Python integers and C++ enumeration and requires no optimization solver. Both [upstream replays](../entropy/finite/universal-frontier/universal151/certificates/README.md) passed. The written reductions, including the ground-size and local configuration inputs, still warrant independent review.

### Cases closed by the second stage

It suffices to eliminate 159 members. Deleting a minimal member of a 160-member counterexample would leave a counterexample of size 159. Minimize first the family size, then the number of distinct nonzero columns, and stabilize the column order. A triple here means a three-element member of this representative.

| Columns | Triple counts still possible | Additional restriction |
| ---: | --- | --- |
| 18 | 0, 1, 2, 3 | Three triples require a strict comparison between two columns. |
| 19 | 0, 1, 2 | |
| 20 | 0, 1 | |

The [first checker](finite159/verify.py) stops at exactly these cases. The [second checker](finite161/verify.py) generates all their missing obligations.

### Feedback and degree bounds

The size exclusion implies that a maximum degree of at most D permits at most twice D members for D up to 78. This forces more edges in the next coordinate projections. Feeding those edges into the entropy calculation gives [upper bounds through degree 85](finite159/README.md#consequences-for-degree-caps). The 161-set continuation improves the bound at degree 79 to 158. The maximum frequency is strictly above 49% through 169 members and strictly above 48% through 179 members. The third-largest degree among distinct columns in any counterexample is at least 80.

The [earlier feedback package](feedback/README.md) contains the directional edge proof and first cap table. Its [saturation calculations at 151](feedback/saturation151/README.md) document which weaker relaxations still allowed feasible profiles.

### Height seven

The [six-level proof](height/frankl-height-six.tex) treats families with at most six nonempty members in a longest strict chain. The [seven-level manuscript](height/frankl-height-seven.tex) proves the next case when the graph of pairs whose complements are absent has maximum degree at most three. A [second seven-level argument](height/seven-lines.md) covers every family where all pair closures have rank two and at most four points. This permits a point to belong to arbitrarily many exceptional pairs. The proof counts all replacements of a generator and uses distinct lines to control the size of the intersection of the lower covers. The [arithmetic checks](height/checks_transfer.txt) passed. The unrestricted seven-level case remains open.

The [new projection test](finite159/height.md) forces at least three strict steps above every member of size at most seven. The [witness checker](finite159/height_filter.py) works directly with the original rows after identifying equal columns. It implements the obstruction in Proposition 6 of the six-level manuscript. A witness is necessary and may also occur in families satisfying Frankl’s conjecture. The finite size proof uses neither height manuscript.

### Other directions

The [generator argument](potential-capacity/polynomial/) covers triples with at most four additional generators of arbitrary size. The [deletion and union transport note](full-conjecture/deletion-transport/README.md) identifies two open structural questions involving three tight columns and entropy-preserving couplings. The [generator refinements](../generators/two-laws/refinements/README.md) give exact calculations for further regular linear systems.
