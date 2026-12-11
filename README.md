# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open in this work.** The research drafts below give necessary conditions for a counterexample and prove the conjecture for particular classes of generators. The proofs and computational certificates are available for independent review.

Let $m$ count distinct sets, including the empty set if present, and let $p$ be the largest fraction of them containing a single element. Let $n$ count distinct nonzero incidence columns. Identifying elements that always occur together preserves $m$, $p$ and union closure.

[Hexagon submissions](#hexagon-submissions) · [Sharp marked frequencies in triple systems](entropy/finite/fifteen/triples/morris_triples.pdf) · [Two entropy laws for distinct unions](generators/two-laws/frankl_two_laws.pdf) · [Weighted pairs](entropy/frankl_entropy.pdf) · [Reproduce the checks](#reproduce-the-checks)

## Hexagon submissions

Christopher D. Long submitted these four preprints under CC BY 4.0. Each submission declares primarily AI-generated text and full human understanding. The repository PDFs are available while Hexagon reviews the submissions. [Version identifiers, source hashes and submission receipts](research/hexagon-submissions.json)

| Manuscript | Repository copy | Hexagon version | Verification |
| --- | --- | --- | --- |
| A computer-assisted lower bound of 151 sets for a counterexample to Frankl's conjecture | [PDF](entropy/finite/universal-frontier/universal151/frankl151.pdf) · [TeX](entropy/finite/universal-frontier/universal151/frankl151.tex) | [2612.01184v1](https://hexagonmath.org/2612.01184v1) | [Audit and sources](entropy/finite/universal-frontier/universal151/publication-audit.md) |
| Frankl's conjecture at cube density 17/48 | [PDF](density/frankl_density.pdf) · [TeX](density/frankl_density.tex) | [2612.01185v1](https://hexagonmath.org/2612.01185v1) | [Audit and sources](density/publication-audit.md) |
| Frankl-completeness of linear set systems | [PDF](generators/completeness/linear-frankl-completeness.pdf) · [TeX](generators/completeness/linear-frankl-completeness.tex) | [2612.01186v1](https://hexagonmath.org/2612.01186v1) | [Audit and sources](generators/completeness/publication-audit.md) |
| Small members of union-closed families on fifteen points | [PDF](entropy/finite/rank-entropy/small-members.pdf) · [TeX](entropy/finite/rank-entropy/small-members.tex) | [2612.01187v1](https://hexagonmath.org/2612.01187v1) | [Audit and sources](entropy/finite/rank-entropy/publication-audit.md) |

## Restrictions on a counterexample

| Question | Bound in the drafts | Proof and verification |
| --- | --- | --- |
| How many sets? | **At least 151**, using the fourteen-element theorem and computer-verified exclusions | [Universal 151 and reproducible solver inputs](entropy/finite/universal-frontier/universal151/README.md) · [Fourteen-point proof replay](entropy/finite/fourteen/README.md) |
| How many distinct elements? | **At least 15** after identifying points that always occur together. With 151–154 sets, **at least 16** are needed. | [Fourteen-point proof and replay](entropy/finite/fourteen/README.md) · [The size bound on fifteen points](entropy/finite/fifteen/size153/README.md) |
| What frequency is guaranteed? | $p>0.450$ through $e^{15}$ sets, $p>0.403$ through $e^{90}$, $p>0.400$ through $e^{109}$ and $p>0.390$ through $10^{100}$ | [Frequency table](entropy/README.md) · [Extended cutoffs](entropy/frequency/strict_cutoffs.md) · [Second-highest frequency and cube density](entropy/frequency/runner-up.md) |
| How sparse can the family be? | $`m>5.26931742202774\ldots\,n`$ using the Bhattacharjee–Bhattacharya scalar certificate. A separate transfer argument gives $m>5.351290596n+1$ under the external estimates described below. | [Endpoint proof](sparse/Slim.md) · [Transfer assumptions](entropy/transfer/README.md) |
| How dense can it be? | $m<(17/48)2^n$ | [Density manuscript](density/frankl_density.pdf) · [Sharpness of the final scalar inequality](density/scalar-sharpness.md) |
| What happens on fifteen elements? | A separating counterexample has at least **21** members of sizes 3–5 and **31** of sizes 3–6. With the fourteen-element theorem the bounds are **30** and **55**, respectively. | [Fifteen-point results and open cases](entropy/finite/fifteen/README.md) · [Rank and entropy certificates](entropy/finite/rank-entropy/README.md) |

### Fifteen points and the number of sets

Rank, entropy and compressed column orders give **$m\ge151$ on every ground** and **$m\ge155$ on fifteen points**. These bounds use Frankl’s conjecture through fourteen points. Koňařík’s thesis states this as Theorem 2.7.1. We replayed the certificates of Asaka-Astronage’s separate proof on our workstation and audited the written reductions. The fifteen-point case remains open. [Fifteen-point size bound and replay](entropy/finite/fifteen/size153/README.md) · [Universal 151 and its computer checks](entropy/finite/universal-frontier/universal151/README.md) · [Solver exclusions and dimension coverage](entropy/finite/universal-frontier/README.md) · [Mathematical audit](entropy/finite/fourteen/audit/README.md) · [Thesis](https://hdl.handle.net/11025/57294) · [Replay, sources and assumptions](entropy/finite/fourteen/README.md)

At 149 members, distinguishing up to four four-element sets and counting their unions excluded the last antichains. In the orders with a comparable pair of columns, assigning weight two to the empty set gave one entropy test per remaining ground. Deleting a minimal member excludes 150. MOSEK reported primal infeasibility on all 103 new conic inputs. COPT agreed on 101. For both inputs on which COPT was inconclusive, MOSEK returned a primal-infeasibility status with a stall termination. Exact certificates for the full set of numerical exclusions remain open. A consequence for every counterexample is that its second-most frequent distinct column occurs in at least 75 sets. If its relative frequency is below 45%, at least 167 sets are required. [Proof, coverage and solver records](entropy/finite/universal-frontier/universal151/README.md) · [Runner-up frequency and deletion](entropy/frequency/runner-up.md)

A family is separating if its incidence columns are distinct. On fifteen points, exact rank and entropy certificates give the bounds of 21 and 31 at every family size under separation alone. The bound of 21 proves Frankl’s conjecture for separating fifteen-point families whose nonempty members all have size at least six. The remaining possibilities for the smallest nonempty member have size 3, 4 or 5. Member sizes here are measured after identifying equal columns. In the minimum-five case the family would need **249 to 5,816 members** (the exclusion at 247 uses Gurobi), including **53 to 991 five-sets**. A fifteen-point triple must have at least 32 nonempty members disjoint from it, and the initial classification gives 49 possible triple layers up to relabelling. All-sizes solver checks eliminate 29 of them. A fifteen-point counterexample would have at most five triples. [Triple configurations and solver runs](entropy/finite/fifteen/solver/README.md) [Fifteen-point bounds, checks and remaining cases](entropy/finite/fifteen/README.md)

In a counterexample with $n\ge15$, two triples meeting in one point require at least 231 members if $m$ is odd and 244 if $m$ is even. Two triples meeting in two points require at least 269 and 284 respectively. These restrictions use no smaller-ground-set theorem. [Overlap proof and checker](entropy/finite/fourteen/context/frankl_restrictions.md)

### Entropy after deleting large sets

Remove the full union and the largest member avoiding each element from a separating counterexample. Let $N=m-n-1$ be the number of remaining sets. Combining the [coordinate deletion](entropy/deletion/README.md) and [weighted pair](entropy/frankl_entropy.pdf) estimates gives

$$
N\le e^{106}\implies m\ge6n+2,\qquad
9\le\ln N\le40\implies m\ge7n+2.
$$

The [directional argument](entropy/deletion/edge_entropy.md) gives $\liminf m/n>12.295$ for sequences of separating counterexamples with $n\to\infty$ **provided** each direction has at least five pairs differing only at that coordinate, including two pairs among the remaining sets. [Section 3 of the deletion paper](entropy/deletion/frankl_general.pdf) establishes these conditions at a lexicographic minimum. The asymptotic result supplies no finite cutoff.

The change of input law uses componentwise comparisons in Astronage’s entropy certificate. Subject to those inputs, the draft obtains $p>0.3850915633$ with an additional $0.075\ln\ln m/\ln m$ when $\ln m\ge90$. The arithmetic checks cover the transfer calculations. The external comparisons and the extension to nonuniform laws require separate review. Yang and Zhang’s December 2026 preprint reports $p>0.38880$ for all family sizes. [Transfer proof](entropy/transfer/README.md) · [Astronage](https://hexagonmath.org/pdf/2612.00374v1) · [Yang and Zhang](https://hexagonmath.org/2612.01098v1)

### Recursive entropy and face-or-compression

The [directional face and compression notes](entropy/face-compression/README.md) extend residual entropy to full Boolean faces and successive projections, keeping the actual fiber multiplicities. In a family with $m$ rows and $r_i$ edges in direction $i$, the sharp counting inequality is
$
\sum_{i:r_i>0}\frac{2r_i-1}{1+\log_2 r_i}\le m-1.
$
It yields bounded-multiplicity witness directions in sparse families. Multiple witnesses force clone classes outside one joint containment event, giving [frequency-improving projection and moment criteria](entropy/face-compression/compression.md). Exact residual affine-rank deficiency also permits compression in a regular counterexample. A [conditional face-packing bound](entropy/face-compression/recursive.md) gives $\liminf m/n\ge15.139146\ldots$ for regular separating counterexample sequences with disjoint five-dimensional residual faces covering every direction. The additional packing hypotheses are essential.

The [determinant and coupling note](entropy/face-compression/other-routes.md) gives a Möbius matching bound, a regular-family obstruction to an auxiliary determinant-entropy inequality (not the main determinant target), and an entropy-profile criterion for strict self-coupling expansion. **A terminating face-or-compression theorem is still missing.** The new finite checks reproduce both obstruction examples without an optimizer.

## Unions of linear generators

Count each distinct union of generators once, including the empty union. A system is **linear** if any two distinct generators meet in at most one point. A point is **abundant** if it occurs in at least half the unions.

[Two entropy laws for distinct unions](generators/two-laws/frankl_two_laws.pdf) compares two ways of sampling a union. One selects generators independently. The other gives every distinct union equal probability. Counting which single points can be added or removed sharpens the comparison.

| Hypotheses for a linear system | Conclusion in the draft | Proof |
| --- | --- | --- |
| Every generator has at most **six points**, or every point belongs to at most **three generators** | Some point is abundant. Sizes and degrees may vary. | [Counting, §§7–8](generators/two-laws/counting/counting.md) |
| All generators have size $k$ and every point has degree $d$, with **$k\le8$ or $d\le11$** | The mean point frequency is at least $1/2$. The same holds for $(k,d)=(11,12),(12,12),(13,13)$. | [Proof guide and certificates](generators/two-laws/README.md) |

![Mean frequency at least half in regular linear systems. The chart identifies the proof chapter for each covered pair of generator size and point degree.](generators/two-laws/ranges.svg)

At $k=d=9$ the [combined argument](generators/two-laws/prediction/fiber.md) gives a mean above $0.50081$. The [chart](generators/two-laws/plot_ranges.py) shows one proof per covered pair. Gray cells lie outside these general ranges. They do not identify counterexamples.

### Individual point frequencies

Write $D$ for the maximum number of generators containing a point and $k$ for a common generator size.

The [projection argument](generators/frankl_linear_generators.pdf) gives more than half the unions at **each point of degree $D$** in these ranges. Other points may have smaller degrees.

| Maximum degree $D$ | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: |
| Sufficient uniform size $k$ | $\ge3$ | $\ge8$ | $\ge24$ | $\ge64$ |

At $D=3$ the fraction is at least $0.52182368$ for $k\ge8$ and at least $0.83591146$ for $k\ge15$. The [proof and tables](generators/README.md) include mixed generator sizes and sharper bounds in some regular cases.

If every point has the same degree, a mean above half already proves Frankl’s conclusion. In degree three the [seven-point count](generators/dualgen/cubic.md) and [entropy comparison](generators/dualgen/dual.md) give mean at least $1111/2182$ for $k\ge3$ and above $0.5297$ for $k\ge4$. In degree four the [two-law entropy argument](generators/prediction/generators.md) gives mean above $0.5315$ at $k=5$ and the [canonical representation bound](generators/two-laws/prediction/linear.md) gives mean above $0.53726$ for $k\ge6$.

![Guaranteed share of points above half in regular degree-three systems, from over 2.4% at size three to all points at size eight and above.](generators/bounds.svg)

The [chart](generators/plot_bounds.py) converts the degree-three mean bounds into lower bounds on the share of points above half through size seven. From size eight the individual estimate gives 100% directly. The [girth-14 theorem](generators/girth14/proof.md) separately gives every point frequency above $0.5182$ in regular degree three for $k\ge3$ under its incidence-girth condition.

## Generators with arbitrary intersections

The [incidence matrix bound](generators/two-laws/spectral.md) and [entropy comparison](generators/two-laws/prediction/proof.md) allow overlapping generators. The [first layers of the generator cube](generators/two-laws/layers.md) give a mean of at least half for uniform, regular systems with constant pairwise intersection size.

A [weighted criterion for Frankl-completeness](generators/two-laws/core.md) can certify an abundant point on the support of a subfamily in **every** union-closed extension. The [independent sampling obstruction](generators/two-laws/obstruction.md) shows why support and point-frequency caps alone can give too weak an entropy upper bound, even for the family generated by all triples.

The standalone Frankl-completeness draft gives a necessary and sufficient condition for linear systems, testable by a polynomial-size linear program. For linear $k$-uniform, $d$-regular systems with $k\ge2$, the exact threshold is $d\ge\lceil(2^{k-1}-1)/(k-1)\rceil$. An average degree of $(2^{k-1}-1)/(k-1)$ suffices without regularity. On at most $n\ge3$ points, the maximum size of a non-Frankl-complete linear triple system is $\lfloor4n/9\rfloor$. The separate triple-systems paper treats arbitrary intersections. [Manuscript](generators/completeness/linear-frankl-completeness.pdf) · [Examples and verifier](generators/completeness/README.md)

## Reproduce the checks

Run from the repository root with Bash, Python 3.10 or later and GCC supporting C++17 and signed 128-bit integers. Keep Python assertions enabled.

```bash
bash generators/check.sh
python3 generators/completeness/verify.py --all-pairs
bash entropy/check.sh
bash sparse/check.sh
python3 density/verify_density.py
python3 entropy/face-compression/verify.py
python3 entropy/finite/rank-entropy/replay.py
```

The [rank and entropy replay](entropy/finite/rank-entropy/README.md#reproduction) checks 189 fixed-size certificates and 24 interval certificates, then reruns the prefix search for 19 or more points. It uses the Python standard library and `g++`.

The generator checks reproduce the [two-law tables and cyclic example](generators/two-laws/replay.txt) and both charts. The short checks replay arithmetic certificates, audit archived search totals and repeat selected finite cases. See the [full finite replay](entropy/finite/README.md), [external price checks](entropy/transfer/README.md), [density enumerations](density/README.md) and [external scalar checks](sparse/endpoint/README.md) for the separate computations. The [fourteen-point replay](entropy/finite/fourteen/README.md) documents the upstream certificates, the exact checks and a smaller certificate for the four-point avoidance lemma on fourteen points.

## Further results and methods

- [Entropy and weighted pairs](entropy/README.md) includes [obstructions to fixed-order Rényi entropy growth](entropy/frequency/renyi-obstruction.md) for nonuniform laws.
- [Sparse families](sparse/README.md) includes the independent bound $3+\sqrt5$, the coupled coefficient, and the [rank correction](sparse/endpoint/README.md) of order $1/\log m$. The unbounded range of the coupled proof uses the Bhattacharjee–Bhattacharya scalar certificate.
- [Height and coordinate deletion](sparse/height.md) and the [optional mixed-integer model](sparse/milp/README.md) study additional structural restrictions. The proof checks require no commercial optimizer.
- [Density, determinants and uniform union roots](density/README.md) develops an alternative formulation via Möbius inversion.
- [Bounds above two fifths](above-two-fifths/README.md), [tensor consistency and capacity](tensor/README.md), and [inverse moments and marginal repair](inverse-moments/README.md) investigate the unrestricted frequency problem.
- [Amplification and projection](tensor/amplification/README.md) gives exact frequency formulas for substitutions, fiber products and coordinate deletions, with sufficient conditions for decreasing the maximum frequency of a hypothetical counterexample.
- [November manuscripts and certificates](november-2026/README.md) and [October sources](research/2026-10/README.md) include the earlier structural reductions, finite search, exact coupling and Bellman inequalities.
