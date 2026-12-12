# A computer-assisted lower bound of 203 sets for a counterexample to Frankl's conjecture

Christopher D. Long · 12 December 2026 · CC BY 4.0

Submitted to Hexagon · [PDF](frankl203.pdf) · [LaTeX](main.tex) · [Fixed proof and replay](https://github.com/long-mathematics/frankl-union-closed-sets/tree/b2b5080c326e7cc3aa8b2f9c0b3698e090f7db90/research/finite203) · [Previous version on Hexagon](https://hexagonmath.org/2612.01184v4)

The proof covers all families with nonempty union through **202 members**, counting the empty member if present. The unrestricted conjecture remains open. A counterexample has third-largest degree at least 101 among distinct nonzero incidence columns.

## Changes since the 179-set paper

* Section 12 uses 150 integer certificates on fifteen columns. It gives a size-independent proof that the points of a triple are isolated after compression.
* Sections 13 and 14 handle every larger ground by a quadratic change of distribution, with two subdivisions in three parameters. Triangle-free graphs bound the second moment. A triangle supplies an entropy gain.
* Section 15 gives the degree consequence and replay instructions.

The single source file builds with `latexmk -pdf -no-shell-escape main.tex`. The submitted source references the proof commit above for data and code. The computational checks rely on the written reductions and cited inputs.
