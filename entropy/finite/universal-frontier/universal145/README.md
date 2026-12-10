# Universal lower bound of 145 members

**A counterexample to Frankl’s conjecture must have at least 145 distinct members.** This computer-verified bound uses the reproduced theorem on at most fourteen points. The earlier universal verification excludes sizes through 142. To exclude 143, choose a minimum first by number of members and then by distinct nonzero columns. Smaller grounds are covered through sixteen points, and the prefix computation excludes twenty-one points and above. [Universal 143 and its dependencies](../universal143/README.md) · [Sixteen-point lower bound of 151](../sixteen151/README.md) · [Prefix verification](../prefix/README.md)

| Points at 143 members | Zero triples | Exactly one triple | Two or more triples |
| ---: | --- | --- | --- |
| 17 | 41 impossible omissions, 252 orders in one input | 7 disjoint-base ranks | 2–5 triples |
| 18 | 41 impossible omissions, 167 packing exclusions, 173 remaining orders | 8 disjoint-base ranks | 2–6 triples |
| 19 | 41 impossible omissions, 445 orders in one input | 9 disjoint-base ranks | 2–6 triples |
| 20 | 41 impossible omissions, 582 orders in one input | 10 disjoint-base ranks | 2–6 triples |

**Triple-free verification.** On 17, 19 and 20 points COPT 8.0.7 reported the full conditional marked Gram model infeasible. MOSEK returned unknown on those same inputs. On 18 points the full relaxation admitted a fractional optimum. The successful proof uses 66 smaller inputs covering all 173 packing survivors and all integer four-set counts from 0 through 123. MOSEK 12.0.1 supplied the decisive infeasibility status on 38 inputs, COPT on 28. A second proof needs eleven inputs: bounds on the integer number of four-sets control both the marked partner counts and its square. Each solve used one thread. The public checker covers all $173\cdot124=21{,}452$ order–count pairs. [Eleven-input proof and replay](four-counts/README.md) · [Full-order receipts](zero.json.gz) · [18-point proof, partition and solver records](../universal143/next-zero18/README.md) · [How exact cardinalities and smaller projections enter](minimality.md)

**Exact triple certificates.** One triple specifies a largest disjoint member whose eight extensions are present. The 34 possible choices of its rank across these grounds give exact integer contradictions. Multiple disjoint triples impose further restrictions: the largest member disjoint from any one triple contains all the others. The 19 ground/triple-count cases at 143 close with integer multipliers. The multiple-triple check also covers every relevant ground at 145, 147 and 149 members. [One-triple proof and replay](../sixteen151/structure/disjoint-stars/README.md) · [Multiple-triple theorem and all 82 exclusions](../universal143/interval-multiple/README.md)

At 144 members every point in a counterexample would occur at most 71 times. Removing an inclusion-minimal member preserves union closure and leaves all frequencies at most 71 among 143 members, contradicting the computed exclusion. The remaining possible odd sizes below 151 are 145, 147 and 149. Exact one-triple and multiple-triple proofs now exclude every case containing a triple on the relevant grounds through 149 members. The 20-point, 145-member triple-free case is also excluded. This leaves 12 pairs: 17–19 points at 145, 17–20 at 147 and 17–21 at 149. [Triple-free progress and order inventory](next-orders/README.md) [Current frontier](../README.md#what-universal-151-would-require)

## Replay

Run the first command from this directory with Python assertions enabled. It replays the integer certificates, verifies the numerical coverage and checks the earlier prefix thresholds. The second command additionally regenerates the 14 inputs in the shorter proof and compares their metadata and SHA-256 digests. The independent 66-input subdivision has its own rebuild command. Numerical infeasibility is part of the proof. [Combined checker](check.py)

```sh
python3 -B check.py
python -B check.py --rebuild
```
