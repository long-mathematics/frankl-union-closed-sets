# Two entropy laws for distinct unions

[Manuscript · 29 pages](frankl_two_laws.pdf) · [LaTeX](frankl_two_laws.tex) · [Verification output](replay.txt) · [Generator results](../README.md)

**Research draft, 10 December 2026.** The unrestricted conjecture remains open in this work.

The [11 December refinements](refinements/README.md) extend the regular linear result to all degrees at size nine and provide additional ranges at sizes ten and eleven. The chapter descriptions and chart below refer to the original manuscript.

Let the generators be the nonempty union-irreducible members of a finite union-closed family. Include the empty union and count each distinct union once. A point is abundant if it belongs to at least half of those unions. A linear system is one in which any two distinct generators meet in at most one point.

## Results

- The entropy comparison works with arbitrary overlaps and gives sufficient conditions in terms of the incidence matrix and local incidence weights.
- A linear system has an abundant point when each generator has at most six points, or when every point is in at most three generators. Both statements allow unequal generator sizes and unequal degrees.
- For linear systems with common generator size $k$ and common point degree $d$, the arithmetic mean frequency is at least half whenever $k\le8$ or $d\le11$. Chapter V covers $k\le8$ and $d\le3$. For $k\ge9$, Chapter III covers degrees 4 through 8, degree 9 from size 10, degree 10 from size 12 and degree 11 from size 17. Chapter VI fills the remaining sizes through degree 11, and also proves the cases $(d,k)=(12,11),(12,12),(13,13)$.
- A subfamily satisfying the inequalities in Chapter VII certifies abundance in every union-closed extension. A construction shows sharpness of a minimum degree condition for the unweighted mean.
- Independent selection has a limitation even when all its output probabilities can be evaluated exactly. Chapter VIII states precisely which upper bound is involved. Counting identities specific to uniform distinct unions can give stronger upper bounds.

## Regular linear systems

![Proof chapters by generator size and point degree. Counting covers sizes through eight and degrees through three. The entropy arguments extend the degree range through eleven and cover three further pairs.](ranges.svg)

[Rebuild the chart](plot_ranges.py) from the counting theorem and the two tables of regular linear systems. Gray cells have no conclusion from the indicated ranges. The [overlap estimates](prediction/proof.md) have separate weight conditions.

## Files

| Chapter | Pages | Proof and associated checks |
| --- | --- | --- |
| I | 2–3 | [Incidence matrix and asymptotic theorem](spectral.md) |
| II | 4–7 | [Overlapping generators](prediction/proof.md), [verifier](prediction/verify.py), [scores](prediction/scores.json), [cyclic example](example.py) |
| III | 8–10 | [Linear systems](prediction/linear.md), [verifier](prediction/linear.py), [scores](prediction/linear_scores.json) |
| IV | 11–12 | [First layers and equal pair intersections](layers.md) |
| V | 13–20 | [Single changes and edge fibers](counting/counting.md), [integer and rational checks](counting/check_counts.py) |
| VI | 21–23 | [Entropy and edge fibers](prediction/fiber.md), [verifier](prediction/fiber_check.py), [scores](prediction/fiber_scores.json) |
| VII | 24–26 | [Frankl-complete subfamilies and sharpness](core.md) |
| VIII | 27–29 | [Independent-block obstruction and dependent sampling](obstruction.md) |

The self-contained LaTeX source is [frankl_two_laws.tex](frankl_two_laws.tex). Compile it with Tectonic or XeLaTeX. The Markdown notes contain the same arguments and use local notation.

## Reproduction

From the repository root, run [the complete generator checks](../check.sh) with `bash generators/check.sh`. To reproduce just the numerical results in this paper, run the following commands in this directory with Python 3.10 or later and assertions enabled. The checks use the standard library.

```sh
python3 -B check.py
python3 -B example.py
```

[check.py](check.py) replays the arithmetic certificates and compares all 43 rows of the three numerical tables against the proof notes. It also checks that the finite cases and the unbounded size ranges fit together for every degree through 11. [audit.py](audit.py) checks the obstruction constants and the layer inequality in small parameters, and exhausts the 2,479 distinct nontrivial families containing the empty set on subsets of a fixed four-point ground set. The cyclic example uses packed integer bitsets over $2^{23}$ masks. [replay.txt](replay.txt) records the output of both commands. No optimization software is needed to check the supplied scores. The checks certify arithmetic and finite cases. The mathematical reductions are given as proofs for review and have not been formalized.
