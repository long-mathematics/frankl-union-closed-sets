# Universal lower bound of 147 members

**Every counterexample to Frankl’s conjecture has at least 147 distinct member sets.** This computer-verified result uses the reproduced fourteen-point theorem and the previous bound of 145. Choose a counterexample minimizing the number of members, then the number of distinct nonzero incidence columns. At 145 members the sixteen-point bound and the prefix verification leave 17–20 points. Exact certificates already exclude one or more triples on all four grounds. The 20-point triple-free case was also closed. [Previous bound and assumptions](../universal145/README.md) · [Fourteen-point verification](../../fourteen/README.md) · [High-dimensional prefix receipts](../prefix/README.md)

| Points | Triple-free verification at 145 members |
| ---: | --- |
| 17 | Of 252 eligible column orders, one new model excludes all 251 with a nontrivial star. An earlier model excludes the remaining antichain. A separate cover checks the 100 previously open orders across 12,700 order–count pairs. [Models and replay](ground17/README.md) |
| 18 | Of 340 eligible orders, earlier work excluded 185. One input excludes the remaining 155 for all 126 possible counts of four-sets. [Proof and solver receipts](ground18/README.md) |
| 19 | Exact packing excludes 257 of 445 eligible orders. Two new inputs cover the remaining 187 non-antichain orders and the antichain. [Proof and solver receipts](ground19/README.md) |
| 20 | Exact packing and 22 numerical inputs cover the 582 eligible orders. [Previous exclusion](../universal145/next20/README.md) |

On each ground the omission bound excludes a further 41 normalized orders. A seven-point omission could contain at most 65 members of a triple-free family with no singleton or pair, whereas at least 73 family members omit the distinguished point. Both MOSEK 12.0.1 and COPT 8.0.7 returned explicit infeasibility on each new primary input in the table. These floating-point verdicts are the numerical part of the proof. The earlier reductions to these grounds and triple counts also enter the conclusion. [Multiple triples](../universal143/interval-multiple/README.md) · [One triple](../sixteen151/structure/disjoint-stars/README.md)

**Why the smaller models work.** For a uniform residual member, the actual degree deficit increases the entropy lower bound. A nontrivial star gives an additional exact contribution by choosing its leaf, or the leaf and center, as the first coordinates of the entropy calculation. On the other side, for a five- or six-point output we can count exactly how many ordered pairs of residual members produce that particular union. Keeping those multiplicities tightens the upper bound while retaining the same local profile variables. [Leaf and degree argument](ground18/leaf-entropy.md) · [Comparable-coordinate argument](ground19/README.md) · [Small-output counts](output-entropy.md)

At 146 members, a strict failure has point frequencies at most 72. Removing an inclusion-minimal member preserves union closure and gives a failure at 145, already excluded. This proves the unrestricted bound. The subsequent [147-member exclusion](higher/README.md) raises the universal bound to 149. [Frontier and ground intervals](../README.md#what-universal-151-would-require)

Run the first command from this directory with Python assertions enabled. The second additionally regenerates the new conic inputs using MOSEK Fusion and checks their SHA-256 digests. The checker replays the exact one- and multiple-triple certificates at 145 and checks the earlier prefix coverage. [Combined checker](check.py)

```sh
python3 -B check.py
python -B check.py --rebuild
```
