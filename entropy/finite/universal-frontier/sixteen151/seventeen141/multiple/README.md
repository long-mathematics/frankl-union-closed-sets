# Two or more triples on 17 points at 141 members

**Every multiple-triple case at 17 points and 141 members is excluded for a normalized minimum counterexample.** At this size the triples are disjoint, so their number is at most five. All four exclusions cover every compressed column order. [Disjointness theorem](../../../../fourteen/context/frankl_restrictions.md) · [Normalization and rank constraints](../../../../rank-entropy/rank.tex)

* **Two triples.** Gurobi 14.0.0 found 488 positive integer multipliers that contradict the rank, disjoint-triple completion and trace inequalities. These include 25 refined fibre inequalities, 34 Gram inequalities and three entropy inequalities. The verifier reconstructs the rows at 17 points with 122 residual members and checks strict separation using integer arithmetic. [Multipliers](two-triples.json.gz) · [Completion and trace inequalities](../../../sixteen149/multiple/README.md)
* **Three or four triples.** The 139-member price list for each triple count gives an exact contradiction when rebuilt at 141 with the rank and partner counts in the transfer theorem. [Transfer proof and further endpoints](../../structure/transfer.md)
* **Five triples.** The original fixed-rank certificate has 392 positive multipliers. [Initial rank screen](../../../rank-screen.tsv) · [Initial certificate archive](../../../rank-certificates.json.gz)

Run `python3 -B check.py` in this directory to verify all four cases using the Python standard library. [Checker](check.py)
