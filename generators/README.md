# Point frequencies in unions of linear generators

[Manuscript](frankl_generators.pdf) · [LaTeX source](frankl_generators.tex) · [Run the checks](check.sh)

Let $\mathcal G$ be a nonempty finite collection of distinct $k$-sets. Any two intersect in at most one point and every point is in exactly three generators. Take a uniform sample from the **distinct unions** of subcollections, including the empty union. Different subcollections can give the same union. Write $p_v$ for the probability that the sampled union contains $v$ and $\bar p$ for the mean over points.

## What the bounds imply

The mean exceeds half for every $k\ge3$, so at least one point occurs in more than half the unions. An individual estimate for every point requires a separate argument.

| Hypotheses | Conclusion | Proof and certificate |
| --- | --- | --- |
| $k=3$ | $\bar p\ge1111/2182$ | [Seven-point count](dualgen/cubic.md) · [Integer verifier](dualgen/verify_cubic.py) · [Seven leaves](dualgen/cubic.json) |
| $k\ge4$ | $\bar p>0.5297$ | [Entropy comparison and full table](dualgen/dual.md) · [Rational intervals](dualgen/verify_dual.py) |
| $k\ge13$ | Every $p_v>0.578$ | [Resampling proof and table](root.md) · [Rational checks](check_root.py) |
| $k\ge15$ | Every $p_v>0.8117$ | [Resampling proof](root.md) · [Output](verification.txt) |
| $k\ge3$, incidence girth at least 14 | Every $p_v>0.5182$ | [Boundary argument](girth14/proof.md) · [Verifier](girth14/verify.py) · [Coefficients](girth14/dual.json) |

![Share of points occurring in more than half the distinct unions for generator sizes 3 through 13 and above.](bounds.svg)

For $k=3,\ldots,12$ the bars use $a>\frac83(\bar p-1/2)$ from [Section 4](dualgen/cubic.md), where $a$ is the share of points with $p_v>1/2$. The labels round these lower bounds down to tenths of a percent. From $k=13$ the resampling argument gives $a=1$ directly. These are sufficient guarantees. The chart makes no claim that the thresholds are optimal.

## Four arguments

1. **Entropy of omitted generators.** Make each generator a vertex. A point becomes the triple of generators through it. The generators not contained in a union form a union of such triples. This bijection permits comparison of the uniform law with independent Bernoulli sampling followed by erasure of isolated vertices.
2. **Resampling at one point.** A selection is canonical when it contains every generator contained in its union. First omit the $d$ generators through a given point, then resample their bits. The identity $1-p_v=2^{-d}/w$ uses the probability $w$ of retaining canonicality. For each fixed common degree $d\ge2$, the individual frequencies approach $1-2^{-d}$ uniformly as $k\to\infty$. The upper bound uses the empty union.
3. **Girth fourteen.** Branches of the incidence graph can meet at distance seven. Weighting the boundary assignments by their numbers of extensions controls conditional means even when branches are dependent.
4. **Triples.** Fix the part of the union outside the seven points of a three-petal star. A local inequality on its traces has two correction terms that cancel when summed over all centers. [Vaughan’s criterion](https://arxiv.org/abs/1212.4175) already gives a point of frequency at least half for three triples with a common point. Section 4 gives a quantitative lower bound on the mean in this regular linear class.

## Prior work and verification

The [generator-family reference at c5531579](https://github.com/1337isnot1337/solved-conjectures/tree/c55315795107a6066f6203446ec8d0b6c2398fc2/results/frankl-generator-families) proves individual bounds of .657 for linear $k\ge15$ and .518208 at incidence girth at least 16 for $k\ge3$, both at point degree three. The girth-14 extension relaxes the girth hypothesis and gives up eight millionths in the constant. The stronger .518208 estimate still applies at girth 16.

The reference’s own Python and C++ checks were replayed separately. The message audit passed 81 pinned assignments and 128 Fano-plane selections. The largest rounded absence bound in the tree calculation was .481792. The separate cyclic span-four calculation gave 65,248 states, 227,424 edges and 20,265 recurrent edges. The width-four and width-five replays checked 9,088 and 31 witnesses respectively. Only the empty schedule survived. The Lean proofs were not rebuilt. No result in this directory depends on the cyclic calculation.

From the repository root run `bash generators/check.sh` with Python 3.10 or later, assertions enabled. It uses only the standard library. It compares the arithmetic outputs with the archived text and regenerates the chart using [plot_bounds.py](plot_bounds.py). The certificates require no solver to verify. The mathematical arguments have not been formalized.

For typesetting, run `xelatex -halt-on-error frankl_generators.tex` twice in this directory with P052, Lato and Latin Modern Math installed.
