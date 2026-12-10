# Entropy and weighted pairs in union-closed families

[Manuscript](frankl_entropy.pdf) · [LaTeX source](frankl_entropy.tex) · [Finite search](finite/README.md) · [Short checks](check.sh)

For a finite union-closed family with nonempty union, let $m$ count distinct members and $p_*$ denote the maximum element frequency as a fraction of $m$. The empty set counts if present. The size cutoffs below use natural logarithms. There is no restriction on the size of the ground set.

## Strict frequency guarantees

Read each half of the table independently. Each row applies to every smaller family.

| $\ln m\le$ | Includes $m\le$ | $p_*>$ | $\ln m\le$ | Includes $m\le$ | $p_*>$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | $10^4$ | .455 | 90 | $10^{39}$ | .403 |
| 13 | $10^5$ | .450 | 106 | $10^{46}$ | .400 |
| 15 | $10^6$ | .445 | 155 | $10^{67}$ | .395 |
| 22 | $10^9$ | .435 | 231 | $10^{100}$ | .390 |
| 32 | $10^{13}$ | .425 | 300 | $10^{130}$ | .389 |
| 45 | $10^{19}$ | .416 | 470 | $10^{204}$ | .387 |
| 60 | $10^{26}$ | .410 | 692 | $10^{300}$ | .3855 |

Sections 2–8 combine the [Chase–Lovett scalar inequality](https://arxiv.org/abs/2211.11689) with a change of measure on both inputs and outputs. For a weighted incidence score $S$, take input probabilities proportional to $e^{-LS}$ and compare the union law with weights $e^{Ax-Bx^2}$, where $x$ is the score centered at its tilted mean. The least joint occurrence probability enters both the two-coordinate entropy gain and the bound on the second moment.

| Argument | What the verifier checks |
| --- | --- |
| [Weighted triangle inequality](frequency/triangle.md) | [Interval program](frequency/verify.py) covers 15 frequency ranges and 10 residual ranges. [Output](frequency/verification.txt) |
| [Symmetric refinement](symmetric/symmetric.md) | [Polynomial signs](symmetric/symm.py) and [two interval exclusions](symmetric/verify403.py) raise .4025 to .403 on $60\le\ln m\le90$. [Output](symmetric/verification.txt) |
| [Conditional ratio bound](asymptotic/proof.md) | [Rational certificate](asymptotic/verify.py) checks the scalar bound, 12 directional profiles and three polynomial regions. [Output](asymptotic/verification.txt) |

Section 1 gives [a limitation of Rényi entropy](frequency/renyi-obstruction.md). At every fixed positive order other than one, independent unions can have bounded entropy while the input entropy tends to infinity, even for equal, arbitrarily small marginals. The examples are nonuniform. They leave open methods specific to a uniform law on a family.

## Size restrictions and hypotheses

Identify equal nonzero incidence columns, leaving $n$ points. In a counterexample, removing the full union and the largest member avoiding each point leaves $N=m-n-1$ rows.

- Section 6 gives $m\ge7n+2$ when $9\le\ln N\le40$ and $m\ge6n+2$ when $9\le\ln N\le106$. Both ranges have a lower cutoff. See [the sparse-family results](../sparse/README.md) for linear estimates without these cutoffs.
- Appendix B proves $\liminf m/n>12.29$ subject to the two edge hypotheses stated in [the proof](asymptotic/proof.md). It concerns a sequence with $n\to\infty$ and gives no effective threshold.
- Appendix C gives [97 or 113 members](finite/README.md), depending on the external ground-set theorem. The integer search requires neither the asymptotic argument nor an optimization solver.

## Verification and typesetting

From the repository root run `bash entropy/check.sh`. The script compares all Python arithmetic outputs with the stored records, checks the 19 finite receipts and runs both C++ verifiers for $16\le n\le18$ at their respective endpoints under the undefined-behavior sanitizer. Use Python 3.10 or later with assertions enabled and GCC with C++17 support. See [full replay](finite/README.md) to repeat all exclusions.

Build the paper in this directory with two passes of `xelatex -halt-on-error frankl_entropy.tex`. The source uses P052, Lato and Latin Modern Math. The numerical checks use only the Python standard library and the indicated C++ compiler. They certify the finite inequalities in the proofs. The analytic arguments remain subject to independent mathematical review.
