# Entropy and weighted pairs in union-closed families

[Manuscript](frankl_entropy.pdf) · [LaTeX source](frankl_entropy.tex) · [Finite search](finite/README.md) · [Short checks](check.sh)

For a finite union-closed family with nonempty union, let $m$ count distinct members and $p_*$ denote the maximum element frequency as a fraction of $m$. The empty set counts if present. The size cutoffs below use natural logarithms. There is no restriction on the size of the ground set.

[Counting distinct unions and comparing entropy bounds](frankl_entropy_extensions.pdf) · [LaTeX](frankl_entropy_extensions.tex) · [Coordinate deletion](deletion/README.md) · [Change of input law](transfer/README.md)

## Rank counts and entropy

[Paper](finite/rank-entropy/frankl_rank_entropy.pdf) · [Proof guide](finite/rank-entropy/README.md) · [Nonuniform sampling by rank](finite/rank-entropy/tilt.md)

Remove the empty set, the full union and the largest member avoiding each point. Draw two independent uniform members from the remaining family. Counting pairs by the sizes of both inputs and their union bounds the output entropy. Positive semidefinite inequalities relate the different input sizes.

On fifteen points, principal-filter inequalities and exact interval certificates force at least **27** members of sizes 3 through 5 and **39** of sizes 3 through 6 in every separating counterexample. With the fourteen-point theorem the bounds increase to **33** and **59**. [Proof and 62 exact certificates](../research/feedback/ranks/README.md) · [Earlier interval extension](finite/fifteen/ranks-through-six/README.md)

The three possible minimum nonempty sizes 3, 4 and 5 remain open here. [Interval certificates](finite/rank-entropy/intervals.txt) · [Fourteen-point replay](finite/fourteen/README.md)

## Strict frequency guarantees

