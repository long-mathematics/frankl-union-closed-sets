# Combining independent and dependent pairs

[Proof](proof.md) · [Small-entropy check](tiny.py) · [Integer verifier](check.cpp) · [Certificate](weights.txt) · [Replay](verified.txt) · [Research log](../../../ongoing.md)

**Research draft for independent review, 12 December 2026.** Every finite union-closed family with nonempty union has an element in strictly more than **0.4016611** of its members. The exact threshold in the proof is $20083\cdot360941/(50000\cdot360940)$. The argument has no size or generator hypothesis. The target of 0.425 and Frankl's conjecture remain open.

A [later certificate with two Gram matrices](gram/) increases the bound to **0.4016763556**. The commands below still replay the original certificate.

## Why a second experiment helps

In Mira's [conditional resampling argument](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex), each coordinate starts with the two omission probabilities predicted from the past of two independent rows. Mira gives a [local obstruction at 0.40162](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/manuscripts/local-resampling-limit.md) for that first-pair law. The [previous certificate](../README.md) reached 0.4015606 with it.

We run the original experiment alongside one whose first two rows share some randomness. A [controlled coupling](../../../../above-two-fifths/kernel_strengthening/latent_pool_coupling.md) makes the joint law of the two forecasts positive semidefinite at every coordinate. Consequently the average of $c(x)+c(y)+v(x)v(y)$ is at least its average for independent forecasts with the same marginals. We first lower-bound the dependent experiment by such a function, then add a small multiple of this lower bound to the independent estimate. The two experiments can compensate for each other's losses. The [proof](proof.md) gives the comparison in §2 and identifies the analytic lemmas used from Mira's paper. The [alignment calculation](../alignment.md) is separate.

## Reproduction

From this directory, using Python 3 and a C++20 compiler with signed 128-bit integers, run

~~~sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum weights.txt
python3 -IB tiny.py > "$tmp/tiny.txt"
diff -u tiny.txt "$tmp/tiny.txt"
g++ -std=c++20 -Wall -Wextra -O3 -fopenmp \
  -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all \
  check.cpp -o "$tmp/check"
OMP_NUM_THREADS=6 "$tmp/check" < weights.txt > "$tmp/replay.txt"
diff -u verified.txt "$tmp/replay.txt"
~~~

The SHA-256 of [weights.txt](weights.txt) is
~~~text
f54baf1222a616656fc5529d70a16731f463694f5723c368a92aca28dc4a56bb
~~~

We used GCC 15.2.0 with OpenMP and Clang 21.1.8 without the OpenMP flag. Both replays used the indicated sanitizers. The checker uses floating point only to propose trials. A different implementation of the math library could change the number of subdivisions. A complete run ending in `PASS` certifies the inequalities. The Python program checks the elementary constant bounds and 117 rational intervals for $0\le e\le 1/4000$. The C++ program covers the remaining ranges in the table. Neither needs a solver or a network connection.

| Entropy $e$ | Coupling $\rho$ in experiment 1 | Planes | Rectangles | Checks per experiment |
| --- | ---: | ---: | ---: | ---: |
| $[0.00025,0.366]$ | 0 | 23 | 11,935 | 1,098,020 corners |
| $[0.366,0.48]$ | 0 | 8 | 6,216 | 19,322,436 pairs |
| $[0.48,0.53]$ | 0 | 5 | 4,095 | 8,386,560 pairs |
| $[0.53,0.57]$ | $23/200$ | 4 | 3,081 | 4,747,821 pairs |
| $[0.57,0.674]$ | $11/50$ | 17 | 6,328 | 20,024,956 pairs |

The first row partitions the mean of $\sigma$, and subsequent rows partition $e$. Each pair check covers all planes of its block. Across both experiments there are **104,963,546** comparisons of pairs of rectangles, including self-pairs. A step with $\rho=0$ can still have dependent forecasts because of earlier steps.

## Certificate format

The file contains whitespace-separated integers. Lists of grid points, auxiliary values $\sigma$ and knot indices start with their lengths. Indices are zero-based. Coordinates, $\sigma$, $\rho$ and the two range endpoints and $\lambda$ for the low-entropy planes have denominator $10^8$. Polynomial coefficients and values of interpolated functions have denominator $10^{10}$.

* The first section gives the low-entropy grid, $\sigma$, interior knot indices and plane count. Each plane gives its range endpoints and $\lambda$, six coefficients of $P$, four coefficients involving $\sigma$, the interior values of $V$, and then $c$ and $v$ on **all** nodes, in that order.
* Next comes the number of higher-entropy blocks. Each block starts with a grid, $\rho$ and a plane count. Each plane gives its endpoints in thousandths, $c$ and $v$ on all nodes, interior knot indices, six coefficients of $P$, then $W,V_+,V_-$ on the interior knots. Functions given on interior knots have value zero at both endpoints.
* Each block ends with one set of rectangle trials for each experiment in order 0, 1. For each successive interval $i$ the inner index runs from $j=0$ through $i$. A row gives four positive weights, signal cut, signal amplitude and feature. The first five entries have denominator $2^{40}$, the amplitude has denominator 1,024 and the feature has denominator 100. The amplitude in the signal density is a separate parameter from the coupling $\rho$.
* The [interval arithmetic](../README.md#what-is-checked) uses units of $2^{-45}$. Both comparisons in (4) of the proof have their own price for every rectangle and plane. Both norm tests use outward rounding.

## Finding the comparison

We fitted the vectors using the [diagonal scaling](../README.md#diagonal-scaling) for each label law. To choose a feature for a higher-entropy interval we used the two possible forecasts $0,a$ with $qh(a)/a$ equal to the interval center. Round $a$ to a nearby grid point. Let $T$ be a preliminary score table for experiment 1 after subtracting estimated costs of comparisons with the same rectangle and with rectangles touching $(a,a)$. A rank-one approximation matching the columns at $0$ and $a$ suggests

$$
 w=\sqrt{T(a,a)+T(0,0)-2T(a,0)},\qquad
 v(x)=\frac{T(x,a)-T(x,0)+T(0,0)-T(a,0)}{w}
$$

when $w$ is real and positive. One can instead use the zero feature if the expression is degenerate. Once $v$ is fixed, the unknowns $c$ and the coefficients of the lower bound $B$ enter the two sets of inequalities linearly. We used Gurobi to fit them jointly, adding violated rectangle comparisons and preserving bounds on the other comparisons as in the [single-experiment search](../README.md#how-the-table-was-found). The discovery procedure and the optimizer's numerical tolerances are independent of certificate acceptance.
