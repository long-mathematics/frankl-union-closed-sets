# Two or more triples at 143, 145 and 147 members

At each of these three sizes, a normalized 16-point counterexample could have **at most one triple**. Overlapping triples are already excluded at these sizes, so two through five triples exhaust the other possibilities. The certificates cover all compressed column orders at once. [Triple disjointness](../../../fourteen/context/frankl_restrictions.md) · [Normalization and residual degree bounds](../../../rank-entropy/rank.tex)

| Members | Two triples | Three triples | Four triples | Five triples |
| ---: | ---: | ---: | ---: | ---: |
| 143 | 437 | 514 | 571 | 158 |
| 145 | 442 | 508 | 278 | 174 |
| 147 | 457 | 508 | 298 | 165 |

Each entry counts the positive integer multipliers in a verified contradiction. The nine certificates for two through four triples use the disjoint-triple orbit and trace inequalities from the 149-member computation. Each family size has its own residual row count $L=m-18$, degree caps and entropy bound. The three five-triple certificates come from the initial rank screen. [Model and trace inequalities](../../sixteen149/multiple/README.md) · [Nine new certificates](certificates.json.gz) · [Three earlier certificates](../../rank-certificates.json.gz)

Gurobi 14.0.0 selected the nine new price lists using dual simplex with one CPU thread. To verify all twelve contradictions, run the command below from this directory with Python 3.10 or newer. The checker reconstructs the inequalities and their size-dependent bounds, sums the coefficients as integers and verifies a strict separation in each case. [Verifier](check.py)

```sh
python3 -B check.py
```
