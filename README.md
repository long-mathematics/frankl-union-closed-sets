# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open.** A new [computer-assisted draft](research/finite401/README.md) gives a lower bound of **401 distinct sets** for a counterexample on any finite ground. It covers families through 400 sets. The [full replay](research/finite401/replay.txt) passed. The proof and its computational checks need independent review.

[401-set proof and replay instructions](research/finite401/README.md) · [Submitted 203-set paper](research/finite203/manuscript/frankl203.pdf) · [LaTeX source](research/finite203/manuscript/main.tex) · [Detailed results](RESULTS.md)

## Main results

Count the empty set if present. Let $n$ count distinct nonzero incidence columns, identifying elements that occur in exactly the same members.

| Scope | Result | Details |
| --- | --- | --- |
| Any ground size | At least **401 sets** in a counterexample (draft) | [Proof and inputs](research/finite401/README.md) · [Replay log](research/finite401/replay.txt) |
| $n\le14$ | No counterexample at any size | [Fourteen-point theorem and audit](entropy/finite/fourteen/README.md) |
| Cube density | Frankl holds for $\lvert\mathcal F\rvert\ge(17/48)2^n$ | [Manuscript](density/frankl_density.pdf) |
| Bounded height | Frankl holds if every strict inclusion chain contains at most six nonempty members | [Six-level proof](research/height/frankl-height-six.tex) |
| Height seven with a triple | At most 11,017 sets and 162 distinct nonzero columns in a counterexample (draft) | [Proof and checks](research/restrictions/height_triple.md) |
| Large restrictions | A restriction retaining at least half of a counterexample has $a<(59/100)2^g$ rows for $g$ generators. A comparable pair or maximum point degree two among generators gives $a<2^{g-1}$ (drafts) | [Bounds and checks](research/restrictions/README.md) · [Antichains](research/restrictions/antichains/frankl-antichains.pdf) · [Comparable generators](research/restrictions/comparable/frankl-strict-half.pdf) · [Degree two](research/restrictions/degree-two/README.md) |
| Linear set systems | A polynomial-size linear program characterizes Frankl-completeness | [Theorem and verifier](generators/completeness/README.md) |

The finite bounds use the [fourteen-point theorem](entropy/finite/fourteen/README.md). The [verification guide](RESULTS.md#reproduce-the-checks) lists the assumptions and replay commands. The [earlier 245-set calculation on fifteen columns](research/finite203/companions/README.md) and the height results are separate research drafts.

## Hexagon submissions

The [203-set revision](research/finite203/manuscript/README.md) has been submitted to Hexagon and is under review. [Version 4](https://hexagonmath.org/2612.01184v4) is the latest public version. [Manuscripts and versions](RESULTS.md#hexagon-submissions) · [Submission records](research/hexagon-submissions.json)

## Ongoing research

The [research log](research/ongoing.md) tracks new arguments, computational checks and open cases. The [topic index](research/ongoing.md#research-by-topic) covers height seven, maximal columns, entropy and other approaches to the full conjecture.
