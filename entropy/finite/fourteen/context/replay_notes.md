# Independent integer checks for 13 and 14 points

Run this command with the extracted `frankl-13` directory and the root of the extracted 14-point package. The checker uses Python 3.10 or later and its standard library.

```sh
python3 -IB replay.py /path/to/13/frankl-13 /path/to/14
```

The program reads 23 compressed JSON certificates and checks their SHA-256 fingerprints before use. It imports no archived code and refuses optimized Python because the proofs use assertions. A successful run ends with `PASS` and a scope qualification. Fingerprints identify the specific inputs and will reject a recompressed copy.

## Scope

Assume a separating union-closed family on its stated ground set containing the empty set and full set, with each element occurring strictly less than half the time. Write the minimum for the smallest size of a nonempty member.

| Ground | Hypotheses | Check |
|---|---|---|
| 13 | Minimum 6 | Direct minimization in the seven nonzero exterior layers |
| 13 | Minimum 3, 4 or 5 | 212 linear leaves, including the triple classifications |
| 14 | Minimum 6 | Three leaves with integer gaps 14,264, 2,631,839 and 795,427 |
| 14 | Minimum 4 or 5, at most 114 members after normalization | 91 and 19 leaves, respectively |
| 14 | Minimum 5 | At most 194 five-sets by moments. Successive trees exclude up to 50, 100 and 200 five-sets in 55, 103 and 105 leaves |
| 14 | Minimum at least 4 | At most 93 four-sets by moments |
| 14 | Minimum at least 3 with at most two triples, pairwise disjoint | At most 98 four-sets by moments |

The 13-point publication counts **221 terminals**. It includes 212 linear leaves plus nine terminals for minimum six. Exterior sizes 3 and 4 have two terminals each and the other five sizes have one each. Here direct minimization replaces those nine terminals. The seven minima are 4, 6, 6, 5, 6, 9 and 14.

These checks cover only part of the full 14-point argument. They do not establish the triple restriction assumed for the last row, the avoidance bound, the full minimum-four or minimum-three tree systems, or any general lower bound on the size of a counterexample. In particular, the two checks with cap 114 **take the cap as a hypothesis**. The minimum-five proof has no such hypothesis. No lattice enumeration is required for this script.

## Mathematical inputs

The ordinary reductions add the empty set if necessary, identify equal incidence columns, and use the singleton or pair injection for minima 1 and 2. Adding the empty set preserves strict failure but can change a size cap. For minima at least 7, summing the cardinalities suffices on 13 or 14 points. The full set offsets the empty set and all other members have at least half the ground size. For the reduction below 13 points we cite [Vučković and Živković on 12 elements](https://ipsitransactions.org/journals/papers/tir/2017jan/p9.pdf).

The local counting inputs are the thresholds for triples and the thresholds for four-sets through six-sets summarized by [Pulaj and Wood, pp. 2 and 6, Theorems 2.2–2.5](https://arxiv.org/pdf/2301.01331). The code treats these as premises. For a fixed rank, larger local caps follow by double counting over all one-point deletions. In the minimum-five moment check, the only local counting rows bound the number of facets of a missing set by one, which follows from unions of two distinct facets.

For a triple S in a strict failure, let M be the union of members disjoint from S. Above M all eight traces on S occur. If a singleton trace were absent there, no exterior fiber could contain both the empty trace and that singleton, by union with M. Every nonempty fiber contains S. The other two points would therefore have combined frequency at least the total number of sets. This also makes the traces above the full exterior upward closed. The 13-point trees first exclude sizes 3 through 7 for M, before using the resulting bound in the remaining cases. The smaller sizes are impossible by the full trace and minimum assumptions.

For minimum 6 on 13 points, fix a six-set S. A member with trace T on S and exterior size j contributes `3 |T| + 2 j − 16`. Every occupied exterior fiber contains the full trace S. At j = 0 the empty and full traces give a combined −14, canceled by the last layer. Minimization can restrict attention to closures of the full trace and selected negative cells, since dropping any unforced nonnegative cells can only decrease the sum.

## Computational checks

- The tree verifier averages set indicators under the stabilizer of the fixed sets. It builds point blocks by repeated bipartition and sums coefficients by block counts. If a branch contains a member of an orbit, relabeling makes the representative present. Otherwise the whole orbit is absent. No symmetry of an individual family is assumed.
- For local upper inequalities, any violation survives on the closure of the required cells and the positive cells present in the violation. The search tests these closures directly and prunes by the sum of remaining positive coefficients.
- The 14-point minimum-six verifier instead groups coefficients by the four counts determined by two anchors. Relative to a fixed six-set, it branches on another six-set with intersection size three, then two, then neither.
- The moment verifier expands signed ordered pairs by multiplying `(2xy(z−1))^d (1+x+y+xyz)^(n−2d)`. The exponents give the two sizes and the intersection. It identifies events of at most three sets by intersection counts, removes redundant unions, and bounds each remaining probability between zero and one. All certificate arithmetic is integral.
