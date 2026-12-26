# A computer-assisted lower bound of 521 sets for a counterexample to Frankl's conjecture

Christopher D. Long · 16 December 2026 · CC BY 4.0

[PDF](frankl521.pdf) · [LaTeX](main.tex) · [Verification package](../README.md) · [Hexagon 2612.01184v8](https://hexagonmath.org/2612.01184v8) · [401-set version](https://hexagonmath.org/2612.01184v6)

The paper excludes counterexamples through 520 distinct members, counting the empty set when present. Any counterexample has at least three distinct incidence columns of degree at least 260. The argument and computation await independent review. Size 521 and the general fifteen-point case remain open.

## Changes since version 6

* Section 2 derives the order of the five lower endpoints when a direction has exactly five complete edges.
* Sections 4 and 5 introduce the avoidance moment estimate, the signed comparison on triples and a Gram matrix correction.
* Section 6 selects four light points, orders them backwards by conditional entropy and counts complete edges using the joint entropy of the final bits.
* Sections 7 and 8 describe one parameter tree covering all required odd sizes. The [pinned verifier](https://github.com/long-mathematics/frankl-union-closed-sets/tree/18258f3fbf294ec1a6cb84071dc7559620c16998/research/finite521) runs without the earlier size calculations. The fourteen-point result is a separate input.

## Build and verify

Run `latexmk -pdf -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex` from this directory. The entire source is in one file. See the [replay instructions](../README.md#replay) for the comparisons, size tree and supplementary diagnostics.

The text was primarily AI-generated using OpenAI Codex. The paper includes the disclosure.
