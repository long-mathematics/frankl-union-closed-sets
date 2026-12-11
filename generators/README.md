# Point frequencies in distinct unions of generators

[Two entropy laws](two-laws/frankl_two_laws.pdf) · [Proof guide](two-laws/README.md) · [Projection and entropy paper](frankl_linear_generators.pdf) · [LaTeX](frankl_linear_generators.tex) · [Regular degree-three paper](frankl_generators.pdf) · [LaTeX](frankl_generators.tex) · [Checks](check.sh)

A generator system is linear if any two distinct generators meet in at most one point. Sample uniformly among all **distinct unions**, including the empty union. Write $p_v$ for the probability that point $v$ belongs to the sample, $\bar p$ for the mean of $p_v$ over the ground set, and $D$ for the largest number of generators through a point.

## Frankl-completeness

Frankl-completeness asks for an abundant point on the generators’ support in every union-closed family containing them, even when extra points are allowed. The standalone draft characterizes Frankl-completeness for a linear system by a linear program of size $O(\sum_e |e|^3)$. For $k$-uniform, $d$-regular linear systems with $k\ge2$, it holds exactly when $d\ge\lceil(2^{k-1}-1)/(k-1)\rceil$. [Manuscript](completeness/linear-frankl-completeness.pdf) · [LaTeX source](completeness/linear-frankl-completeness.tex)

For linear triples on at most $n\ge3$ points, the maximum size of a non-Frankl-complete system is $\lfloor4n/9\rfloor$. The proof and verifier give a sharp construction. For arbitrary uniform rank $k\ge2$, average degree at least $(2^{k-1}-1)/(k-1)$ suffices for Frankl-completeness. [Verifier and proofs](completeness/README.md) · [Publication audit](completeness/publication-audit.md)

The separate triple-systems paper gives explicit certificates for the 17 inclusion-minimal Frankl-complete configurations and the sharp marked frequencies of the seven remaining connected types. It excludes the two four-triple paths in a counterexample on at most seventeen points. [Triple-systems manuscript and certificates](../entropy/finite/fifteen/triples/README.md)

## Entropy and counting

For a union-closed family, take the nonempty members that cannot be written as unions of strictly smaller members. These irreducible generators recover the family, with the empty union adjoined if necessary. Omitting the empty union only increases positive frequencies.

In a **linear system** the [single-point counting argument](two-laws/counting/counting.md) gives some $p_v\ge1/2$ whenever every generator has at most six points or $D\le3$. Both statements allow unequal sizes and degrees.

With common size $k$ and common degree $d$, the [regular linear theorem](two-laws/README.md) and [exact refinements](two-laws/refinements/README.md) give $\bar p\ge1/2$ if $k\le9$ or $d\le11$. The new triangle correction covers $k=10$ for $12\le d\le27$ and $k=11$ for $12\le d\le17$. The [fiber estimates](two-laws/prediction/fiber.md) also cover $(k,d)=(12,12),(13,13)$. The [parameter chart](two-laws/ranges.svg) records the earlier manuscript's coverage, before the refinements.

### Beyond linearity

- [Overlapping neighborhoods](two-laws/prediction/proof.md) gives bounds at common positive-weight degrees 3 through 10 under explicit shared-weight constraints. The [cyclic example](two-laws/example.py) counts 6,081,432 distinct unions from 23 generators with pairwise intersection sizes zero, one and two.
- [Incidence matrices](two-laws/spectral.md) gives a finite test and a growing-degree theorem. For a regular, uniform system with incidence matrix $B$ and $g$ generators, the mean tends to one if $d\to\infty$, $d/g\to0$ and $\sigma_2(B)^2=o(k\log d)$.
- [Initial layers](two-laws/layers.md) covers constant pairwise intersection size at arbitrary common size and degree. The [transversal bound](two-laws/counting/counting.md) allows unequal sizes and degrees.
- [Frankl-complete subfamilies](two-laws/core.md) gives weights that work in every union-closed extension and shows sharpness of the minimum-degree threshold for the **unweighted mean** in linear uniform systems.
- [Independent blocks](two-laws/obstruction.md) describes the limitation of using marginal caps and support alone and gives an exact dependent sampling construction for all triples.

