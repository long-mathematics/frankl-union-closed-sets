# A computer-assisted lower bound of 179 sets for a counterexample to Frankl's conjecture

**[Hexagon v4](https://hexagonmath.org/2612.01184v4)** · [PDF](frankl179.pdf) · [LaTeX](main.tex) · [Verification materials](../README.md)

Christopher D. Long · 12 December 2026 · CC BY 4.0

The [203-set revision](../../finite203/manuscript/README.md) supersedes this version. Version 4 extends the proof to all families of at most 178 distinct finite sets with nonempty union. Count the empty set if present. A counterexample would have at least three distinct incidence columns of degree at least 89. If the third-largest degree is strictly below 45% of the family size, at least 198 sets are necessary.

## Changes since v3

* Sections 8–9 explain the marked-output correction, crossed splits, and how small entropy gains constrain the columns and rows.
* Section 10 counts all ordered pairs below each large member. Section 11 combines the resulting bounds with the exact case checks. Of the 1,201 certificates retained for the nine new odd sizes, 42 replace cases from intermediate drafts.
* Section 12 gives the degree consequence and the replay instructions. The unrestricted conjecture remains open.

## Checking the proof

Start with the [v3 inputs and replays](../../finite161/manuscript/README.md#checking-the-proof). Then follow the [fixed verification guide](https://github.com/long-mathematics/frankl-union-closed-sets/tree/6b2d709ab3887e37fc1828eb62df05be0e6f33dc/research/finite179) including the [marked-output correction](../notes/MARKED-OUTPUTS.md). These are computer-assisted results under the mathematical inputs stated in the paper.

The source is a single TeX file. Run `latexmk -pdf -no-shell-escape main.tex` in this directory to build the paper.
