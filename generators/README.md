# Point frequencies in unions of linear generators

[Projection and entropy paper](frankl_linear_generators.pdf) · [LaTeX](frankl_linear_generators.tex) · [Regular degree-three paper](frankl_generators.pdf) · [LaTeX](frankl_generators.tex) · [Checks](check.sh)

A generator system is linear if any two distinct generators meet in at most one point. Sample uniformly among all **distinct unions**, including the empty union. Write $p_v$ for the probability that point $v$ belongs to the sample, $\bar p$ for the mean of $p_v$ over the ground set, and $D$ for the largest number of generators through a point.

## Individual points

For a common generator size $k$, every point of degree $D$ has $p_v>1/2$ in each of these ranges. Other points may have lower degree. The size thresholds are sufficient conditions.

| $D$ | $k$ | Proof and certificates |
| ---: | ---: | --- |
| 2 | $\ge3$ | [Shifted projection bound](projection/projection.md) · [Verifier](projection/verify_projection.py) |
| 3 | $\ge8$ | [Projection losses and overlaps](projection/every_point.md) · [Exact table](projection/every_point.log) · [Verifier](projection/every_point.py) |
| 4 | $\ge24$ | [General layer allocation](projection/degree.md) through 28, then the shifted bound · [Verifier](projection/verify_degree.py) |
| 5 | $\ge64$ | [General layer allocation](projection/degree.md) through 73, then the shifted bound · [Verifier](projection/verify_projection.py) |

For $D=3$, individual probabilities are at least $0.52182368$ for $k\ge8$, at least $0.80373210$ for $k\ge13$, at least $0.83591146$ for $k\ge15$ and above $0.8416$ for $k\ge16$. The [resampling argument](root.md) gives stronger individual bounds in the regular degree-three setting at larger sizes, including $p_v>0.8487$ at $k\ge17$ and $p_v>0.865$ at $k\ge20$.

The projection proofs also cover [unequal sizes](projection/degree.md). For example, in maximum degree three every degree-three point exceeds half when all generator sizes lie between 9 and 13. Each interval in [the shifted table](projection/projection.md) remains valid after adding the same nonnegative integer to both endpoints. The separate layer allocation intervals have no such shift rule.

## Mean frequency in regular systems

Here every point has exactly degree $d$. A mean above half suffices for Frankl’s conclusion.

| $d$ | $k$ | Mean bound | Proof and verification |
| ---: | ---: | --- | --- |
| 3 | $3$ | $\bar p\ge1111/2182$ | [Seven-point count](dualgen/cubic.md) · [Integer verifier](dualgen/verify_cubic.py) |
| 3 | $\ge4$ | $\bar p>0.5297$ | [Entropy of omitted generators](dualgen/dual.md) · [Full table](dualgen/verification.txt) |
| 3 | $\ge5$ | $\bar p>0.5847$ | [Dual calculation](dualgen/verify_dual.py) |
| 4 | $5$ | $\bar p>0.5315$ | [Two-law comparison](prediction/generators.md) · [Local prediction](prediction/prediction.md) |
| 4 | $\ge6$ | $\bar p>0.5122$ | [Mixed-group estimate](prediction/twins.md) · [Rational verifier](prediction/verify_generators.py) |

![Share of points above half for regular degree-three generators. The guaranteed share reaches 100 percent from size eight.](bounds.svg)

For $k=3,\ldots,7$ the chart uses $a>\tfrac83(\bar p-1/2)$ from [Section 4](dualgen/cubic.md), where $a$ is the share of points with $p_v>1/2$. Labels round the lower bounds down to tenths of a percent. From size eight the individual projection result gives $a=1$. The [plot script](plot_bounds.py) reads the certificates, and [check.sh](check.sh) checks the SVG against its output.

