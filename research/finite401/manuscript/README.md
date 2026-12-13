# A computer-assisted lower bound of 401 sets for a counterexample to Frankl's conjecture

Christopher D. Long · 13 December 2026 · CC BY 4.0 · Published on [Hexagon as 2612.01184v6](https://hexagonmath.org/2612.01184v6)

[PDF](frankl401.pdf) · [LaTeX](main.tex) · [Proof and replay](../README.md) · [Previous version on Hexagon](https://hexagonmath.org/2612.01184v5)

This revision excludes all counterexamples through 400 distinct members, counting the empty set when present. The case of 401 members and the general case of fifteen ground elements remain open.

## Changes since version 5

* The same argument now covers every ground with at least fifteen distinct nonzero columns. It uses the fourteen-point theorem and no earlier lower bound on the number of members.
* Sections 3–5 combine a quadratic tilt, a Poisson avoidance inequality and two comparisons for triples of columns. Section 6 uses five pairs in the final coordinate to improve the entropy bound.
* Sections 7–8 give the finite checks and a worked example. The third-largest degree bound rises from 101 to 200. A third-largest degree strictly below 45% requires at least 445 members.
* The companion verifier uses upper enclosures at both ends of each positive-coefficient chord. The manuscript describes how to reproduce this correction from the original GitHub snapshot. The companion already includes the correction.

Build from this directory with `latexmk -pdf -no-shell-escape main.tex`. The complete manuscript is a single LaTeX file. Follow the [replay instructions](../README.md#6-reproduction-and-scope) from the parent directory.

Run `python3 -IB review_example.py` here to check the two chord endpoints on a recorded interval and reproduce the largest correction on page 12. The full replay also checks all comparison tables.