The [updated degree-cap induction](../research/finite159/README.md#consequences-for-degree-caps) gives **$p_*>0.49$ through 169 members** and **$p_*>0.48$ through 179 members** under the proposed 159-set bound. The [earlier calculation](../research/feedback/README.md) starts from the 151-set theorem.

Read each half of the table independently. Each row applies to every smaller family.

| $\ln m\le$ | Includes $m\le$ | $p_*>$ | $\ln m\le$ | Includes $m\le$ | $p_*>$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | $10^4$ | .455 | 90 | $10^{39}$ | .403 |
| 15 | $10^6$ | .450 | 109 | $10^{47}$ | .400 |
| 22 | $10^9$ | .435 | 155 | $10^{67}$ | .395 |
| 32 | $10^{13}$ | .425 | 231 | $10^{100}$ | .390 |
| 45 | $10^{19}$ | .416 | 300 | $10^{130}$ | .389 |
| 60 | $10^{26}$ | .410 | 470 | $10^{204}$ | .387 |
| 75 | $10^{32}$ | .405 | 692 | $10^{300}$ | .3855 |

The extended 45% and 40% rows apply to the maximum frequency in the original family. A further interval gives $p_*>4/9$ through $\ln m\le18$. Deleting sets containing the leading point then shows that a counterexample whose runner-up occurs in under 40% of its sets would need at least 72,955,523 sets. The runner-up also gives an upper bound on the fraction of the Boolean cube occupied. [Extended cutoff verifier and scope](frequency/strict_cutoffs.md) · [Second-highest frequency and sparsity](frequency/runner-up.md)

The [overlap argument](deletion/quadratic.md) adds $`p_*>.405`$ through $`\ln m\le75`$ and $`p_*>.4001`$ through $\ln m\le105$. For the unbounded range, the [transfer note](transfer/README.md) states precisely which external certificate inequalities it uses to obtain $p_*>.3850915633$.

Yang and Zhang’s preprint reports $p_*>.38880$ without a size cutoff. The table gives a higher guarantee over its ranges through $\ln m\le300$. [Yang and Zhang, 10 December 2026](https://hexagonmath.org/2612.01098v1)

Sections 2–8 of the weighted-pairs paper combine the [Chase–Lovett scalar inequality](https://arxiv.org/abs/2211.11689) with a change of measure on both inputs and outputs. For a weighted incidence score $S$, take input probabilities proportional to $e^{-LS}$ and compare the union law with weights $e^{Ax-Bx^2}$, where $x$ is the score centered at its tilted mean. The least joint occurrence probability enters both the two-coordinate entropy gain and the bound on the second moment.

| Argument | What the verifier checks |
| --- | --- |
| [Weighted triangle inequality](frequency/triangle.md) | [Interval program](frequency/verify.py) covers 15 frequency ranges and 10 residual ranges. [Output](frequency/verification.txt) |
| [Symmetric refinement](symmetric/symmetric.md) | [Polynomial signs](symmetric/symm.py) and [two interval exclusions](symmetric/verify403.py) raise .4025 to .403 on $60\le\ln m\le90$. [Output](symmetric/verification.txt) |
| [Conditional ratio bound](asymptotic/proof.md) | [Rational certificate](asymptotic/verify.py) checks the scalar bound, 12 directional profiles and three polynomial regions. [Output](asymptotic/verification.txt) |

Section 1 gives [a limitation of Rényi entropy](frequency/renyi-obstruction.md). At every fixed positive order other than one, independent unions can have bounded entropy while the input entropy tends to infinity, even for equal, arbitrarily small marginals. The examples are nonuniform. They leave open methods specific to a uniform law on a family.

## Size restrictions and hypotheses

Identify equal nonzero incidence columns, leaving $n$ points. In a counterexample, removing the full union and the largest member avoiding each point leaves $N=m-n-1$ rows.

- [Coordinate deletion](deletion/README.md) covers $N\le e^{105}$ and Section 6 of the weighted-pairs paper covers $9\le\ln N\le106$. Together these imply $m\ge6n+2$ for $N\le e^{106}$. The stronger $m\ge7n+2$ holds on $9\le\ln N\le40$.
- [Directional estimates](deletion/edge_entropy.md) give $\liminf m/n>12.295$ under the five-pair and two-residual-pair hypotheses of [Appendix B](asymptotic/proof.md), which gives $12.29$. Both are asymptotic.
- [The finite computations](finite/README.md) give $m\ge101$ using the twelve-point theorem. With the fourteen-point theorem, the earlier rank, prefix and compressed-order calculations give $m\ge151$ in general and $m\ge155$ for $n=15$. [Sixteen-point bound and replay](finite/universal-frontier/sixteen151/README.md) · [Exact 151-set and fourteen-point replays](finite/universal-frontier/universal151/certificates/README.md) · [All six triple counts at 153 on fifteen points](finite/fifteen/size153/README.md) The [new draft](../research/finite159/README.md) extends these bounds to 159 in general and 161 on at most 17 distinct columns. These bounds are independent of the transfer argument.

## Recursive residual entropy and compression

The [face-or-compression notes](face-compression/README.md) preserve exact projection multiplicities, give higher-dimensional face entropy credits and quantitative clone-compression criteria, and record two independently reproducible finite obstructions. The full conjecture remains open. Run the separate Python verifier as described in that guide.

The [feedback note](../research/feedback/frankl_feedback.pdf) strengthens the recurrence using larger directional edge floors and projected multiplicities. It also transfers cap bounds into intersection inequalities in every closed fiber, proves full-face collision bounds, and identifies an exact cancellation in the leading scalar estimate under shell compression. [Feedback inventory](../research/feedback/feedback_inventory.md) · [Proofs and replay](../research/feedback/README.md)

## Verification and typesetting

Run `bash entropy/check.sh` from the repository root with Python 3.10 or later, assertions enabled and a C++17 compiler with signed 128-bit integers. It checks the original certificates and the additional arithmetic, audits 19 earlier and 87 extended search records, and compiles and runs selected finite cases. For the [external price checks](transfer/README.md), append the path to the pinned compressed certificate. See [full replay instructions](finite/README.md) for the separate large searches.

For the rank paper, run `python3 entropy/finite/rank-entropy/replay.py` from the repository root. This separate command reproduces the fixed-size and interval certificates and the larger-dimension search. See the [rank paper build instructions](finite/rank-entropy/README.md#typesetting-the-archived-manuscript).

Run `python3 -B research/feedback/replay.py` from the repository root to check the strengthened degree-cap, small-member and compressed-order results together with the additional exact feedback examples. The [package guide](../research/feedback/README.md) states the earlier results used as inputs.

Build either paper in this directory with two passes of `xelatex -halt-on-error` on its LaTeX source. The weighted-pairs paper uses P052, Lato and Latin Modern Math. These are research drafts. Arithmetic certificates check the stated inequalities and finite cases. Independent review of the analytic reductions remains necessary.
