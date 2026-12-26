# Frankl's conjecture and the equality case for union-closed families

Christopher D. Long, 23 December 2026. Hexagon [2612.06645v1](https://hexagonmath.org/2612.06645v1) · [PDF](main.pdf) · [LaTeX](main.tex) · [Source ZIP](source.zip) · [Submission record](../hexagon-submissions.json)

For finite union-closed families of distinct finite sets with nonempty union, write $b$ for the largest fraction of sets containing any one point. A separating family has distinct incidence columns. The following universal statements are equivalent.

1. Every family has $b\ge 1/2$.
2. Every separating family other than a power set has $b>1/2$.
3. Every separating family with $b=1/2$ is a power set.

The first statement is Frankl's open conjecture. The equivalence leaves its truth open. Separation in the other statements is necessary, as witnessed by the family consisting of the empty set and a two-point set.

## What was asked and what is proved

[Bouchard, pp. 58–59](https://gradmath.org/wp-content/uploads/2024/09/GJM2024-Bouchard.pdf#page=8) stated the last two assertions as Conjectures 4.1 and 4.2, proved the third implies the first in Theorem 4.4 and asked whether the converse holds. [Carvalho and Machiavelo, Section 5](https://arxiv.org/pdf/2408.11213v1#page=21) also relate the two power-set formulations. Here the implication from the first to the second answers Bouchard's question.

The [13 December argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/3b3eda69da0d6e00e488e736c6cec16b176d25fd/tensor/amplification/descent/README.md) uses products of fibres. The paper gives a finite sampling proof. Under Frankl's conjecture, a family with maximum at half cannot have a point below half or a pair with negative covariance. Applying this to the rows omitting each point gives pairwise independence and a separating family on one fewer point. Induction gives a power set. The construction increases the ground size, so the hypothesis must range over all finite grounds.

The additional equivalence for families with **every** frequency exactly half uses [Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00255v1#page=2) in the reverse direction. The main theorem is independent of that result.

## Checking the argument

Build with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`. The proof is mathematical. The [original checks](../../tensor/amplification/descent/) test examples and identities. They do not certify the theorem. The paper includes attribution and an AI disclosure.
