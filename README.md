# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open.** The [161-set revision](research/finite161/manuscript/frankl161.pdf) shows that a counterexample needs **at least 161 distinct sets**, with no restriction on the ground size. On at most 15 distinct nonzero incidence columns the [fixed-ground calculation](research/fifteen199/README.md) raises the minimum to **199 sets**. The exact checks passed under the stated mathematical inputs.

[TeX](research/finite161/manuscript/main.tex) · [Proof and replay](research/finite161/manuscript/README.md#checking-the-proof) · [Ongoing research](research/ongoing.md)

Let $m$ count distinct sets, including the empty set if present, and let $p$ be the largest fraction of them containing a single element. Let $n$ count distinct nonzero incidence columns. Identifying elements that always occur together preserves $m$, $p$ and union closure.

[Hexagon submissions](#hexagon-submissions) · [Feedback between frequency, entropy and incidence](#feedback-between-frequency-entropy-and-incidence) · [Bounded height](#bounded-height) · [Frankl-completeness](#frankl-completeness) · [Sharp marked frequencies in triple systems](entropy/finite/fifteen/triples/morris_triples.pdf) · [Two entropy laws for distinct unions](generators/two-laws/frankl_two_laws.pdf) · [Weighted pairs](entropy/frankl_entropy.pdf) · [Reproduce the checks](#reproduce-the-checks)

## Hexagon submissions

Christopher D. Long submitted these four preprints under CC BY 4.0. Each submission declares primarily AI-generated text and full human understanding. The [161-set revision](research/finite161/manuscript/) was submitted on 11 December 2026 as version 3 of the 151-set paper. The last published version at submission was [2612.01184v2](https://hexagonmath.org/2612.01184v2). See the [current public version](https://hexagonmath.org/2612.01184) for publication updates. [Version identifiers, source hashes and submission receipts](research/hexagon-submissions.json)

| Manuscript | Manuscript files | Hexagon version | Verification |
| --- | --- | --- | --- |
| A computer-assisted lower bound of 161 sets for a counterexample to Frankl's conjecture | [PDF](research/finite161/manuscript/frankl161.pdf) · [TeX](research/finite161/manuscript/main.tex) | v3 submitted · [Public record](https://hexagonmath.org/2612.01184) | [Four replay stages](research/finite161/manuscript/README.md#checking-the-proof) |
| A computer-assisted lower bound of 151 sets for a counterexample to Frankl's conjecture | [PDF](https://hexagonmath.org/pdf/2612.01184v2) · [TeX](https://hexagonmath.org/api/v1/works/2612.01184v2/source?path=main.tex) | [2612.01184v2](https://hexagonmath.org/2612.01184v2) | [Exact certificates and replay](entropy/finite/universal-frontier/universal151/certificates/README.md) |
| Frankl's conjecture at cube density 17/48 | [PDF](density/frankl_density.pdf) · [TeX](density/frankl_density.tex) | [2612.01185v1](https://hexagonmath.org/2612.01185v1) | [Audit and sources](density/publication-audit.md) |
| Frankl-completeness of linear set systems | [PDF](generators/completeness/linear-frankl-completeness.pdf) · [TeX](generators/completeness/linear-frankl-completeness.tex) | [2612.01186v1](https://hexagonmath.org/2612.01186v1) | [Audit and sources](generators/completeness/publication-audit.md) |
| Small members of union-closed families on fifteen points | [PDF](entropy/finite/rank-entropy/small-members.pdf) · [TeX](entropy/finite/rank-entropy/small-members.tex) | [2612.01187v1](https://hexagonmath.org/2612.01187v1) | [Audit and sources](entropy/finite/rank-entropy/publication-audit.md) |

## Attempts at the full conjecture

The [eight-block proof](research/full-conjecture/union-products/eight-blocks.md) shows that a counterexample must have **at least nine distinct maximal incidence columns**. A column is maximal if the rows containing its point form no proper subset of another column. The proof allows arbitrarily many other columns. With [exactly nine maximal columns](research/full-conjecture/union-products/nine-blocks.md), a counterexample would need a row meeting precisely three of them.

The [two-family reduction](research/full-conjecture/union-products/equivalence.md) gives three equivalent formulations of Frankl's conjecture, including a linear program using the projection sizes and point frequencies of one family. The [pivotal-generator bound](research/full-conjecture/union-products/pivotal.md) counts choices that can change the union, and the [two-chain proof](research/full-conjecture/union-products/two-chains.md) covers arbitrary mixtures of chains and families whose generators have private points. The unrestricted inequalities remain open.

For each point of a counterexample, the generators avoiding that point must have [a component with at least six generators spanning at least seven points](research/full-conjecture/union-products/overlap.md). Generators are joined when they intersect. In this component at least a quarter of the generator selections repeat unions.

The new [five-generator proof](research/full-conjecture/five/) covers any number of triples and at most **five further sets of arbitrary size**. When there is a designated triple, an abundant point lies on the designated triples. With three or more triples, even arbitrarily many further generators are allowed if their traces on the triple support can all be generated by five masks. The six-generator extension remains open. [Earlier capacity argument](research/potential-capacity/polynomial/) · [Other approaches](research/full-conjecture/)

The [height bound](research/full-conjecture/entropy-cubes/adaptive.md) gives an explicit upper limit at **every fixed height**. At height seven a counterexample would have fewer than $2^{360}$ nonempty members. In a smallest counterexample with exactly three points of maximum degree, erasing them must leave [at least 32 missing traces](research/full-conjecture/deletion-transport/replacements.md) over nonempty projected sets.

The proposed first-level Fourier correction to Ellis–Leader holds for **every subset of the seven-cube**, with strict inequality below half density when the singleton correction is positive. It also holds on the eight-cube whenever that correction is positive, and for all functions of at most six independent binary linear forms in any dimension. [Seven-cube proof and higher-dimensional bounds](density/b-correction/seven/) For an unrestricted proof, deleting the empty member would give the strictness needed for Frankl at density one third. The established general threshold is 17/48. [Exact enumeration, structural cases and the one-third reduction](density/b-correction/) · [Rooted-shadow constraints below one third](density/b-correction/shadow/)

At cube density **at least one third**, Frankl’s conjecture holds if any two incidence columns are comparable, or if every ground-point orbit under the automorphism group has size at least 12. A counterexample in the remaining density interval must contain every co-singleton and have more than $2^n/384$ members containing $j$ and omitting $i$ for each ordered pair $i\ne j$. For point-transitive families the threshold is at most **19/60**, using the fourteen-point theorem. [Proofs, checks and consequences for counterexample searches](density/one-third/)

A separate trace argument classifies the sizes of two disjoint members that force an abundant point on their union if every generator partially meeting either also meets the other. The projection and entropy arguments give restrictions for arbitrary families, with explicit examples showing where the proposed proof steps fail. [Two-member classification](research/full-conjecture/paired-members/) · [Projection and tight columns](research/full-conjecture/projection/) · [Coupled unions and entropy](research/full-conjecture/entropy/)

The [deletion and global union transport note](research/full-conjecture/deletion-transport/) develops exact dual prices for collective irreducible deletion and constrained union couplings. A rounding obstruction and an almost-closed layer example (with missing-union probability below $4\cdot10^{-17}$ at 10,000 coordinates, but extensive optimized entropy gain) show why generic rounding and typical sampled closure are insufficient. The [three-coordinate transfer question](research/full-conjecture/deletion-transport/tight.md) turns out to be equivalent to Frankl. The new projection test uses minimality to separate this question from the case of a smallest counterexample. The note also compares quotient, multivariate degree-cap, exact consistency, graph-switching and random-walk approaches.

## Bounded height

**Frankl holds through six nonempty levels**, where height counts the nonempty members of a longest strict inclusion chain, including both endpoints. In a family without the empty member the conclusion is strict majority; the ordinary conclusion follows when the empty member is included. The pair-closure proof transfers missing lifts to surplus lifts. At arbitrary height it also gives a sufficient condition of unit rank growth on complementary closed intervals with two successive strict supersets. [Six-level manuscript and proofs](research/height/frankl-height-six.tex)

At **seven nonempty levels**, Frankl holds when the exceptional-pair graph has maximum degree at most three, after identifying equal incidence columns. A pair is exceptional if its complement is absent from the empty-set-free family. For a possible seven-level counterexample on $n\ge144$ distinct columns, the number of exceptional pairs exceeds $n(n-48)/96$. An independent restriction at arbitrary height bounds the number of closed members comparable to any member in the top four ranks; at seven levels it excludes three strictly nested incidence columns. The [five-point line argument](research/height/five-lines.md) allows unbounded exceptional degree when each complementary pair closure has rank two and at most five points. A [local version](research/height/local-lines.md) permits arbitrarily large lines outside specified configurations. The unrestricted seven-level case remains open. [Seven-level manuscript](research/height/frankl-height-seven.tex) · [Full statements, limitations and local checks](research/height/README.md)

## Restrictions on a counterexample

| Question | Bound in the drafts | Proof and verification |
| --- | --- | --- |
| How many sets? | **At least 161** in the revision, using the fourteen-point theorem and the earlier 151-set argument | [Proof and exact replay](research/finite161/README.md) · [Upstream replays](entropy/finite/universal-frontier/universal151/certificates/README.md) |
| How many distinct elements? | **At least 15** after identifying points that always occur together, and **at least 16 through 198 members**. | [Fourteen-point proof](entropy/finite/fourteen/README.md) · [Fifteen-column proof](research/fifteen199/README.md) |
| What frequency is guaranteed? | **$p>0.49$ through 169 sets** and **$p>0.48$ through 179 sets**. Larger ranges include $p>0.450$ through $e^{15}$, $p>0.403$ through $e^{90}$, $p>0.400$ through $10^{47}$ (indeed $e^{109}$) and $p>0.390$ through $10^{100}$ | [Updated degree caps](research/finite159/README.md#consequences-for-degree-caps) · [Frequency table](entropy/README.md) · [Extended cutoffs](entropy/frequency/strict_cutoffs.md) · [Second-highest frequency and cube density](entropy/frequency/runner-up.md) |
| How sparse can the family be? | $`m>5.26931742202774\ldots\,n`$ using the Bhattacharjee–Bhattacharya scalar certificate. A separate transfer argument gives $m>5.351290596n+1$ under the external estimates described below. | [Endpoint proof](sparse/Slim.md) · [Transfer assumptions](entropy/transfer/README.md) |
| How dense can it be? | $m<(17/48)2^n$ | [Density manuscript](density/frankl_density.pdf) · [Sharpness of the final scalar inequality](density/scalar-sharpness.md) |
| What happens on fifteen elements? | A separating counterexample has at least **27** members of sizes 3–5 and **39** of sizes 3–6. With the fourteen-element theorem the bounds are **33** and **59**, respectively. | [Principal-filter inequalities and 62 exact certificates](research/feedback/ranks/README.md) · [Fifteen-point results and open cases](entropy/finite/fifteen/README.md) · [Earlier rank and entropy manuscript](entropy/finite/rank-entropy/README.md) |

### Fifteen points and the number of sets

Rank, entropy and compressed column orders gave the earlier bounds **$m\ge151$ on every ground** and **$m\ge155$ on fifteen points**. These bounds use Frankl’s conjecture through fourteen points. Koňařík’s thesis states this as Theorem 2.7.1. We replayed the certificates of Asaka-Astronage’s separate proof on our workstation and audited the written reductions. The [latest fifteen-point draft](research/fifteen199/README.md) excludes sizes through 198. Larger sizes remain open. [Fifteen-point size bound and replay](entropy/finite/fifteen/size153/README.md) · [Universal 151 and its computer checks](entropy/finite/universal-frontier/universal151/README.md) · [Solver exclusions and dimension coverage](entropy/finite/universal-frontier/README.md) · [Mathematical audit](entropy/finite/fourteen/audit/README.md) · [Thesis](https://hdl.handle.net/11025/57294) · [Replay, sources and assumptions](entropy/finite/fourteen/README.md)

At 149 members, distinguishing up to four four-element sets and counting their unions excluded the last antichains. In the orders with a comparable pair of columns, assigning weight two to the empty set gave one entropy test per remaining ground. Exact certificates now cover all 103 final cases, including the two 20-point cases where COPT was inconclusive. The package also certifies the earlier numerical exclusions, including all 1,348 LP cases at 137 members. Deleting a minimal member excludes 150. The [updated degree argument](research/finite161/README.md#feedback) gives a third-largest degree of at least 80. A value strictly below 45% requires at least 178 members. [Certificates, case coverage and replay instructions](entropy/finite/universal-frontier/universal151/certificates/README.md) · [Runner-up frequency and deletion](entropy/frequency/runner-up.md)

A family is separating if its incidence columns are distinct. On fifteen points, exact rank and entropy certificates give the bounds of 27 and 39 at every family size under separation alone. These imply Frankl’s conjecture for separating fifteen-point families whose nonempty members all have size at least six. The remaining possibilities for the smallest nonempty member have size 3, 4 or 5. Member sizes here are measured after identifying equal columns. In the minimum-five case the family would need **249 to 5,816 members** (the exclusion at 247 uses Gurobi), including **53 to 991 five-sets**. A fifteen-point triple must have at least 32 nonempty members disjoint from it, and the initial classification gives 49 possible triple layers up to relabelling. All-sizes solver checks eliminate 29 of them. A fifteen-point counterexample would have at most five triples. [Principal-filter certificates](research/feedback/ranks/README.md) · [Triple configurations and solver runs](entropy/finite/fifteen/solver/README.md) · [Fifteen-point bounds, checks and remaining cases](entropy/finite/fifteen/README.md)

In a counterexample with $n\ge15$, two triples meeting in one point require at least 231 members if $m$ is odd and 244 if $m$ is even. Two triples meeting in two points require at least 269 and 284 respectively. These restrictions use no smaller-ground-set theorem. [Overlap proof and checker](entropy/finite/fourteen/context/frankl_restrictions.md)

### Entropy after deleting large sets

Remove the full union and the largest member avoiding each element from a separating counterexample. Let $N=m-n-1$ be the number of remaining sets. Combining the [coordinate deletion](entropy/deletion/README.md) and [weighted pair](entropy/frankl_entropy.pdf) estimates gives

$$
N\le e^{106}\implies m\ge6n+2,\qquad
9\le\ln N\le40\implies m\ge7n+2.
$$

In a counterexample minimizing first $m$ and then $n$, let $r_i$ count full-family pairs differing only at coordinate $i$ and $s_i$ count such pairs in the residual family. The [five-pair theorem](entropy/deletion/frankl_general.md#3-five-pairs-in-each-direction) gives $r_i\ge5$ and $s_i\ge\lfloor r_i/2\rfloor\ge2$ in every direction.

The [directional argument](entropy/deletion/edge_entropy.md) gives $\liminf m/n>12.295$ for sequences of separating counterexamples with $n\to\infty$ **provided** the five-pair and two-residual-pair hypotheses hold in every direction. The asymptotic result supplies no finite cutoff.

The change of input law uses componentwise comparisons in Astronage’s entropy certificate. Subject to those inputs, the draft obtains $p>0.3850915633$ with an additional $0.075\ln\ln m/\ln m$ when $\ln m\ge90$. The arithmetic checks cover the transfer calculations. The external comparisons and the extension to nonuniform laws require separate review. Yang and Zhang’s December 2026 preprint reports $p>0.38880$ for all family sizes. [Transfer proof](entropy/transfer/README.md) · [Astronage](https://hexagonmath.org/pdf/2612.00374v1) · [Yang and Zhang](https://hexagonmath.org/2612.01098v1)

### Recursive entropy and face-or-compression

The [directional face and compression notes](entropy/face-compression/README.md) extend residual entropy to full Boolean faces and successive projections, keeping the actual fiber multiplicities. In a family with $m$ rows and $r_i$ edges in direction $i$, the sharp counting inequality is
$$
\sum_{i:r_i>0}\frac{2r_i-1}{1+\log_2 r_i}\le m-1.
$$
It yields bounded-multiplicity witness directions in sparse families. Multiple witnesses force clone classes outside one joint containment event, giving [frequency-improving projection and moment criteria](entropy/face-compression/compression.md). Exact residual affine-rank deficiency also permits compression in a regular counterexample. A [conditional face-packing bound](entropy/face-compression/recursive.md) gives $\liminf m/n\ge15.139146\ldots$ for regular separating counterexample sequences with disjoint five-dimensional residual faces covering every direction. The additional packing hypotheses are essential.

The [determinant and coupling note](entropy/face-compression/other-routes.md) gives a Möbius matching bound, a regular-family obstruction to an auxiliary determinant-entropy inequality (not the main determinant target), and an entropy-profile criterion for strict self-coupling expansion. **A terminating face-or-compression theorem is still missing.** The new finite checks reproduce both obstruction examples without an optimizer.

## Feedback between frequency, entropy and incidence

Let $B(D)$ be the largest size of a union-closed family with nonempty union and maximum element degree at most $D$. Frankl's conjecture is equivalent to $B(D)\le2D$ for every $D$. An induction transfers bounds at smaller caps into stronger directional edge counts, then returns the resulting entropy exclusions as new cap bounds. [Research note](research/feedback/frankl_feedback.pdf) · [Proofs, assumptions and exact replay](research/feedback/README.md) · [Inventory of feedback mechanisms](research/feedback/feedback_inventory.md)

```mermaid
flowchart TD
    A[Bounds at smaller degree caps] --> B[Directional edges and projection collisions]
    B --> C[Entropy and incidence constraints]
    C --> D[Exact certificates at the next cap]
    D --> A
```

The [updated cap table](research/finite159/README.md#consequences-for-degree-caps) starts from the proposed 159-set bound and extends the induction through maximum degree 85. The [research log](research/ongoing.md#feedback-and-degree-bounds) compares these results with the earlier calculations.

Principal-filter rank inequalities give the fifteen-point bounds of **27 and 39**, increasing to **33 and 59** with the fourteen-point theorem. In a globally minimum counterexample, choosing a representative with the fewest distinct nonzero columns and applying stable compression leaves every compressed star with at most three vertices, including its center, if the family size is odd and lies from 151 through 159. These statements have separate exact replays and their stated normalization hypotheses. [Rank certificates](research/feedback/ranks/README.md) · [Compressed-order proof](research/feedback/orders/star_note.md)

The [feedback note](research/feedback/README.md) proves transfers from cap bounds to intersection moments inside closed fibers, from full top faces to additional projection collisions, and from new join indicators to stronger degree certificates. Iterating the local generator-capacity map gives nested lower and upper ratios and recovers the four-triple versus five-triple path transition exactly. The transfer lemmas extend to arbitrary dimensions, while their combined use in a stronger global calculation remains open. [Local fibers](research/feedback/feedback/fiber_feedback.md) · [Faces and compression](research/feedback/feedback/projection_feedback.md) · [Join dictionaries](research/feedback/feedback/union_dictionary.md) · [Capacity iteration](research/feedback/feedback/README.md)

## Unions of linear generators

Count each distinct union of generators once, including the empty union. A system is **linear** if any two distinct generators meet in at most one point. A point is **abundant** if it occurs in at least half the unions.

[Two entropy laws for distinct unions](generators/two-laws/frankl_two_laws.pdf) compares two ways of sampling a union. One selects generators independently. The other gives every distinct union equal probability. Counting which single points can be added or removed sharpens the comparison.

| Hypotheses for a linear system | Conclusion in the draft | Proof |
| --- | --- | --- |
| Every generator has at most **six points**, or every point belongs to at most **three generators** | Some point is abundant. Sizes and degrees may vary. | [Counting, §§7–8](generators/two-laws/counting/counting.md) |
| All generators have size $k$ and every point has degree $d$, with **$k\le9$ or $d\le11$** | The mean point frequency is at least $1/2$. Additional ranges below. | [Proof guide](generators/two-laws/README.md) · [Exact refinements](generators/two-laws/refinements/README.md) |

The [new integer certificates](generators/two-laws/refinements/README.md) give mean frequency at least $0.5034$ for $k=9$, $2\le d\le31$, and at least $0.500835$ for $k=10$, $12\le d\le27$, or $k=11$, $12\le d\le17$. The earlier isolated cases $(k,d)=(12,12),(13,13)$ remain covered.

![Earlier two-law manuscript coverage by proof chapter; the December 11 refinements are not plotted.](generators/two-laws/ranges.svg)

The [chart](generators/two-laws/plot_ranges.py) records the earlier manuscript's proof chapters. Gray cells are not counterexamples and may now be covered by the refinements.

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

The [independent sampling obstruction](generators/two-laws/obstruction.md) shows why support and point-frequency caps alone can give too weak an entropy upper bound, even for the family generated by all triples.

## Frankl-completeness

Frankl-completeness (FC) requires an abundant point on the original support in **every** union-closed extension, not just in the family of distinct unions. The [local recognition theorem](generators/completeness/README.md) characterizes FC for linear systems by point weights and petal capacities; its linear program has size $O(\sum_e |e|^3)$.

For linear $k$-uniform, $d$-regular systems with $k\ge2$, the exact threshold is

$$
d\ge\left\lceil\frac{2^{k-1}-1}{k-1}\right\rceil.
$$

Average point degree at least $(2^{k-1}-1)/(k-1)$ suffices without regularity. The fractional criterion allows arbitrary intersections. For linear triples, non-FC systems are precisely disjoint unions of intersection-graph paths of at most four triples each, giving the sharp extremal count $\lfloor4n/9\rfloor$ on at most $n\ge3$ points.

The distinction between the two questions is strict: the five vertex stars of $K_5$ have every point in 19 of 27 distinct unions, but an explicit extension with 7,371 members has every original point in only 3,663. The extension has abundant new points and is not a counterexample to Frankl.

[Linear recognition manuscript](generators/completeness/linear-frankl-completeness.pdf) · [Theorems, examples and verifier](generators/completeness/README.md) · [Triple systems with arbitrary intersections and sharp marked frequencies](entropy/finite/fifteen/triples/README.md) · [Earlier weighted sufficient criterion](generators/two-laws/core.md)

## Reproduce the checks

For the 161-set revision, follow the [four replay stages](research/finite161/manuscript/README.md#checking-the-proof). For the 151-set manuscript, the two offline replays check the fourteen-point theorem and every computational exclusion through 150 members. The guide gives the archive hashes, requirements, commands and passing logs. [Replay both certificate packages](entropy/finite/universal-frontier/universal151/certificates/README.md)

Run from the repository root with Bash, Python 3.10 or later and GCC supporting C++17 and signed 128-bit integers. Keep Python assertions enabled.

```bash
bash generators/check.sh
bash research/height/check.sh
python3 generators/completeness/verify.py --all-pairs
bash entropy/check.sh
bash sparse/check.sh
python3 density/verify_density.py
python3 entropy/face-compression/verify.py
python3 entropy/finite/rank-entropy/replay.py
python3 -B research/feedback/replay.py
python3 -B research/full-conjecture/deletion-transport/check.py
python3 -B tensor/amplification/check.py
```

The [rank and entropy replay](entropy/finite/rank-entropy/README.md#reproduction) checks 189 fixed-size certificates and 24 interval certificates, then reruns the prefix search for 19 or more points. It uses the Python standard library and `g++`.

The [feedback replay](research/feedback/README.md) checks 96 degree-cap certificates, 62 rank certificates, 394 scalar cases, the compressed-star exclusions and the additional exact feedback examples. It uses the Python standard library and `g++`, and includes a separate dependency guide for the earlier 151-set and fourteen-point inputs.

The generator checks reproduce the [two-law tables and cyclic example](generators/two-laws/replay.txt), both charts and the [new integer certificates](generators/two-laws/refinements/replay.txt). The [bounded-height replay](research/height/README.md) compares four local diagnostic scripts with their archived output. The short checks replay arithmetic certificates, audit archived search totals and repeat selected finite cases. See the [full finite replay](entropy/finite/README.md), [external price checks](entropy/transfer/README.md), [density enumerations](density/README.md) and [external scalar checks](sparse/endpoint/README.md) for the separate computations. The [fourteen-point replay](entropy/finite/fourteen/README.md) documents the upstream certificates, the exact checks and a smaller certificate for the four-point avoidance lemma on fourteen points.

## Further results and methods

- [Entropy and weighted pairs](entropy/README.md) includes [obstructions to fixed-order Rényi entropy growth](entropy/frequency/renyi-obstruction.md) for nonuniform laws.
- [Sparse families](sparse/README.md) includes the independent bound $3+\sqrt5$, the coupled coefficient, and the [rank correction](sparse/endpoint/README.md) of order $1/\log m$. The unbounded range of the coupled proof uses the Bhattacharjee–Bhattacharya scalar certificate.
- [Height and coordinate deletion](sparse/height.md) and the [optional mixed-integer model](sparse/milp/README.md) study additional structural restrictions. The proof checks require no commercial optimizer.
- [Density, determinants and uniform union roots](density/README.md) develops an alternative formulation via Möbius inversion.
- [Bounds above two fifths](above-two-fifths/README.md), [tensor consistency and capacity](tensor/README.md), and [inverse moments and marginal repair](inverse-moments/README.md) investigate the unrestricted frequency problem.
- [Amplification and projection](tensor/amplification/README.md) shows that hypothetical counterexamples admit arbitrarily rare incomparable points, gives conditional maximum-frequency descent by substitution or fiber products, and proves exact rational reweighting that lowers every marginal by at least $1/(4m)$. Uniform realization without abundant auxiliary points, and unrestricted maximum-frequency descent, remain open.
- [November manuscripts and certificates](november-2026/README.md) and [October sources](research/2026-10/README.md) include the earlier structural reductions, finite search, exact coupling and Bellman inequalities.
