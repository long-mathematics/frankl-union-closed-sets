# A universal frequency bound by resampling one parent

[Fixed-parent inequality](fixed.md) · [Very small entropies](small.md) · [Certificate](weights.txt.gz) · [Verifier](../check.cpp) · [Replay](verified.txt) · [Research log](../../../../ongoing.md)

**Computer-assisted research draft for independent review, 13 December 2026.** In every finite union-closed family of distinct finite sets with nonempty union, some element belongs to a fraction of the sets strictly greater than
$$
 \boxed{\displaystyle\frac{4634444101}{11535000000}>0.40177235379.}
$$
This improves the [previous bound](../ordered/) by about $0.0000918$. It leaves both $0.425$ and Frankl's conjecture open.

When two independent sets $A,B$ have union $G$, the conditional law of $B$ given $A,G$ retains randomness on points already covered by $A$. Draw $B'$ independently from this conditional law, allowing a shared binary signal as well, and form $U=B\cup B'$. Keeping $A$ fixed forces $B,B'$ to agree on each point outside $A$. The proof combines that constraint with a bound for the information $G$ gives about $A$. A two-dimensional identity verifies all the signal comparisons for the new experiment at once.

We use this experiment together with two earlier ones. The earlier entropy and resampling estimates build on [Mira's manuscript](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex). The [two-experiment argument](../proof.md) gives the exact hypotheses and parameter changes, and the [Gram comparison](../gram/) gives the interpolation and transfer between their first-pair laws.

## 1. The entropy estimate

For a random row $X$ on a finite ground set, use the bit $1$ for **omission**. A union multiplies the omission bits. Suppose each bit has probability $q$ of one. In any fixed order, let $\mu_i$ be the law of the conditional omission probability given the earlier bits in $X$. Put $e_i=\int h\,d\mu_i$ with natural logs, so $\sum_i e_i=H(X)$. Write
$$
\begin{aligned}
 q&=59823200/10^8,\qquad \kappa_0=191/250,\qquad \kappa_1=17/20,\\
 s&=16/1000,\qquad t=26/1000,\qquad \epsilon=1/50000,\\
 D&=1+\kappa_0+s(1+\kappa_1)+2t=2307/1250 .
\end{aligned}
$$

Use the first pairs, posterior pairs, signals and output unions $G_b,U_b$ of [§§1–2 of the two-experiment proof](../proof.md#1-coupling-the-first-pair). One pair has independent parents. The other uses the same positive semidefinite coupling with pivot $0.62$ and correlations $0,0.115,0.22$ on the same entropy ranges as there. Write $S_{b,i}=L_{b,i}+\kappa_b R_{b,i}$ for its scores. We have
$$
 H(U_b)+\kappa_b H(G_b)\ge\sum_i S_{b,i}.
$$
The [new experiment](fixed.md) gives scores $S_{*,i}$ with $H(U)+H(G)\ge\sum_i S_{*,i}$. Below we prove
$$
        S_{0,i}+s S_{1,i}+t S_{*,i}\ge (D+\epsilon)e_i.               \tag{1}
$$
In particular the weighted sum of the six output entropies is at least $(D+\epsilon)H(X)$. The coefficients of these entropies sum to $D$.

## 2. Checking (1)

At a given coordinate abbreviate $e=e_i$, $\mu=\mu_i$. We have $e\le h(q)\le0.674$. All choices of ranges and grids can be made before drawing the rows. At a boundary use either adjacent closed comparison with all its associated choices.

**Up to $1/8000$.** The [small-entropy argument](small.md) uses an additional square at very high omission forecasts. Together with $S_{*,i}\ge2.618 q e$ it proves (1) with surplus at least $(13185993/31250000000)e$. Its [checker](check.py) uses rational arithmetic.

**Above $1/8000$.** Use the scores $J_0,J_1$ from [§4 of the two-experiment proof](../proof.md#4-the-two-comparisons-on-rectangles), and the functions $C,K$ from the [Gram comparison](../gram/#a-comparison-with-two-gram-matrices). Here $K$ denotes the positive semidefinite correction. Write $B$ for the comparison polynomial including its zero-mean or nonnegative corrections as specified in that proof. Whenever the full fixed-parent comparison is used, write $P$ for its [symmetric kernel](fixed.md#3-corner-tests). We check
$$
  J_1\ge C,\qquad J_0+s C+tP\ge B+K,\qquad
  \mathbb E_{\mu\otimes\mu}B\ge (D+\epsilon)e.                       \tag{2}
$$
The second experiment has joint forecast law $\nu$ with $\mathbb E_\nu C\ge\mathbb E_{\mu\otimes\mu} C$. The other two estimates use independent forecasts. Thus (2), $\mathbb E_{\mu\otimes\mu}K\ge0$ and the score estimates imply (1). In particular there is no independence assumption on forecasts after conditioning on the union.

* From $1/8000$ to $0.366$, keep (8) of the two-experiment proof, with a scalar transfer feature and $K=0$. Use 25 intervals of the auxiliary mean $\int\sigma\,d\mu$ ending at $0.39$, since $0.9(0.366)+0.1q\le0.39$. Below auxiliary mean $0.18$ omit $tP$ from (2) and lower the required expected polynomial value by $2.618tqe$, using the elementary bound in [§1 of the fixed-parent argument](fixed.md#1-the-two-entropy-accounts). The coefficient of $h(x)$ in $B$ is bounded above by $\kappa_0+3/4$ in this case. In the ranges using $P$ the cap is $\kappa_0+3/4+3t/2$.
* From $0.366$ to $0.674$, use (9) of that proof. For each rectangle the first price in (10) is the corner minimum of $J_0+sC+tP-B-K$, and the second is that of $J_1-C$. The coefficient cap in $B$ is now $2\kappa_0+3t/2$. The two original rescalings and all pairwise norm tests are unchanged.

Indeed, $P$ is $3(h(x)+h(y))/2$ plus the minimum of separately affine functions on each rectangle. The changed caps therefore give exactly the separate concavity needed for the same corner tests. The additional kernel requires no pairwise norm search. The endpoint checks in the mean variables apply as before. The high-entropy comparison here uses no charges for ordering the points.

## 3. Passing to a family

Adjoin the empty row if necessary, so the enlarged family has size $N\ge2$ and no frequency has increased. Suppose the original maximum frequency is at most $(1-q)(D+\epsilon)/D$. Take the uniform law on the enlarged family with probability $r=D/(D+\epsilon)$ and use the empty set otherwise. The resulting row $Y$ has omission probabilities $q_i\ge q$ and entropy strictly greater than $r\ln N$ by strict concavity.

For $a$ independent copies of $Y$, use the common mask from [the single-experiment proof](../../proof.md#1-the-entropy-statement-and-its-consequence). On the enlarged ground set use bits of **membership**
$$
            Y_{ji}\vee Z_{ik},\qquad 1\le j\le a,\quad 1\le k\le b,
$$
with independent mask bits $Z_{ik}$, independent of the rows, that vanish with probability $q/q_i$. Their OR with the row bit gives the required common omission probability $q$. Varying the rows over the enlarged family and the mask over its full cube gives a union-closed family of size at most $N^a2^{nb}$, where $n$ is the original number of points. Given the mask, the rows are recoverable if every point has a zero among its mask bits. The probability of this event is at least $1-n(1-q)^b$.

Apply the summed entropy estimate to this law and bound each output entropy by the log of the enlarged support bound. This gives
$$
 D(a\ln N+nb\ln2)\ge(D+\epsilon)(1-n(1-q)^b)aH(Y).
$$
Divide by $a$ and let first $a$ and then $b$ tend to infinity. The result contradicts $H(Y)>r\ln N$. This proves the strict threshold $(1-q)(D+\epsilon)/D$ claimed above.

## 4. Reproduction

The search used Gurobi for the linear programs. Verification uses [rational comparisons](checked.txt) for the first range and a [compressed integer certificate](weights.txt.gz) for the other ranges. From this directory run with Python 3.10 or later, gzip and GCC supporting C++20 and OpenMP.

~~~sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -IB check.py > "$tmp/tiny"
diff -u checked.txt "$tmp/tiny"
gzip -dc weights.txt.gz > "$tmp/weights"
sha256sum "$tmp/weights"
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -fopenmp -DANCHOR_CERTIFICATE \
    -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all \
    ../check.cpp -o "$tmp/check"
OMP_NUM_THREADS=12 "$tmp/check" < "$tmp/weights" > "$tmp/result"
diff -u verified.txt "$tmp/result"
~~~

The uncompressed SHA-256 digest is

~~~text
cefb644283cb05d183e19a1bb5edc43c25e6f661cb052e3d61457f8186d844dd
~~~

The [integer replay](verified.txt) covers 1,193,500 low-entropy corners per original experiment and 104,963,546 pairs of rectangles in total for larger entropies. The [fixed-parent code](anchor.hpp) uses the interval primitives of [the shared verifier](../check.cpp). It tests all union-forecast chords at every applicable corner. Floating point calculations propose trial weights. Their validity and all acceptance tests use integer bounds.

The format extends the [Gram certificate](../gram/#reproduction) with one predictor table after the low-entropy knots, and a table after each higher-entropy Gram record. Each table starts with the two counts of initial forecast intervals used for the signal, the tilt in units of $2^{-40}$ and a grid for the chords in units of $10^{-8}$. In chord order, for every fixed-parent forecast interval, read the two radii and the predictor in units of $2^{-40}$. All other grids and coefficients retain their earlier scales.

GCC 15.2 with OpenMP and Clang 21.1 without OpenMP gave identical logs under the indicated sanitizers. They execute the same checker. The three earlier certificate modes also reproduced their saved logs with GCC.
