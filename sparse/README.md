# Sparse union-closed families

The [finite results](../entropy/finite/README.md) give at least 101 members using the twelve-point theorem, or at least 135 using the reported fourteen-point theorem. The [entropy paper](../entropy/frankl_entropy.pdf) also gives $m\ge7n+2$ when $9\le\ln(m-n-1)\le40$ and $m\ge6n+2$ when $9\le\ln(m-n-1)\le106$. Both conclusions concern separating counterexamples.

Start with the [manuscript](frankl_sparse.pdf) or its [LaTeX source](frankl_sparse.tex) for the finite search, the independent-input argument and the first coupled bound. [The transfer argument](../entropy/transfer/README.md) gives $m>5.351290596n+1$ subject to the external prices and comparisons stated there. The [endpoint proof](Slim.md) sharpens the coupled coefficient in the manuscript. The [frequency argument](frequency/README.md) and [height argument](height.md) can be read independently.

Here $m$ counts members including the empty set when present, $n$ counts distinct nonzero incidence columns, and $p$ denotes the maximum frequency fraction. In the manuscript $q$ is a residual absence count. The residual size is $N=m-n-1$.

## Proofs and dependencies

| Result | Proof | Verification |
| --- | --- | --- |
| $`m>R_*n`$ for a counterexample, with $`R_*=5.269317422027741805\ldots`$ | [Endpoint proof](Slim.md). Uses independent inputs through $N=2^{54}$ and [BB](https://zenodo.org/records/23645724) in the unbounded range. | [Slim.cpp](Slim.cpp), [parameters](endpoint/parameters.py), [log](logs/slim.log) |
| $m>(1+2000000/468459)n$ | [Theorem 3](frankl_sparse.pdf) and [details](Sharp.md). Uses [Jiang](https://arxiv.org/abs/2609.08291) in the unbounded range. | [Sharp.cpp](Sharp.cpp), [log](logs/sharp.log) |
| $m>(3+\sqrt5)n$ | [Independent-input proof](Boundary.md) using [Chase–Lovett](https://arxiv.org/abs/2211.11689) | [Boundary.cpp](Boundary.cpp), [log](logs/boundary.log) |
| $m\ge135$ in general, $m\ge137$ for $n\le16$ and $m\ge143$ for $n=15$, assuming the fourteen-point theorem | [Rank counts and entropy](../entropy/finite/rank-entropy/frankl_rank_entropy.pdf) | [Proof guide and replay](../entropy/finite/rank-entropy/README.md) |
| $m\ge101$ using twelve elements, or $m\ge117$ using fourteen | [Two residual pairs](../entropy/finite/extended/finite_plus.md) | [Search coverage](../entropy/finite/README.md) |
| $m\ge97$ using twelve elements, or $m\ge113$ using fourteen | [Appendix C](../entropy/frankl_entropy.pdf) | [Full replay and inputs](../entropy/finite/README.md) |
| $m\ge95$, or $m\ge109$ with the additional fourteen-element result | [Theorem 1, part 1](frankl_sparse.pdf) | [finite.cpp](finite.cpp), [parallel launcher](parallel.py), [run records](logs/) |
| $p>0.4001$ for $`m\le30\,000`$ | [Two-coordinate rank test](frequency/README.md) using Chase–Lovett alone | [Exact arithmetic](frequency/check.py) |
| At least 21 members of sizes 3 to 5 for a separating counterexample on fifteen points, or 30 with the fourteen-point theorem | [Rank counts, pp. 10–11](../entropy/finite/rank-entropy/frankl_rank_entropy.pdf#page=10) | [Interval certificates](../entropy/finite/rank-entropy/intervals.txt) |
| Six-set restriction by the direct fiber argument | [Six-set intersections](Fibers15.md) | [fibers15.py](fibers15.py) |

All three linear results use the twelve-element theorem and the bound through 50 members from [Hu, Theorem 1](https://arxiv.org/pdf/1706.06167). The [fourteen-element report, page 6](https://www.dml.cz/manakin/bitstream/handle/10338.dmlcz/152929/PokrokyMFA_70-2025-1_1.pdf) is used for the stronger finite bounds and the count of 30 small members. These external ground-set computations are not reproduced here. See [the endpoint note](endpoint/README.md) for the exact weight, the rank improvement, the checks run on the BB scalar certificate and their scope. None of the linear coefficients is asserted optimal for Frankl’s problem.

## Short checks

Run in this directory with Python 3.10 or later and GCC with C++17 and signed 128-bit integer support. Leave assertions enabled.

```bash
sha256sum -c SHA256SUMS
bash check.sh
```

The [script](check.sh) runs the rational checks, compiles and executes the three linear verifiers with sanitizers, runs the six-point check and the model tests, checks the finite receipts and repeats the 107-member search for $16\le n\le54$. It uses a temporary build directory. The full finite replay is separate.

In the linear checks the exclusion tests use integer arithmetic. Floating-point estimates propose supporting lines, so the number of boxes can vary with the math library. The archived runs recorded 158,358 boxes for Boundary, 157,795 plus 62,852 for Sharp, and 218,711 plus 62,862 for Slim. The [receipt checker](check_logs.py) verifies coverage and totals from the stored files. An independent reproduction of the large computation requires the commands below.

## Reproduce the 95- and 109-member bounds

The following commands cover all cases needed for the two reported lower bounds. The two positional arguments to `parallel.py` are n and odd m.

```sh
set -eu
g++ -O3 -std=c++17 finite.cpp -o finite
./finite 13 14 27 93 5
./finite 15 53 31 105 5
./finite 16 54 107 107 5
python3 parallel.py 15 107 -j 16 --parts 16
```

The first command after compilation is only needed for the 95 result. The other commands cover the case $n\ge15$, automatically bounded above by $(m-1)/2$. The included 107-member run used four concurrent workers. On a 16-core CPU the launcher can use 16. Different shards partition the completed depth-three profiles by serial number. Repeat a command to reuse successful receipts from that executable. Keep one executable throughout a run. Do not assemble shards from different binaries. All 16 receipts are necessary and the launcher checks them before issuing a manifest.

The standalone positional arguments of `finite` are the smallest and largest n, the smallest odd m, the upper limit on m, and the maximum depth. Two optional arguments specify a zero-based shard number and the total number of shards. The supplied program supports $13\le n\le60$, $m\le120$ and depths 3 through 6. Exit code 0 and a final PASS indicate exclusion. Exit code 1 prints a surviving histogram, which need not be realizable. Exit code 2 means invalid bounds. A failure to complete is inconclusive.

For the additional searches through 115, use the [extended verifier and earlier checks](../entropy/finite/README.md). If a branch survives, the masks after `P=` are the residual counts in ascending integer-mask order. The columns are selected greedily. For a realization test place n, m and P in the format of `milp/example.json`, with the minimal and greedy flags enabled. See the [model instructions](milp/README.md) for LP generation, CPLEX XML or plain-text solution reading, and verification by direct set operations. Commercial solver runs are optional and are not part of the proofs. The example tests the input format and model size.

## Additional arguments

- [Directional witnesses and compression](../entropy/face-compression/compression.md) proves a sharp edge-count inequality, joint witness compression and moment tests, with a separate [recursive entropy and face-packing argument](../entropy/face-compression/recursive.md). The terminating structural alternative is open.

- The [directional estimates](../entropy/deletion/edge_entropy.md) give $\liminf m/n>12.295$ under the same two edge assumptions used in Appendix B.
- [Appendix B of the entropy paper](../entropy/asymptotic/proof.md) gives $\liminf m/n>12.29$ for sequences with $n\to\infty$, at least five pairs in every direction and at least two residual pairs in every direction. This uses stronger hypotheses than the arguments below.
- [Projection by unit edges](notes/edge_mixture.md) and [conditioning on edge directions](notes/edge_conditioned.md) give a stronger asymptotic restriction. For a sequence of separating counterexamples with $n\to\infty$, $m/n\to c<\infty$ and a residual edge in a fraction of directions tending to one, the second argument gives $c>7.1$. The edge hypothesis is essential to this deduction.
- [Height and matching counts](height.md) gives necessary conditions for a smallest counterexample with a fixed height cap. The [MILP](milp/README.md) includes the height option and the stronger matching bounds. It can also be used without minimality.
- [The gluing criterion](notes/glue.md) gives a necessary condition if the infimum of the maximum frequency is attained below one half. Attainment remains open here.

The powers and padding argument on the [first page of the manuscript](frankl_sparse.pdf) explains why a bound $m>n f(n)$ with $f(n)\to\infty$ for all sufficiently large $n$ would imply the full conjecture.
