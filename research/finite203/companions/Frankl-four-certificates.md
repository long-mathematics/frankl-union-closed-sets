# Four certificates for the fifteen-point reduction

Research draft for independent review · 12 December 2026

**Proposed result.** If a strict counterexample exists on fifteen points, there is a normalized one with at most three centers, at least twelve 14-sets, and a triple or four-set. A center is a point whose incidence column strictly contains another column. The proof uses the fourteen-point theorem, its directional-edge consequence and published local Frankl-completeness bounds. The individual notes give sources and derivations. It needs no earlier numerical bounds on the size of the family.

All steps apply to the **same normalized family**. Include the empty set, reduce even size to odd if necessary and perform the stable column compression once. A failure with fewer than fifteen distinct columns would contradict the fourteen-point theorem.

| Step | Certificate | Consequence |
|---|---|---|
| 1 | [Six selected pairs](Frankl-centers.md) | At most five centers, allowing an unselected seventh center in the test |
| 2 | [Exactly five centers](Frankl-five-centers.md) | At most four centers, hence at least eleven 14-sets |
| 3 | [Exactly four centers](Frankl-four-centers.md) | At most three centers, hence at least twelve 14-sets |
| 4 | [Minimum at least five](Frankl-minimum-five.md) | Would require at most eleven 14-sets, contradicting step 3 |

Singletons and two-element sets already imply a frequent point. The four steps therefore exclude every minimum nonempty size of five or more. In particular a failure before normalization must also contain a triple or four-set, since normalization never creates a set smaller than the original minimum nonempty size.

This leaves four possible numbers of centers, zero through three. Distinguishing minimum three from minimum four gives eight broad cases. All family sizes are still treated together. This count does not prove that each remaining case can be resolved by one search.

## Replay

From the extracted archive use Python 3.10 or later. The programs use only the standard library.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB check.py --audit
~~~

The first Python command checks the four integer certificates. The optional audit counts actual sets and pairs in generated families to exercise the implementation. A single certificate here is one linear combination of inequalities, including integer squares where used, valid over the entire size range. Finding the certificates involved more exploratory solver runs. No separate search is required for the histories, leaf assignments or sizes inside a certificate.

These are proposed computer-assisted results. Exact replay verifies the arithmetic. Independent review is needed for the reductions, external inputs and translation to inequalities. The general fifteen-point exclusion and the 201-member lower bound are open.