## Individual points in linear systems

For a common generator size $k$, every point of degree $D$ has $p_v>1/2$ in each of these ranges. Other points may have lower degree. The size thresholds are sufficient conditions.

| $D$ | $k$ | Proof and certificates |
| ---: | ---: | --- |
| 2 | $\ge3$ | [Shifted projection bound](projection/projection.md) · [Verifier](projection/verify_projection.py) |
| 3 | $\ge8$ | [Projection losses and overlaps](projection/every_point.md) · [Exact table](projection/every_point.log) · [Verifier](projection/every_point.py) |
| 4 | $\ge24$ | [General layer allocation](projection/degree.md) through 28, then the shifted bound · [Verifier](projection/verify_degree.py) |
| 5 | $\ge64$ | [General layer allocation](projection/degree.md) through 73, then the shifted bound · [Verifier](projection/verify_projection.py) |

For $D=3$, individual probabilities are at least $0.52182368$ for $k\ge8$, at least $0.80373210$ for $k\ge13$, at least $0.83591146$ for $k\ge15$ and above $0.8416$ for $k\ge16$. The [resampling argument](root.md) gives stronger individual bounds in the regular degree-three setting at larger sizes, including $p_v>0.8487$ at $k\ge17$ and $p_v>0.865$ at $k\ge20$.

The projection proofs also cover [unequal sizes](projection/degree.md). For example, in maximum degree three every degree-three point exceeds half when all generator sizes lie between 9 and 13. Each interval in [the shifted table](projection/projection.md) remains valid after adding the same nonnegative integer to both endpoints. The separate layer allocation intervals have no such shift rule.

## Mean frequency in regular linear systems

Here every point has exactly degree $d$. A mean above half suffices for Frankl’s conclusion.

| $d$ | $k$ | Mean bound | Proof and verification |
| ---: | ---: | --- | --- |
| 3 | $3$ | $\bar p\ge1111/2182$ | [Seven-point count](dualgen/cubic.md) · [Integer verifier](dualgen/verify_cubic.py) |
| 3 | $\ge4$ | $\bar p>0.5297$ | [Entropy of omitted generators](dualgen/dual.md) · [Full table](dualgen/verification.txt) |
| 3 | $\ge5$ | $\bar p>0.5847$ | [Dual calculation](dualgen/verify_dual.py) |
| 4 | $5$ | $\bar p>0.5315$ | [Two-law comparison](prediction/generators.md) · [Local prediction](prediction/prediction.md) |
| 4 | $\ge6$ | $\bar p>0.53726$ | [Canonical predictor](two-laws/prediction/linear.md) · [Rational verifier](two-laws/prediction/linear.py) |
| 2–31 | 9 | $\bar p\ge0.5034$ | [Exact incidence and fiber scores](two-laws/refinements/nine.md) |
| 12–27 | 10 | $\bar p\ge0.500835$ | [Triangle correction](two-laws/refinements/triangle.md) |
| 12–17 | 11 | $\bar p\ge0.500835$ | [Triangle correction](two-laws/refinements/triangle.md) |

![Share of points above half for regular degree-three generators. The guaranteed share reaches 100 percent from size eight.](bounds.svg)

For $k=3,\ldots,7$ the chart uses $a>\tfrac83(\bar p-1/2)$ from [Section 4](dualgen/cubic.md), where $a$ is the share of points with $p_v>1/2$. Labels round the lower bounds down to tenths of a percent. From size eight the individual projection result gives $a=1$. The [plot script](plot_bounds.py) reads the certificates, and [check.sh](check.sh) checks the SVG against its output.

