# Ongoing research on Frankl’s conjecture

[Repository overview](../README.md) · [Finite proof and replay](finite159/README.md) · [Height manuscripts](height/README.md) · [Approaches to the full conjecture](full-conjecture/README.md)

Frankl’s conjecture remains open. This page tracks the latest research drafts, their computational checks and the cases still to be decided. The [submitted manuscripts](../README.md#hexagon-submissions) retain their original claims and version numbers.

## 11 December 2026 — A proposed lower bound of 159 sets

The [new draft](finite159/README.md) extends the [151-set argument](../entropy/finite/universal-frontier/universal151/README.md). Under the stated inputs, every union-closed family with nonempty union and at most **158 distinct members** has an element in at least half its members. Count the empty set when present. On at most 17 distinct nonzero incidence columns, the exclusion goes through 160 members.

**What changed.** If a member admits several partitions into two disjoint members, points that stay together in every partition form blocks. Taking unions of opposite sides forces the complement of each block inside the member. Counting the ordered pairs that produce these unions sharpens the entropy bound. On eight points, 25 minimal profiles suffice. [Proof of the counting rules](finite159/proof.md#3-complementary-partitions) · [Independent table check](finite159/logs/audit.txt)

**What was checked.** The [integer replay](finite159/logs/extension.txt) covers 132 exclusions at sizes 151–157, 54 further certificates at size 159 and 96 degree-cap certificates with 359 scalar cases. MOSEK proposed certificates. Verification uses Python integers and C++ enumeration and requires no optimization solver. Both [upstream replays](../entropy/finite/universal-frontier/universal151/certificates/README.md) passed. The written reductions, including the ground-size and local configuration inputs, still warrant independent review.

### What would raise the minimum to 161?

It suffices to eliminate 159 members. Deleting a minimal member of a 160-member counterexample would leave a counterexample of size 159. Minimize first the family size, then the number of distinct nonzero columns, and stabilize the column order. A triple here means a three-element member of this representative.

| Columns | Triple counts still possible | Additional restriction |
| ---: | --- | --- |
| 18 | 0, 1, 2, 3 | Three triples require a strict comparison between two columns. |
| 19 | 0, 1, 2 | |
| 20 | 0, 1 | |

These are unexcluded cases. No counterexample is known. The [case checker](finite159/verify.py) records precisely where the 159-member coverage stops.

### Feedback and degree bounds

The size exclusion implies that a maximum degree of at most D permits at most twice D members for D up to 78. This forces more edges in the next coordinate projections. Feeding those edges into the entropy calculation gives [upper bounds through degree 85](finite159/README.md#consequences-for-degree-caps). The maximum frequency is strictly above 49% through 169 members and strictly above 48% through 179 members. The third-largest degree among distinct columns in any counterexample is at least 79.

The [earlier feedback package](feedback/README.md) contains the directional edge proof and first cap table. Its [saturation calculations at 151](feedback/saturation151/README.md) document which weaker relaxations still allowed feasible profiles.

### Height seven

The [six-level proof](height/frankl-height-six.tex) treats families with at most six nonempty members in a longest strict chain. The [seven-level manuscript](height/frankl-height-seven.tex) proves the next case when the graph of pairs whose complements are absent has maximum degree at most three. The unrestricted seven-level case remains open.

The [new projection test](finite159/height.md) forces at least three strict steps above every member of size at most seven. The [witness checker](finite159/height_filter.py) works directly with the original rows after identifying equal columns. It implements the obstruction in Proposition 6 of the six-level manuscript. A witness is necessary and may also occur in families satisfying Frankl’s conjecture. The finite size proof uses neither height manuscript.

### Other directions

The [generator argument](potential-capacity/polynomial/) covers triples with at most four additional generators of arbitrary size. The [deletion and union transport note](full-conjecture/deletion-transport/README.md) identifies two open structural questions involving three tight columns and entropy-preserving couplings. The [generator refinements](../generators/two-laws/refinements/README.md) give exact calculations for further regular linear systems.
