# Reweighting the two unions in conditional resampling

[Proof](proof.md) · [Integer checker](check.cpp) · [Rational data](weights.txt) · [Replay output](verified.txt) · [Research log](../../ongoing.md)

**Draft of 12 December 2026.** Every finite union-closed family with nonempty union has a point in strictly more than **0.4012502** of its members. No size, height or generator hypothesis is used. This is a computer-assisted argument awaiting independent review. It does not reach 0.425 or settle Frankl's conjecture.

Mira's [12 December paper](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex) obtains $>0.4010002$ by combining the entropy of an independent union with the entropy of a union across two resampled pairs. We keep the four orientations and the signal. The price of the independent union changes from $4/5$ to $39/50$. This changes both the low-entropy curvature constraint and the exponent in the large-entropy norm. The table proves a common gain of $10^{-6}$ times input entropy at omission probability $479/800$. The [proof](proof.md) states the analytic inputs explicitly. The only external mathematical dependencies specific to this method are in [§3](proof.md#3-small-conditional-entropy).

## Replay

From this directory, with GCC and a 64-bit target supporting signed 128-bit integers, run

```sh
g++ -std=c++20 -O3 -Wall -Wextra -fopenmp \
  -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all \
  check.cpp -o /tmp/check-frankl-resampling
OMP_NUM_THREADS=6 /tmp/check-frankl-resampling < weights.txt
```

Omit `-fopenmp` for a serial build. We replayed with GCC 15.2.0 and Clang 21.1.8 (serial) under the sanitizers above. The final `PASS` requires all the checks below. No optimizer, external data or network connection is needed.

| Entropy interval | Planes | Rectangles per plane | Comparison count |
| --- | ---: | ---: | ---: |
| $[0.001,0.35]$ | 17 | 6,786 | 461,448 corners |
| $[0.35,0.445]$ | 10 | 3,655 | 6,681,340 pairs |
| $[0.445,0.57]$ | 11 | 2,211 | 2,445,366 pairs |
| $[0.57,0.674]$ | 12 | 2,278 | 2,595,781 pairs |

The first 0.001 of the entropy range is covered analytically. For entropy from 0.001 to 0.35, the 17 planes partition the mean of $\sigma$. The other planes partition entropy itself. Each pair comparison simultaneously covers all planes of the block by taking the minimum of their price sums. Self-pairs are included.

## What is checked

* `weights.txt` is whitespace-delimited integer data, SHA-256 `2bd93053c14a0390b4e03048c25963616427b9e8db426ad195b3b14725366d58`. All grids and index lists begin with their lengths. Grid coordinates, $\sigma$ values and the first three entries of each small-entropy plane use denominator $10^8$. Polynomial coefficients and knot values use denominator $10^{10}$.
* First come the small-entropy grid, $\sigma$ values, interior knot indices (zero-based), and number of planes. Each plane stores the two endpoints, $\lambda$, six polynomial coefficients, four $\sigma$ coefficients and the interior values of $V$.
* The remaining data start with the number of blocks. Each block gives a grid and a count of planes. Each plane gives its endpoints in thousandths, an interior knot index list, six polynomial coefficients and the interior values of $W,V_+,V_-$ in that order. All functions specified on interior knots extend linearly with endpoint values zero.
* Each block ends with rows in order $0\le j\le i$, increasing $i$ first as the outer loop. These give four positive trial weights, the signal cut, amplitude and feature. The denominators are $2^{40}$ for the first five entries, 8 for amplitude and 100 for the feature.
* The interval unit is $2^{-45}$. Each logarithm is reduced by an exact power of two, then split at the preceding multiple of $1/4096$ on $[1,2]$. The table uses 20 terms of $2\operatorname{atanh}(v)$ with $v\le1/3$, plus one unit for the tail. For the residual $v\le1/8192$, the upper allowance of 45 units includes truncation to the first term and downward rounding. Square roots use integer bisection. Signal overlap coefficients are rounded upward before taking logs.
* Floating point supplies only trial priors. Any trial must pass the rational domain and interval comparisons. A change of compiler or math library may change a proposed value or subdivision. Only a successful complete run certifies the table. The code stops on a failed inequality, an invalid input, a missing interval or a depth limit.

## How the table was found

The [earlier stage-price calculation](../../../above-two-fifths/kernel_strengthening/stage_price_refinement.md) suggested varying the relative cost of the two entropy estimates. Here the cost also enters the norm itself. We used the grids, trial rules, signal shapes, small-entropy auxiliary function and starting parameters in Mira's [small-entropy](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/code/verify_orient.cpp) and [adaptive](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/code/verify_adaptive.cpp) certificates. We refined the middle range, including a denser first grid, and refitted all the supporting inequalities. The present verifier reads the trial weights from the data file and recomputes the bounds.

For fixed cells, write $J_{I,a}$ for a corner score and $B_{I,a}$ for a candidate plane at that corner. If $M_{IJ}$ bounds $2\kappa\log N$ from above, all the constraints

```math
 B_{I,a}+B_{J,b}\le J_{I,a}+J_{J,b}-M_{IJ}
```

are linear. Start with self-pairs. For a candidate solution, find the smallest residual $J-B$ on each cell and look for a partner that violates the displayed comparison. Add the offending corners and solve again. Use nonnegative values for both parts of $V$ so that its mean correction is linear even before the signs are known. We used Gurobi to maximize the surplus over $(1+\kappa)e$, adjusted the constant terms to leave room for rounding, and checked the exported rational coefficients from scratch. The search results and optimizer tolerances play no part in accepting the certificate.

Mira's [local obstruction](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/manuscripts/local-resampling-limit.md) applies at membership 0.40162 to a coordinatewise comparison of this kind. It puts no such limit on a comparison using information from other coordinates.
