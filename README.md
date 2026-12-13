# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open.** The [203-set paper](research/finite203/manuscript/README.md) proves that every union-closed family with nonempty union and at most **202 distinct sets** has an element in at least half of them. There is no restriction on the size of the ground set.

[Read the paper](research/finite203/manuscript/frankl203.pdf) · [LaTeX source](research/finite203/manuscript/main.tex) · [Reproduce the proof](research/finite203/README.md) · [Detailed results](RESULTS.md)

## Main results

Count the empty set if present. Let $n$ count distinct nonzero incidence columns, identifying elements that occur in exactly the same members.

| Scope | Result | Details |
| --- | --- | --- |
| Any ground size | At least **203 sets** in a counterexample | [Proof and inputs](research/finite203/README.md) |
| $n\le15$ | At least 245 sets in a counterexample (separate draft) | [Fixed-ground proof and checks](research/finite203/companions/README.md) |
| Cube density | Frankl holds for $\lvert\mathcal F\rvert\ge(17/48)2^n$ | [Manuscript](density/frankl_density.pdf) |
| Bounded height | Frankl holds if every strict inclusion chain contains at most six nonempty members | [Six-level proof](research/height/frankl-height-six.tex) |
| Height seven with a triple | At most 11,017 sets and 162 distinct nonzero columns in a counterexample (draft) | [Proof and checks](research/restrictions/height_triple.md) |
| Large restrictions | A restriction retaining at least half of a counterexample has $a<(59/100)2^g$ rows for $g$ generators. A comparable pair or maximum point degree two among generators gives $a<2^{g-1}$ (drafts) | [Bounds and checks](research/restrictions/README.md) · [Antichains](research/restrictions/antichains/frankl-antichains.pdf) · [Comparable generators](research/restrictions/comparable/frankl-strict-half.pdf) · [Degree two](research/restrictions/degree-two/README.md) |
| Linear set systems | A polynomial-size linear program characterizes Frankl-completeness | [Theorem and verifier](generators/completeness/README.md) |

The finite bounds use the [fourteen-point theorem](entropy/finite/fourteen/README.md). The [verification guide](RESULTS.md#reproduce-the-checks) lists the assumptions and replay commands. The 245-set and height results are research drafts for independent review.

## Hexagon submissions

The [203-set revision](research/finite203/manuscript/README.md) has been submitted to Hexagon and is under review. [Version 4](https://hexagonmath.org/2612.01184v4) is the latest public version. [Manuscripts and versions](RESULTS.md#hexagon-submissions) · [Submission records](research/hexagon-submissions.json)

## Ongoing research

A [draft on weighted subset kernels](research/subset-kernels/) raises the proposed lower bound to **231 sets** using the corrected fifteen-column results. A [separate design argument](research/restrictions/design/) lowers the proposed height-seven caps with a triple to **9,289 sets and 137 columns**. Both drafts await independent review.

The [research log](research/ongoing.md) tracks new arguments, computational checks and open cases. The [topic index](research/ongoing.md#research-by-topic) covers height seven, maximal columns, entropy and other approaches to the full conjecture.
