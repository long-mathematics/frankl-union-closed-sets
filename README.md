# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open in this work.** The research drafts below give necessary conditions for a counterexample and prove the conjecture for particular classes of generators. The proofs and computational certificates are available for independent review.

Let $m$ count distinct sets and let $p$ be the largest fraction of them containing a single element. Let $n$ count distinct nonzero incidence columns. Identifying elements that always occur together preserves $m$, $p$ and union closure.

[Counting distinct unions and comparing entropy bounds](entropy/frankl_entropy_extensions.pdf) · [Point frequencies in unions of linear hypergraphs](generators/frankl_linear_generators.pdf) · [Reproduce the checks](#reproduce-the-checks)

## Restrictions on a counterexample

| Question | Bound in the drafts | Proof and verification |
| --- | --- | --- |
| How many sets? | **At least 101** using the twelve-element theorem, or **at least 117** using the reported fourteen-element result | [Search, inputs and logs](entropy/finite/README.md) |
| What frequency is guaranteed? | $p>0.403$ through $e^{90}$ sets, $p>0.4001$ through $e^{105}$, $p>0.400$ through $10^{46}$ and $p>0.390$ through $10^{100}$ | [Frequency table](entropy/README.md) · [Overlap estimate](entropy/deletion/quadratic.md) |
| How sparse can the family be? | $m>5.26931742202774\ldots\,n$ using the Bhattacharjee–Bhattacharya scalar certificate. A separate transfer argument gives $m>5.351290596n+1$ under the external estimates described below. | [Endpoint proof](sparse/Slim.md) · [Transfer assumptions](entropy/transfer/README.md) |
| How dense can it be? | $m<(17/48)2^n$ | [Density manuscript](density/frankl_density.pdf) · [Proof guide](density/README.md) |
| What happens on fifteen elements? | If every nonempty member has size at least six, a counterexample needs six-sets meeting in five, with no common endpoint for all such pairs. | [Fiber argument](sparse/Fibers15.md) · [Enumeration](sparse/fibers15.py) |

Choose a counterexample minimizing $m$ first and $n$ second. With the [fourteen-element input](entropy/finite/README.md), the first unresolved pair is **$(m,n)=(117,15)$**. This is a lower bound. No example is known here. At $(115,15)$ the search examined 495,286,108 four-coordinate profiles. Exactly 110,902,101 passed the fourth-level tests. Every fifth split was pruned before completion. The [archived search](entropy/finite/extended/finite_plus.log) includes all 72 parts of this case.

### Entropy after deleting large sets

Remove the full union and the largest member avoiding each element from a separating counterexample. Let $N=m-n-1$ be the number of remaining sets. Combining the [coordinate deletion](entropy/deletion/README.md) and [weighted pair](entropy/frankl_entropy.pdf) estimates gives

$$
N\le e^{106}\implies m\ge6n+2,\qquad
9\le\ln N\le40\implies m\ge7n+2.
$$

The [directional argument](entropy/deletion/edge_entropy.md) gives $\liminf m/n>12.295$ for sequences of separating counterexamples with $n\to\infty$ **provided** each direction has at least five pairs differing only at that coordinate, including two pairs among the remaining sets. [Section 3 of the deletion paper](entropy/deletion/frankl_general.pdf) establishes these conditions at a lexicographic minimum. The asymptotic result supplies no finite cutoff.

The [change of input law](entropy/transfer/README.md) uses componentwise comparisons in [Astronage’s entropy certificate](https://hexagonmath.org/pdf/2612.00374v1). Subject to those external inputs, the draft obtains $p>0.3850915633$ without a size cutoff and an additional $0.075\ln\ln m/\ln m$ when $\ln m\ge90$. The new arithmetic checks cover the transfer calculations. The external comparisons and the extension to nonuniform laws require separate review.

## Unions of linear generators

Distinct generators in a linear system meet in at most one point. Count each distinct union once, including the empty union. Write $k$ for a common generator size and $D$ for the maximum number of generators containing a point.

The [projection argument](generators/frankl_linear_generators.pdf) gives more than half the unions at **each point of degree $D$** in these ranges. Other points may have smaller degrees.

| Maximum degree $D$ | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: |
| Sufficient uniform size $k$ | $\ge3$ | $\ge8$ | $\ge24$ | $\ge64$ |

At $D=3$ the fraction is at least $0.52182368$ for $k\ge8$ and at least $0.83591146$ for $k\ge15$. The [proof and tables](generators/README.md) include mixed generator sizes and sharper bounds in some regular cases.

If every point has the same degree, a mean above half already proves Frankl’s conclusion. In degree three the [seven-point count](generators/dualgen/cubic.md) and [entropy comparison](generators/dualgen/dual.md) give mean at least $1111/2182$ for $k\ge3$ and above $0.5297$ for $k\ge4$. In degree four the [two-law entropy argument](generators/prediction/generators.md) gives mean above $0.5315$ at $k=5$ and above $0.5122$ for $k\ge6$.

![Guaranteed share of points above half in regular degree-three systems, from over 2.4% at size three to all points at size eight and above.](generators/bounds.svg)

The [chart](generators/plot_bounds.py) converts the degree-three mean bounds into lower bounds on the share of points above half through size seven. From size eight the individual estimate gives 100% directly. The [girth-14 theorem](generators/girth14/proof.md) separately gives every point frequency above $0.5182$ in regular degree three for $k\ge3$ under its incidence-girth condition.

## Reproduce the checks

Run from the repository root with Bash, Python 3.10 or later and GCC supporting C++17 and signed 128-bit integers. Keep Python assertions enabled.

```bash
bash generators/check.sh
bash entropy/check.sh
bash sparse/check.sh
python3 density/verify_density.py
```

The short checks replay arithmetic certificates, audit archived search totals and repeat selected finite cases. See the [full finite replay](entropy/finite/README.md), [external price checks](entropy/transfer/README.md), [density enumerations](density/README.md) and [external scalar checks](sparse/endpoint/README.md) for the separate computations. The ground-set theorems are external inputs.

## Further results and methods

- [Entropy and weighted pairs](entropy/README.md) includes [obstructions to fixed-order Rényi entropy growth](entropy/frequency/renyi-obstruction.md) for nonuniform laws.
- [Sparse families](sparse/README.md) includes the independent bound $3+\sqrt5$, the coupled coefficient, and the [rank correction](sparse/endpoint/README.md) of order $1/\log m$. The unbounded range of the coupled proof uses the Bhattacharjee–Bhattacharya scalar certificate.
- [Height and coordinate deletion](sparse/height.md) and the [optional mixed-integer model](sparse/milp/README.md) study additional structural restrictions. The proof checks require no commercial optimizer.
- [Density, determinants and uniform union roots](density/README.md) develops an alternative formulation via Möbius inversion.
- [Bounds above two fifths](above-two-fifths/README.md), [tensor consistency and capacity](tensor/README.md), and [inverse moments and marginal repair](inverse-moments/README.md) investigate the unrestricted frequency problem.
- [November manuscripts and certificates](november-2026/README.md) and [October sources](research/2026-10/README.md) include the earlier structural reductions, finite search, exact coupling and Bellman inequalities.
