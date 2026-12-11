# At least 155 members on fifteen points

A counterexample on fifteen distinct nonzero incidence columns would need **at least 155 distinct sets**. The earlier computation gives at least 153, and the theorem through fourteen points allows us to choose a smallest failure on fifteen points. At size 153 the normalized family has at most five triples and they are pairwise disjoint. [Normalization and earlier bounds](../README.md) · [Triple intersection bounds](../../fourteen/context/frankl_restrictions.md)

| Triples at size 153 | Verification |
| ---: | --- |
| 0 | One input covers all 131 admissible compressed column orders and every four-set count. MOSEK 12.0.1 and COPT 8.0.7 both report primal infeasibility. [Model and receipts](zero/README.md) |
| 1 | Five integer certificates cover all possible sizes of the union of members disjoint from the triple. Gurobi 14.0.0 found the multipliers. [Derivation and replay](one/README.md) |
| 2–4 | Three earlier fixed-size integer certificates exclude these cases without splitting on rank counts. [Integer-rank verifier](../integer-ranks/README.md) |
| 5 | The fixed-size rank archive contains a single integer certificate for this case. [Certificate archive and verifier](../../rank-extension/README.md) |

At size 154 every degree is at most 76 in a strict failure. Deleting an inclusion-minimal member preserves union closure and leaves a failure at size 153 on at most fifteen points. This excludes 154 as well. The fifteen-point conjecture for arbitrary family size remains open.

Run `python3 -B check.py` in this directory to replay all six triple counts. With MOSEK Fusion installed, `python -B check.py --rebuild` also regenerates the triple-free input and matches its digest. The zero-triple exclusion uses floating-point solver verdicts.
