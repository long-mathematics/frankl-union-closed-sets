# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open.** The 161-set manuscript gives a computer-assisted proof that a counterexample requires **at least 161 distinct sets**, with no bound on the ground size.

[Read the manuscript](research/finite161/manuscript/frankl161.pdf) · [LaTeX source](research/finite161/manuscript/main.tex) · [Reproduce the proof](research/finite161/manuscript/README.md#checking-the-proof) · [Detailed results](RESULTS.md)

## Main results

Count the empty set if present. Let $n$ count distinct nonzero incidence columns, identifying elements that occur in exactly the same members.

| Scope | Result | Details |
| --- | --- | --- |
| Any ground size | At least 161 sets in a counterexample | [Proof and inputs](research/finite161/README.md) |
| $n\le15$ | At least 199 sets in a counterexample | [Fixed-ground proof and checks](research/fifteen199/README.md) |
| Cube density | Frankl holds for $\lvert\mathcal F\rvert\ge(17/48)2^n$ | [Manuscript](density/frankl_density.pdf) |
| Bounded height | Frankl holds if every strict inclusion chain contains at most six nonempty members | [Six-level proof](research/height/frankl-height-six.tex) |
| Linear set systems | A polynomial-size linear program characterizes Frankl-completeness | [Theorem and verifier](generators/completeness/README.md) |

The finite bounds use the [fourteen-point theorem](entropy/finite/fourteen/README.md). The [verification guide](RESULTS.md#reproduce-the-checks) lists the assumptions and replay commands. The 199-set and height results are research drafts for independent review.

## Hexagon submissions

The 161-set manuscript revises the 151-set preprint. [Manuscripts and versions](RESULTS.md#hexagon-submissions) · [Submission records](research/hexagon-submissions.json)

## Ongoing research

The [research log](research/ongoing.md) tracks new arguments, computational checks and open cases. The [topic index](research/ongoing.md#research-by-topic) covers height seven, maximal columns, entropy and other approaches to the full conjecture.
