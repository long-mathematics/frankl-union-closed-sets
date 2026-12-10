# Frankl’s union-closed sets conjecture

A family $\mathcal F$ is union-closed if $A\cup B\in\mathcal F$ whenever $A,B\in\mathcal F$. Frankl’s conjecture asks whether every finite union-closed family with nonempty union has an element in at least half its members.

**The unrestricted conjecture remains open in this work.** The research drafts below give necessary conditions for a counterexample and prove the conjecture for particular classes of generators. The proofs and computational certificates are available for independent review.

Let $m$ count distinct sets and let $p$ be the largest fraction of them containing a single element. Let $n$ count distinct nonzero incidence columns. Identifying elements that always occur together preserves $m$, $p$ and union closure.

## Bounds for general families

| Question | Bound in the drafts | Proof and checks |
| --- | --- | --- |
| How many members must a counterexample have? | **At least 97** using the twelve-element theorem, or **at least 113** using the reported fourteen-element result | [Appendix C](entropy/frankl_entropy.pdf) · [Search and external inputs](entropy/finite/README.md) |
| How large a frequency can we guarantee? | $p>0.403$ through $e^{90}$ members, $p>0.400$ through $10^{46}$, and $p>0.390$ through $10^{100}$ | [Frequency table and verifiers](entropy/README.md) |
| How sparse can a counterexample be? | $m>5.26931742202774\ldots\,n$ | [Exact coefficient](sparse/Slim.md) · [Scalar inputs](sparse/endpoint/README.md) |
| How dense can it be? | $m<(17/48)2^n$ | [Density manuscript](density/frankl_density.pdf) · [Proof guide](density/README.md) |
| What happens on fifteen elements? | If all nonempty members have size at least six, a counterexample needs six-sets meeting in five, with no common endpoint for all such pairs. | [Fiber argument](sparse/Fibers15.md) · [Enumeration](sparse/fibers15.py) |

The size bounds are exclusions. No counterexample is known here. In the largest search at $(n,m)=(15,111)$, the verifier examined 67,633,044 four-coordinate profiles. Of these, 17,580,295 passed the four-coordinate tests. Every attempted fifth split was excluded before completion.

### Entropy after deleting large sets

[Entropy and weighted pairs in union-closed families](entropy/frankl_entropy.pdf) compares a tilted input distribution with a quadratic exponential law for the union. Reading two rarely co-occurring elements first can improve the entropy lower bound. When all pairs overlap substantially, the second moment of the union gives a stronger restriction. The paper also gives [counterexamples to fixed-order Rényi entropy growth](entropy/frequency/renyi-obstruction.md) for nonuniform laws.

In a separating counterexample, remove the full union and the largest member avoiding each element. Write $N=m-n-1$ for the number of remaining sets. With natural logarithms, the [residual estimates](entropy/README.md) give

$$
9\le\ln N\le40\implies m\ge7n+2,\qquad
9\le\ln N\le106\implies m\ge6n+2.
$$

A [separate asymptotic argument](entropy/asymptotic/proof.md) gives $\liminf m/n>12.29$ for sequences of separating counterexamples with $n\to\infty$, **provided** each direction has at least five pairs differing only in that coordinate and at least two such pairs among the remaining sets. Appendix C proves those edge counts for a counterexample minimizing first $m$, then $n$. The asymptotic statement supplies no finite cutoff.

## Unions of linear generators

[Point frequencies in unions of linear generators](generators/frankl_generators.pdf) considers distinct $k$-element generators, any two meeting in at most one point, with every point in exactly three generators. Choose uniformly among **distinct unions**, including the empty union. Let $p_v$ be the probability of seeing point $v$ and $\bar p$ the mean over points.

| Scope | Hypothesis | Guarantee |
| --- | --- | --- |
| Mean over points | $k\ge3$ | $\bar p\ge1111/2182>0.5091$ |
| Mean over points | $k\ge4$ | $\bar p>0.5297$ |
| Every point | $k\ge13$ | $p_v>0.578$ |
| Every point | $k\ge15$ | $p_v>0.8117$ |
| Every point | $k\ge3$ and incidence girth at least 14 | $p_v>0.5182$ |

The mean bounds already imply Frankl’s conclusion. They also quantify how many points exceed half. If a fraction $a$ of points exceeds half, the upper bound $p_v<7/8$ gives $a>\tfrac83(\bar p-1/2)$ whenever $\bar p>1/2$. At $k=8$, more than half the points must occur in more than half the unions.

![Guaranteed share of points above half in linear degree-three systems, from over 2.4% at k=3 to over 50.9% at k=8 and all points for k at least 13.](generators/bounds.svg)

The chart uses the mean bounds through $k=12$ and the individual bound thereafter. See the [proofs, parameter tables and comparison with prior work](generators/README.md). For every fixed common point degree $d\ge2$, the individual frequencies converge uniformly to $1-2^{-d}$ as $k\to\infty$ under linearity.

## Reproduce the checks

Run from the repository root with Bash, Python 3.10 or later and GCC supporting C++17 and signed 128-bit integers. Leave Python assertions enabled.

```bash
bash generators/check.sh
bash entropy/check.sh
bash sparse/check.sh
python3 density/verify_density.py
```

The short checks replay the arithmetic certificates, validate archived search totals, and repeat selected finite cases. The [full size search](entropy/finite/README.md), [density enumerations](density/README.md) and [external scalar checks](sparse/endpoint/README.md) have separate instructions. The finite size bounds use external ground-set results. The repository does not reproduce those computations.

## Further results and methods

- [Sparse families](sparse/README.md) includes the independent bound $3+\sqrt5$, the coupled coefficient, and the [rank correction](sparse/endpoint/README.md) of order $1/\log m$. The unbounded range of the coupled proof uses the Bhattacharjee–Bhattacharya scalar certificate.
- [Height and coordinate deletion](sparse/height.md) and the [optional mixed-integer model](sparse/milp/README.md) study additional structural restrictions. The proof checks require no commercial optimizer.
- [Density, determinants and uniform union roots](density/README.md) develops an alternative formulation via Möbius inversion.
- [Bounds above two fifths](above-two-fifths/README.md), [tensor consistency and capacity](tensor/README.md), and [inverse moments and marginal repair](inverse-moments/README.md) investigate the unrestricted frequency problem.
- [November manuscripts and certificates](november-2026/README.md) and [October sources](research/2026-10/README.md) include the earlier structural reductions, finite search, exact coupling and Bellman inequalities.