The [minimal representation argument](prediction/generators.md) uses independent selection for a lower bound on the number of unions, and a minimal representation of a uniform union for the upper bound. For regular degree three the earlier mean bounds above are stronger. For [growing degrees](prediction/growth.md), a sufficient condition for eventual existence is that the average degree tends to infinity and the lower limit of $k^{1/D}$ exceeds $1/(1-x_0)$, where $h(x_0)=(\ln 2)/2$ and $0<x_0<1/2$.

The verifier reads [the size-four table](prediction/k4.json) and [the size-five table](prediction/k5.json). It checks all log-loss inequalities using rational enclosures and the [mixed groups calculation](prediction/twins.py). The [exploratory optimization routines](prediction/discovery) use NumPy and SciPy. The checks need neither package.

## Incidence girth in linear systems

At regular degree three and uniform size $k\ge3$, [the girth-14 argument](girth14/proof.md) gives every $p_v>0.5182$ under its girth condition. In the [mixed-size version](mixed/trees.md) **some point** has frequency at least $0.5005$ for sizes 3–9 and girth at least 16, or at least $0.500001$ for sizes 3–14 and girth at least 20. Both estimates hold at every point if every point has the same sorted triple of incident sizes. See the [elimination program](mixed/trees.py) and [output](mixed/trees.txt).

## Methods in the regular degree-three paper

1. **Entropy of omitted generators.** Make each generator a vertex. A point becomes the triple of generators through it. The generators not contained in a union form a union of such triples. This bijection permits comparison of the uniform law with independent Bernoulli sampling followed by erasure of isolated vertices.
2. **Resampling at one point.** A selection is canonical when it contains every generator contained in its union. First omit the $d$ generators through a given point, then resample their bits. The identity $1-p_v=2^{-d}/w$ uses the probability $w$ of retaining canonicality. For each fixed common degree $d\ge2$, the individual frequencies approach $1-2^{-d}$ uniformly as $k\to\infty$. The upper bound uses the empty union.
3. **Girth fourteen.** Branches of the incidence graph can meet at distance seven. Weighting the boundary assignments by their numbers of extensions controls conditional means even when branches are dependent.
4. **Triples.** Fix the part of the union outside the seven points of a three-petal star. A local inequality on its traces has two correction terms that cancel when summed over all centers. [Vaughan’s criterion](https://arxiv.org/abs/1212.4175) already gives a point of frequency at least half for three triples with a common point. Section 4 gives a quantitative lower bound on the mean in this regular linear class.

## Prior work and verification

The [generator-family reference at c5531579](https://github.com/1337isnot1337/solved-conjectures/tree/c55315795107a6066f6203446ec8d0b6c2398fc2/results/frankl-generator-families) proves individual bounds of .657 for linear $k\ge15$ and .518208 at incidence girth at least 16 for $k\ge3$, both at point degree three. The girth-14 extension relaxes the girth hypothesis and gives up eight millionths in the constant. The stronger .518208 estimate still applies at girth 16.

The reference’s own Python and C++ checks were replayed separately. The message audit passed 81 pinned assignments and 128 Fano-plane selections. The largest rounded absence bound in the tree calculation was .481792. The separate cyclic span-four calculation gave 65,248 states, 227,424 edges and 20,265 recurrent edges. The width-four and width-five replays checked 9,088 and 31 witnesses respectively. Only the empty schedule survived. The Lean proofs were not rebuilt. No result in this directory depends on the cyclic calculation.

From the repository root run `bash generators/check.sh` with Python 3.10 or later, assertions enabled. It uses only the standard library. It compares the results with the archived text, checks the [three two-law tables](two-laws/check.py), enumerates the [cyclic example](two-laws/example.py) and reproduces the [frequency chart](plot_bounds.py) and [parameter chart](two-laws/plot_ranges.py). It also checks the [new integer certificates](two-laws/refinements/replay.txt). The certificates require no solver to verify. The mathematical arguments have not been formalized.

Build the projection paper with two runs of `xelatex -halt-on-error frankl_linear_generators.tex` from this directory. For the regular degree-three paper, run `xelatex -halt-on-error frankl_generators.tex` twice in this directory with P052, Lato and Latin Modern Math installed.
