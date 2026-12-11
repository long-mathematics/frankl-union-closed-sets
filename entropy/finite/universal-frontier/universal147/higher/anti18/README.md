# The 18-point antichain at 147 members

**Five conic inputs exclude the triple-free antichain order on 18 points at 147 members.** The first two restrict the number $Q$ of four-sets. The next three treat $15\le Q\le19$ by bounding the minimum residual point degree $d$ and the joint frequencies of pairs of points. Both solvers read every input. Three inputs received explicit primal-infeasibility decisions from both engines. The other two received such decisions from different engines. These are numerical exclusions. [Solver records and input digests](runs.json.gz) · [Coverage checker](check.py)

| Branch | COPT 8.0.7 | MOSEK 12.0.1 |
| --- | --- | --- |
| $0\le Q\le14$ | Numerical | Primal infeasible |
| $20\le Q\le127$, with one four-set fixed | Infeasible | Primal infeasible |
| $15\le Q\le19$, $2\le d\le53$ | Infeasible | Primal infeasible |
| $15\le Q\le19$, $54\le d\le55$, all two-point scores below 195 | Infeasible | Primal infeasible |
| $15\le Q\le19$, $54\le d\le55$, some two-point score at least 195 | Infeasible | Ill-posed certificate or unknown |

Here a MOSEK primal-infeasible entry requires both its primal-infeasibility certificate status and its primal-infeasible problem status. The records retain the termination codes and the inconclusive attempts. No cone infeasibility was inferred from an ill-posed, unknown or numerical status.

In the antichain, the top and the 18 one-point omissions are all marked. Removing them and the empty set leaves $L=127$ residual rows. Every point occurs in at most 73 members, 18 of which are marked, so its residual degree is at most 55. Two residual edges in every direction give degree at least two. All four-sets are residual. When $Q>0$ one four-set can be fixed up to relabelling. For $2\le d\le53$, reserving a minimum-degree column as the first entropy reveal strengthens the rank model. [Rank and projection proof](../../../../rank-entropy/rank.tex) · [Four-set anchor](../anti17/README.md) · [One-coordinate entropy argument](../../ground18/leaf-entropy.md)

For the remaining degrees 54 and 55, let $a,b$ be the degrees of two points and let $c$ count residual rows containing both. Reserving these two coordinates gives an integer lower bound on the gain in $L^2H(X\cup X')$ above the existing entropy and degree terms. The input counts of the four patterns are $L-a-b+c,a-c,b-c,c$, which determine the union pattern counts exactly. In the full family there are at least five edges in the first coordinate direction. Each edge has a distinct endpoint where the two coordinates disagree. Only the two coatoms omitting these respective points have disagreeing coordinates among the discarded rows. This proves $a+b-2c\ge3$ for each residual pair of columns. [Seven moment identities, prefix formulas and rounding](../anti19/README.md#revealing-two-coordinates) · [Finite profile calculation](../two_points.py)

A score of at least 195 for any point pair gives that extra entropy lower bound. Otherwise all 153 unordered point pairs have scores below 195. Their average score is then an available lower bound, and their degree and overlap counts satisfy the seven double-counting identities in the shared exporter. This covers both sides of the last split without assuming that fractional model solutions represent actual families. [Two-point model](../two_points.py)

Run `python3 -B check.py` to verify the partition and solver statuses. With MOSEK Fusion installed, `python -B check.py --rebuild` also regenerates the five CBFs and compares their dimensions and SHA-256 digests.
