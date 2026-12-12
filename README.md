# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open.** The new computer-assisted **draft** raises the lower bound for a counterexample to **179 distinct sets**, with no restriction on the ground size. The current [Hexagon v3](https://hexagonmath.org/2612.01184v3) gives the 161-set bound.

[Read the 179-set draft](research/finite179/manuscript/frankl179.pdf) · [LaTeX source](research/finite179/manuscript/main.tex) · [Reproduce the proof](research/finite179/manuscript/README.md#checking-the-proof) · [Detailed results](RESULTS.md)

## Main results

Count the empty set if present. Let $n$ count distinct nonzero incidence columns, identifying elements that occur in exactly the same members.

| Scope | Result | Details |
| --- | --- | --- |
| Any ground size | At least 179 sets in a counterexample (draft) | [Proof and inputs](research/finite179/README.md) |
| $n\le15$ | At least 199 sets in a counterexample | [Fixed-ground proof and checks](research/fifteen199/README.md) |
| Cube density | Frankl holds for $\lvert\mathcal F\rvert\ge(17/48)2^n$ | [Manuscript](density/frankl_density.pdf) |
| Bounded height | Frankl holds if every strict inclusion chain contains at most six nonempty members | [Six-level proof](research/height/frankl-height-six.tex) |
| Height seven with a triple | At most 11,017 sets and 162 distinct nonzero columns in a counterexample (draft) | [Proof and checks](research/restrictions/height_triple.md) |
| Large restrictions | A restriction retaining at least half of a counterexample has $a<(59/100)2^g$ rows for $g$ generators. A comparable pair or maximum point degree two among generators gives $a<2^{g-1}$ (drafts) | [Bounds and checks](research/restrictions/README.md) · [Antichains](research/restrictions/antichains/frankl-antichains.pdf) · [Comparable generators](research/restrictions/comparable/frankl-strict-half.pdf) · [Degree two](research/restrictions/degree-two/README.md) |
| Linear set systems | A polynomial-size linear program characterizes Frankl-completeness | [Theorem and verifier](generators/completeness/README.md) |

The finite bounds use the [fourteen-point theorem](entropy/finite/fourteen/README.md). The [verification guide](RESULTS.md#reproduce-the-checks) lists the assumptions and replay commands. The 199-set and height results are research drafts for independent review.

## Hexagon submissions

The [161-set paper](research/finite161/manuscript/README.md) is current as [Hexagon v3](https://hexagonmath.org/2612.01184v3). The [179-set revision](research/finite179/manuscript/README.md) is a draft. [Manuscripts and versions](RESULTS.md#hexagon-submissions) · [Submission records](research/hexagon-submissions.json)

## Ongoing research

The [research log](research/ongoing.md) tracks new arguments, computational checks and open cases. The [topic index](research/ongoing.md#research-by-topic) covers height seven, maximal columns, entropy and other approaches to the full conjecture.