The [two-law argument](prediction/generators.md) uses independent selection for a lower bound on the number of unions, and a minimal representation of a uniform union for the upper bound. For regular degree three the earlier mean bounds above are stronger. For [growing degrees](prediction/growth.md), a sufficient condition for eventual existence is that the average degree tends to infinity and the lower limit of $k^{1/D}$ exceeds $1/(1-x_0)$, where $h(x_0)=(\ln 2)/2$ and $0<x_0<1/2$.

The verifier reads [the size-four table](prediction/k4.json) and [the size-five table](prediction/k5.json). It checks all log-loss inequalities using rational enclosures and the [mixed groups calculation](prediction/twins.py). The [exploratory optimization routines](prediction/discovery) use NumPy and SciPy. The checks need neither package.

## Incidence girth

At regular degree three and uniform size $k\ge3$, [the girth-14 argument](girth14/proof.md) gives every $p_v>0.5182$ under its girth condition. In the [mixed-size version](mixed/trees.md) **some point** has frequency at least $0.5005$ for sizes 3–9 and girth at least 16, or at least $0.500001$ for sizes 3–14 and girth at least 20. Both estimates hold at every point if every point has the same sorted triple of incident sizes. See the [elimination program](mixed/trees.py) and [output](mixed/trees.txt).

## Methods in the regular degree-three paper

1. **Entropy of omitted generators.** Make each generator a vertex. A point becomes the triple of generators through it. The generators not contained in a union form a union of such triples. This bijection permits comparison of the uniform law with independent Bernoulli sampling followed by erasure of isolated vertices.
2. **Resampling at one point.** A selection is canonical when it contains every generator contained in its union. First omit the $d$ generators through a given point, then resample their bits. The identity $1-p_v=2^{-d}/w$ uses the probability $w$ of retaining canonicality. For each fixed common degree $d\ge2$, the individual frequencies approach $1-2^{-d}$ uniformly as $k\to\infty$. The upper bound uses the empty union.
3. **Girth fourteen.** Branches of the incidence graph can meet at distance seven. Weighting the boundary assignments by their numbers of extensions controls conditional means even when branches are dependent.
4. **Triples.** Fix the part of the union outside the seven points of a three-petal star. A local inequality on its traces has two correction terms that cancel when summed over all centers. [Vaughan’s criterion](https://arxiv.org/abs/1212.4175) already gives a point of frequency at least half for three triples with a common point. Section 4 gives a quantitative lower bound on the mean in this regular linear class.

## Prior work and verification

The [generator-family reference at c5531579](https://github.com/1337isnot1337/solved-conjectures/tree/c55315795107a6066f6203446ec8d0b6c2398fc2/results/frankl-generator-families) proves individual bounds of .657 for linear $k\ge15$ and .518208 at incidence girth at least 16 for $k\ge3$, both at point degree three. The girth-14 extension relaxes the girth hypothesis and gives up eight millionths in the constant. The stronger .518208 estimate still applies at girth 16.

The reference’s own Python and C++ checks were replayed separately. The message audit passed 81 pinned assignments and 128 Fano-plane selections. The largest rounded absence bound in the tree calculation was .481792. The separate cyclic span-four calculation gave 65,248 states, 227,424 edges and 20,265 recurrent edges. The width-four and width-five replays checked 9,088 and 31 witnesses respectively. Only the empty schedule survived. The Lean proofs were not rebuilt. No result in this directory depends on the cyclic calculation.

From the repository root run `bash generators/check.sh` with Python 3.10 or later, assertions enabled. It uses only the standard library. It compares the arithmetic outputs with the archived text and regenerates the chart using [plot_bounds.py](plot_bounds.py). The certificates require no solver to verify. The mathematical arguments have not been formalized.

Build the projection paper with two runs of `xelatex -halt-on-error frankl_linear_generators.tex` from this directory. For the regular degree-three paper, run `xelatex -halt-on-error frankl_generators.tex` twice in this directory with P052, Lato and Latin Modern Math installed.
