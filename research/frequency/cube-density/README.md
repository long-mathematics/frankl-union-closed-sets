# Frankl's conjecture at cube density 8/25

[Manuscript](main.pdf) · [LaTeX](main.tex) · [Source bundle](source.zip) · [Exact checker](check.py) · [Expected output](checked.txt)

Research draft for independent review, 26 December 2026.

Let $\mathcal F$ be a finite union-closed family with a nonempty union of size $n$. If $25|\mathcal F|\ge8\cdot 2^n$, then some point belongs to **strictly more than half** its members, with two exceptions. These are the whole cube and the family of all subsets satisfying $x_i=x_j$ for one fixed pair of distinct coordinates. In either exception every point occurs exactly half the time.

This improves the [17/48 density result](https://hexagonmath.org/pdf/2612.01185v1) and resolves the [one-third case](../../../density/one-third/) without assuming the proposed [Boolean isoperimetric inequality](../../../density/b-correction/). The unrestricted conjecture remains open.

## Method

In the interval from 8/25 to 1/2, Karpas's shadow bound limits the Fourier mass of degree three and above. For each pair, the variance of the second difference controls the quadratic coefficient. To treat the largest coefficients we bound the overlap of two sections using their first Fourier levels and apply a relative rising map to their projection. On a triple the eight section densities constrain all three pair coefficients at once. Summing these triangle inequalities over each Fourier support deals with multiplicities through degree six. Elementary estimates cover all larger supports.

## Replay

From the unpacked source bundle, run

```sh
python3 -IBS check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The Python checker uses integers and rational numbers. The pair calculation covers six real variables and the triangle calculation covers eight. The interval proof is valid in all dimensions. All 473,305 pair boxes and 1,603,095 triangle boxes in the two subdivision trees were processed, with no unresolved leaves. A separate development implementation in C++ with a different profile grid and branching order also passed. The Python checker is the reference implementation. No external solver, data files or network access are needed.

## Counterexample test

For a hypothetical strict counterexample of size $m$ on $n$ points with maximum degree $d$, **$25(m-d)<4\cdot 2^n$** is necessary. Add $m-2d$ missing sets in reverse inclusion order. This preserves union closure and keeps each degree at most half the new size. At least one degree stays below half, since the top set was already present. There are enough missing sets since $m-d\le 2^{n-1}$ counts the rows omitting a point of degree $d$. Apply the theorem to the augmented family.

The same test applies to any nonempty-ground union-closed section or projection for which all degrees would have to be strictly below half. A majority found in one isolated section need not persist in the original family.
