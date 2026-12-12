# A computer-assisted lower bound of 161 sets for a counterexample to Frankl's conjecture

**Published on [Hexagon v3](https://hexagonmath.org/2612.01184v3)** · [PDF](frankl161.pdf) · [TeX](main.tex)

Christopher D. Long · December 2026 · CC BY 4.0

This paper supersedes [v2](https://hexagonmath.org/2612.01184v2). The [179-set manuscript](../../finite179/manuscript/README.md) appeared as v4, followed by the [203-set revision](../../finite203/manuscript/README.md).

Every finite union-closed family with nonempty union and at most 160 distinct sets has an element in at least half its members. The count includes the empty set when present. A counterexample must have at least three distinct incidence columns of degree at least 80.

Sections 2–4 describe the argument through 150 members. Sections 5–7 add 222 exact certificates on 15–22 columns and the large-ground search. At 159 members the first 54 certificates leave 17 choices of ground size, triple count and order type. The final 36 certificates cover those choices. Section 8 gives the degree consequence and reproduction instructions.

## Checking the proof

Use the [fixed verification snapshot](https://github.com/long-mathematics/frankl-union-closed-sets/tree/aaba9bd644828acdf3fc2b774d43732d1d921a59). These are computer-assisted results under the cited mathematical inputs. The written reductions between set families and the checked inequalities are part of the proof.

1. Run the [fourteen-point and 151-set replays](../../../entropy/finite/universal-frontier/universal151/certificates/README.md).
2. Check [overlapping triples](../../../entropy/finite/fourteen/context/README.md) with `python3 -IB overlap.py`.
3. Run the [first extension](../../finite159/README.md#replay) and the [final cases](../README.md#4-coverage-and-replay), keeping their directories adjacent. The [first log](../../finite159/logs/extension.txt) and [second log](../replay.txt) give the integer contradictions.

Build the manuscript with `latexmk -pdf -no-shell-escape main.tex`. The submission source consists of this single TeX file. The manuscript links to the archived certificates.
