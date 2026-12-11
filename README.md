# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open in this work.** The research drafts below give necessary conditions for a counterexample and prove the conjecture for particular classes of generators. The proofs and computational certificates are available for independent review.

Let $m$ count distinct sets, including the empty set if present, and let $p$ be the largest fraction of them containing a single element. Let $n$ count distinct nonzero incidence columns. Identifying elements that always occur together preserves $m$, $p$ and union closure.

[Cube density at 17/48](density/frankl_density.pdf) · [Frankl-completeness of linear systems](generators/completeness/linear-frankl-completeness.pdf) · [Sharp marked frequencies in triple systems](entropy/finite/fifteen/triples/morris_triples.pdf) · [Rank counts and entropy](entropy/finite/rank-entropy/frankl_rank_entropy.pdf) · [Two entropy laws for distinct unions](generators/two-laws/frankl_two_laws.pdf) · [Weighted pairs](entropy/frankl_entropy.pdf) · [Reproduce the checks](#reproduce-the-checks)

## Restrictions on a counterexample

| Question | Bound in the drafts | Proof and verification |
| --- | --- | --- |
| How many sets? | **At least 149** using the fourteen-element theorem, or **at least 101** using the twelve-element theorem | [Universal size bound and coverage](entropy/finite/universal-frontier/README.md) · [Fourteen-point proof replay](entropy/finite/fourteen/README.md) · [Earlier bound of 101](entropy/finite/README.md) |
| What frequency is guaranteed? | $p>0.450$ through $e^{15}$ sets, $p>0.403$ through $e^{90}$, $p>0.400$ through $e^{109}$ and $p>0.390$ through $10^{100}$ | [Frequency table](entropy/README.md) · [Extended cutoffs](entropy/frequency/strict_cutoffs.md) · [Second-highest frequency and cube density](entropy/frequency/runner-up.md) |
| How sparse can the family be? | $`m>5.26931742202774\ldots\,n`$ using the Bhattacharjee–Bhattacharya scalar certificate. A separate transfer argument gives $m>5.351290596n+1$ under the external estimates described below. | [Endpoint proof](sparse/Slim.md) · [Transfer assumptions](entropy/transfer/README.md) |
| How dense can it be? | $m<(17/48)2^n$ | [Density manuscript](density/frankl_density.pdf) · [Sharpness of the final scalar inequality](density/scalar-sharpness.md) |
| What happens on fifteen elements? | A separating counterexample has **at least 21 members of sizes 3 to 5**. With the fourteen-element theorem this rises to **30**, and at least **55** members have sizes 3 to 6. | [Fifteen-point results and open cases](entropy/finite/fifteen/README.md) · [Interval certificates](entropy/finite/fifteen/ranks-through-six/README.md) |

### Fifteen points and the number of sets

Rank, entropy and compressed column orders give **$m\ge149$ in general**, **$m\ge151$ on at most sixteen points**, and **$m\ge155$ on fifteen points**. These bounds use Frankl’s conjecture through fourteen points. Koňařík’s thesis states this as Theorem 2.7.1. We replayed the certificates of Asaka-Astronage’s separate proof on our workstation, using the published twelve-point result and the written reductions. The fifteen-point case remains open. [Fifteen-point size bound and replay](entropy/finite/fifteen/size153/README.md) · [Universal 149 and its computer checks](entropy/finite/universal-frontier/universal147/higher/README.md) · [Solver exclusions and dimension coverage](entropy/finite/universal-frontier/README.md) · [Mathematical audit](entropy/finite/fourteen/audit/README.md) · [Thesis](https://hdl.handle.net/11025/57294) · [Replay, sources and assumptions](entropy/finite/fourteen/README.md)

Every counterexample with at most 150 members would require **at least 17 distinct nonzero incidence columns**. If a smallest counterexample has fewer than 151 members, its stabilized form has **no three-element sets**. At 147 members, the last three antichain orders fall to four-set counts and one- and two-coordinate entropy bounds. At 149, only 17 through 20 points remain for a normalized minimum. Any 149- or 150-member counterexample must have at least five distinct columns of degree 74. [Five-column proof and checks](entropy/finite/universal-frontier/universal147/higher/runner-up/README.md) [Complete exclusion at 147 and surviving grounds at 149](entropy/finite/universal-frontier/universal147/higher/README.md) On sixteen points, the four-set union counts and disjoint-triple restrictions exclude 143, 145 and 147 members, as well as the previously checked 149. The even sizes follow by deleting a minimal member. [Complete sixteen-point bound and replay](entropy/finite/universal-frontier/sixteen151/README.md) · [Seventeen-point verification at 141](entropy/finite/universal-frontier/sixteen151/seventeen141/README.md) · [Remaining cases for universal 151](entropy/finite/universal-frontier/README.md)

A family is separating if its incidence columns are distinct. On fifteen points, the bound of 21 small members needs only separation and applies at every family size. It proves Frankl’s conjecture for separating fifteen-point families whose nonempty members all have size at least six. The remaining possibilities for the smallest nonempty member have size 3, 4 or 5. Member sizes here are measured after identifying equal columns. In the minimum-five case the family would need **249 to 5,816 members** (the exclusion at 247 uses Gurobi), including **53 to 991 five-sets**. A fifteen-point triple must have at least 32 nonempty members disjoint from it, and the initial classification gives 49 possible triple layers up to relabelling. All-sizes solver checks eliminate 29 of them. A fifteen-point counterexample would have at most five triples. [Triple configurations and solver runs](entropy/finite/fifteen/solver/README.md) [Fifteen-point bounds, checks and remaining cases](entropy/finite/fifteen/README.md)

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

The standalone Frankl-completeness draft gives a necessary and sufficient condition for linear systems, testable by a polynomial-size linear program. For linear $k$-uniform, $d$-regular systems with $k\ge2$, the exact threshold is $d\ge\lceil(2^{k-1}-1)/(k-1)\rceil$. The draft also classifies triple systems with arbitrary intersections that fail Frankl-completeness. [Manuscript](generators/completeness/linear-frankl-completeness.pdf) · [Examples and verifier](generators/completeness/README.md)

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
