# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open.** Our [521-set manuscript](research/finite521/manuscript/README.md) gives a computer-assisted proof through **520 distinct sets** on any finite ground. A counterexample must have at least **521 sets** and at least three distinct incidence columns of degree 260 or more. The proof and computation await independent review. The fifteen-point case remains open.

[521-set proof and verification guide](research/finite521/README.md) · [521-set paper (PDF)](research/finite521/manuscript/frankl521.pdf) · [LaTeX](research/finite521/manuscript/main.tex) · [Submission record](research/hexagon-submissions.json) · [Detailed results](RESULTS.md)

**Guaranteed frequency at every size.** Every finite union-closed family with nonempty union has an element in strictly more than **0.40168055558** of its members. The published proof combines coupled resampling with an entropy inequality for consecutive coordinates. A later [fixed-parent resampling draft](research/frequency/resampling/mixture/anchor/) raises the bound to **0.40177235379** and awaits independent review.

[Frequency paper on Hexagon](https://hexagonmath.org/2612.01607v1) · [PDF](research/frequency/resampling/mixture/ordered/manuscript/frankl-frequency.pdf) · [LaTeX](research/frequency/resampling/mixture/ordered/manuscript/main.tex) · [Certificate and replay instructions](research/frequency/resampling/mixture/ordered/README.md)

## Equality at one half

[Frankl’s conjecture and the equality case](research/equality/) answers [Bouchard’s converse question](https://gradmath.org/wp-content/uploads/2024/09/GJM2024-Bouchard.pdf#page=9). For separating families, each of the following statements is equivalent to Frankl’s open conjecture.

- A family with maximum frequency exactly one half must be a power set.
- Every family other than a power set has maximum frequency strictly above one half.

## Frankl-complete uniform families

[The general twelve-step recurrence](research/fc-general/) extends the ten-set result to every fixed $k\ge10$. Three ordered blocks contribute their usual counts and a further $\binom{t}{k-10}$ completions of a ten-point trace. Twelve is the least eventual polynomial step. [Paper](research/fc-general/main.pdf) · [Exact checks](research/fc-general/anc/) · [Replay](research/fc-general/replay.txt)

[Four-step recurrences in uniformities five through nine](research/fc-five-nine/) proves that the residual after subtraction of $Q_k$ has least eventual period four. The stability theorem gives a unique first block even with a growing deficit. [Paper](research/fc-five-nine/main.pdf) · [Exact checks](research/fc-five-nine/anc/) · [Replay](research/fc-five-nine/replay.txt)

[A twelve-step recurrence for ten-sets](research/fc-ten/) proves that the least positive step giving an eventual polynomial increment of $F_{10}$ is twelve. Three ordered four-point blocks permit exactly one extra ten-set in the extremal increment. [Paper](research/fc-ten/main.pdf) · [Exact checks](research/fc-ten/anc/) · [Replay](research/fc-ten/replay.txt)

[Triple systems and sharp marked frequencies](research/triple-systems/) classifies the 17 minimal systems that force an abundant point on their support. Every nonempty system avoiding all 17 has components of seven possible types. The paper gives their exact frequency infima and proves Morris’s weight test for triple-generated families.

[Sharp leading constants for Frankl-complete uniform families](research/fc-leading/fc-leading.pdf) gives a computer-assisted proof that for every fixed $k\ge4$,
$
\mathrm{FC}(k,n)=\tfrac12\binom{n}{k-2}+O_k(n^{k-2-\delta_k})
$
for an explicit $\delta_k>0$. In particular $\mathrm{FC}(5,n)=n^3/12+O(n^{59/20})$. Here $n$ counts ambient points. For fixed $k\ge5$ this answers [Liu's limit question](https://hexagonmath.org/pdf/2612.04284v2#page=22) with $1/(2(k-2)!)$ after division by $n^{k-2}$. [Source, certificates and audit](research/fc-leading/README.md) · [Four-set estimates](research/four-sets/README.md)

## Main results

Count the empty set if present. Let $n$ count distinct nonzero incidence columns, identifying elements that occur in exactly the same members.

| Scope | Result | Details |
| --- | --- | --- |
| All family sizes | Maximum frequency above **0.40168055558** (published) and **0.40177235379** (draft) | [Paper](https://hexagonmath.org/2612.01607v1) · [Replay log](research/frequency/resampling/mixture/ordered/verified.txt) · [Later draft](research/frequency/resampling/mixture/anchor/) |
| Any ground size | At least **521 sets** in a counterexample | [Proof and inputs](research/finite521/README.md) · [Replay log](research/finite521/replay.txt) |
| $n\ge25$ | At least **601 sets** in a counterexample (draft) | [Proof for larger grounds](research/finite511/columns/25/README.md) |
| $n\le14$ | No counterexample at any size | [Fourteen-point theorem and audit](entropy/finite/fourteen/README.md) |
| Cube density | Frankl holds for $\lvert\mathcal F\rvert\ge(17/48)2^n$ | [Manuscript](density/frankl_density.pdf) |
| Bounded height | Frankl holds if every strict inclusion chain contains at most six nonempty members | [Six-level proof](research/height/frankl-height-six.tex) |
| Height seven with a triple | At most 11,017 sets and 162 distinct nonzero columns in a counterexample (draft) | [Proof and checks](research/restrictions/height_triple.md) |
| Large restrictions | A restriction retaining at least half of a counterexample has $a<(59/100)2^g$ rows for $g$ generators. A comparable pair or maximum point degree two among generators gives $a<2^{g-1}$ (drafts) | [Bounds and checks](research/restrictions/README.md) · [Antichains](research/restrictions/antichains/frankl-antichains.pdf) · [Comparable generators](research/restrictions/comparable/frankl-strict-half.pdf) · [Degree two](research/restrictions/degree-two/README.md) |
| Linear set systems | A polynomial-size linear program characterizes Frankl-completeness | [Theorem and verifier](generators/completeness/README.md) |

The finite bounds use the [fourteen-point theorem](entropy/finite/fourteen/README.md). The [verification guide](RESULTS.md#reproduce-the-checks) lists the assumptions and replay commands. The [earlier 245-set calculation on fifteen columns](research/finite203/companions/README.md) and the height results are separate research drafts.

## Hexagon submissions

- A twelve-step recurrence for Frankl-complete thresholds in uniformities ten and above · [2701.01644v2](https://hexagonmath.org/abs/2701.01644v2) · [Local copy](research/fc-general/main.pdf)
- Four-step recurrences for Frankl-complete thresholds in uniformities five through nine · [2701.01649v1](https://hexagonmath.org/abs/2701.01649)
- A twelve-step recurrence for the Frankl-complete threshold for ten-sets · [2701.01644v1](https://hexagonmath.org/abs/2701.01644v1)
- Frankl's conjecture and the equality case for union-closed families · [2612.06645v1](https://hexagonmath.org/2612.06645v1)
- Frankl-complete triple systems and sharp marked frequencies · [2612.06648v1](https://hexagonmath.org/2612.06648v1)
- Sharp leading constants for Frankl-complete uniform families · [2612.04927v1](https://hexagonmath.org/2612.04927v1)

The [521-set revision (2612.01184v8)](https://hexagonmath.org/2612.01184v8) excludes counterexamples through 520 sets. The [frequency paper (2612.01607v1)](https://hexagonmath.org/2612.01607v1) gives a bound for families of every size. The [401-set revision (2612.01184v6)](https://hexagonmath.org/2612.01184v6) proves the half-frequency conjecture through 400 sets.

[Frequency source and verifier](https://github.com/long-mathematics/frankl-union-closed-sets/tree/f6550b7562f88a82d82a75d2c95eeb7554722d34/research/frequency/resampling/mixture/ordered) · [401-set source and verifier](https://github.com/long-mathematics/frankl-union-closed-sets/tree/d5006ac89f40f9270c7c3c9791bfb92a69d748a6/research/finite401) · [Manuscripts and versions](RESULTS.md#hexagon-submissions) · [Submission records](research/hexagon-submissions.json)

## Ongoing research

The [research log](research/ongoing.md) tracks new arguments, computational checks and open cases. The [topic index](research/ongoing.md#research-by-topic) covers height seven, maximal columns, entropy and other approaches to the full conjecture.
