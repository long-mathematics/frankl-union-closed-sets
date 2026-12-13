# Gram matrices in the resampling inequality

[Two-experiment proof](../proof.md) · [Certificate](weights.txt) · [Verifier](../check.cpp) · [Replay](verified.txt) · [Research log](../../../../ongoing.md)

**Computer-assisted research draft, 12 December 2026.** In every finite union-closed family of distinct finite sets with nonempty union, some point belongs to a fraction of the members strictly greater than
$$
 \boxed{\frac{28996212761163}{72188000000000}>0.4016763556.}
$$
The increase over the [previous certificate](../README.md) is $1100349163/72188000000000$, about $0.00001524$. The argument uses the analytic estimates of [Mira's resampling paper](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex) as detailed in the [single-experiment proof](../../proof.md). It awaits independent review. The target of $0.425$ remains open here. A [limit on local resampling comparisons](limits.md) explains why adding further Gram directions alone cannot reach it in this model.

## A comparison with two Gram matrices

Keep the notation and construction of the [two-experiment proof](../proof.md). The omission forecast has law $\mu$, mean $q$ and mean binary entropy $e$ in nats. The independent pair has forecast law $\mu^{\otimes2}$. The second pair has forecast law $\nu$ with the same marginals and
$\mathbb E_\nu f(x)f(y)\ge(\mathbb E_\mu f)^2$
for every real function $f$ by the history induction in §1 of that proof.

The [overlap calculation for upper subfamilies](../../../../full-conjecture/union-products/upper/overlap.md) suggests keeping an entire Gram matrix when passing to averages. Here the indices are forecast values. We can choose the vectors freely, without identifying a forecast with an upper family. On each entropy interval take
$$
 C(x,y)=c(x)+c(y)+\langle v(x),v(y)\rangle,\qquad
 K(x,y)=\langle u(x),u(y)\rangle .
$$
Replace the two comparisons in (4) of the two-experiment proof by
$$
 J_1\ge C,\qquad J_0+sC\ge B+K. \tag{1}
$$
In particular $K$ may be negative at some pairs. The averaged estimate follows from the identity
$$
\begin{aligned}
 \mathbb E_{\mu^{\otimes2}}J_0+s\mathbb E_\nu J_1-\mathbb E_{\mu^{\otimes2}}B
 &=\mathbb E_{\mu^{\otimes2}}(J_0+sC-B-K)+s\mathbb E_\nu(J_1-C)\\
 &\quad+\|\mathbb E_\mu u\|^2+
 s\left(\mathbb E_\nu\langle v(x),v(y)\rangle-\|\mathbb E_\mu v\|^2\right).
\end{aligned}
$$
Every term on the right is nonnegative. The last one uses the history inequality on each component of $v$. This allows both a higher rank in the transfer and an additional correction entirely within the independent experiment.

## Proof of the bound

Use
$$
 q=59832370/10^8,\quad \epsilon=25/10^8,\quad
 \kappa_0=191/250,\quad \kappa_1=17/20,\quad s=11/500,\quad
 D=1+\kappa_0+s(1+\kappa_1)=18047/10000 .
$$
The coupling, signal rules, intervals and entropy accounting in §§1–2 of the [two-experiment proof](../proof.md) are unchanged. It suffices to establish its inequality (5) at each coordinate.

* For $0\le e\le1/4000$, use §3 with the displayed $q,\epsilon$. The [rational calculation](check.py) checks all the constant comparisons and 117 intervals in that argument. The final surplus $2q(\kappa_0+3/4)-25/4000-D-\epsilon$ is $30231/39062500>0$.
* For $1/4000\le e\le0.366$, apply §4 with the new low-entropy planes, scalar $v$ and zero $K$. The inequality $0.9e+0.1q\le0.39$ still holds. The verifier checks the mean, curvature and corners of both comparisons.
* For $0.366\le e\le0.674$, use (9) of §4 and (1) above. Interpolate every component of $u,v$ and the function $c$ linearly between nodes. With one forecast fixed both kernels are affine on every grid interval. Thus the same separate concavity argument applies to both differences in (1), including rectangles meeting the coupling kink. In (10) use the corner minimum of $J_0+sC-B-K$ for the first price, and that of $J_1-C$ for the second. The exponential rescaling in §4 works verbatim with these prices. The verifier checks all pairs of rectangles within each block for each experiment. It also checks the mean bound on $B$ and $h(q)\le0.674$.

The identity above now gives the required comparison after averaging. Summing over the coordinates gives
$$
 H(U_0)+\kappa_0H(G_0)+s\big(H(U_1)+\kappa_1H(G_1)\big)
 \ge (D+\epsilon)H(X).
$$
Each output is a union. Apply the empty-row mixture with uniform weight $D/(D+\epsilon)$ and the common mask from §5 of the two-experiment proof. Strict concavity at that mixture gives the strict family threshold $(1-q)(D+\epsilon)/D$ displayed above. No restriction on family size, height or generators enters.

## Finding the vectors

We refitted the comparison functions and used the following additional columns in three intervals. The counts are numbers of tabulated vector components, without any assertion of linear independence.

| Entropy interval | Components of $u$ | Components of $v$ |
| --- | ---: | ---: |
| $[0.480,0.490]$ | 10 | 9 |
| $[0.595,0.600]$ | 13 | 15 |
| $[0.600,0.605]$ | 14 | 13 |

Elsewhere the counts are zero and one. The previous proof allowed multiple transfer components in principle. Our search also optimizes the independent correction, which has a different sign pattern in the constraints.

For fixed trial vectors, a pair constraint on the sum of two corner minima can be imposed at all pairs of corners. Write the constraints with the variable terms on the left, bounded above. A new vector of node values $f$ then contributes $ff^\top$ to experiment 0 for a component of $u$, or $(-sff^\top,ff^\top)$ in experiments 0 and 1 for a component of $v$. These additions have nonnegative coefficients that can be absorbed into the vectors by taking square roots.

For each experiment $b$, accumulate the nonnegative dual multipliers of the active inequalities in a matrix $M_b$ indexed by pairs of forecast nodes. Each occurrence of a corner contributes its multiplier, including both occurrences for a pair constraint. Symmetrize the matrices. The dual costs of the two possible new columns are
$$
 f^\top M_0 f,\qquad f^\top(M_1-sM_0)f .
$$
So negative eigenvalues supply candidate directions. We alternated adding such directions and separating violated rectangle comparisons. The numerical search used Gurobi. The proof uses only the rounded rational certificate and does not need optimality, eigenvalue accuracy or solver output. The reported increase includes the refitting of the other functions as well.

## Reproduction

From this directory run

~~~sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum weights.txt
python3 -IB check.py > "$tmp/constants"
diff -u checked.txt "$tmp/constants"
g++ -std=c++20 -Wall -Wextra -O3 -fopenmp -DGRAM_CERTIFICATE \
  -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all \
  ../check.cpp -o "$tmp/check"
OMP_NUM_THREADS=7 "$tmp/check" < weights.txt > "$tmp/replay"
diff -u verified.txt "$tmp/replay"
~~~

SHA-256 of [weights.txt](weights.txt)

~~~text
477c96d5b1e9e74bd345e30ad308cc42dd1b040981444050d59f169fd82ba613
~~~

The [previous file format](../README.md#certificate-format) changes only in the higher-entropy planes. After the node values of $c$, read the component count of $u$ followed by one row of node values per component, then the count and rows for $v$, all values with denominator $10^{10}$. Continue at the interior knot indices. Compiling without the flag retains the earlier constants and format.

GCC 15.2 with OpenMP and Clang 21.1 without OpenMP gave identical output with the indicated sanitizers. The [integer replay](verified.txt) covers 1,098,020 low-entropy corners per experiment and 104,963,546 higher-entropy pairs of rectangles in total. Floating point suggests trial values only. The interval tests decide the inequalities with outward rounding. The [small-entropy calculation](checked.txt) uses exact fractions.
