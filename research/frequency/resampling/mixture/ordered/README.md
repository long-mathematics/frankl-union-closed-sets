# Ordering the coordinates in the resampling proof

[Hexagon 2612.01607v1](https://hexagonmath.org/2612.01607v1) · [Paper](manuscript/frankl-frequency.pdf) · [LaTeX](manuscript/main.tex)

[Projection inequality](projection.md) · [Gram comparison](../gram/) · [Underlying experiments](../proof.md) · [Certificate](weights.txt) · [Verifier](../check.cpp) · [Output](verified.txt) · [Research log](../../../../ongoing.md)

**Computer-assisted proof, 13 December 2026.** Some point in every finite union-closed family of distinct finite sets with nonempty union belongs to a fraction of the members strictly greater than
$$
 \boxed{\displaystyle \frac{1935227827741}{4817828000000}>0.40168055558.}
$$
The increase over the [previous bound](../gram/) is about $0.00000420$. The difference in the argument is that difficult forecast laws on a stretch of coordinates can force entropy to remain in later coordinates. We use this restriction in two entropy ranges and change the mixture of the two experiments. The calculation relies on the same analytic estimates of [Mira's paper](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex) as the earlier proof. It awaits independent review. The target $0.425$ and the conjecture remain open.

## 1. A comparison that uses more than one coordinate

Use natural logs. Let $X$ have any law supported on a nonempty finite union-closed family $F$ with common omission probability $q$ at every point. Let $\Delta=\ln|F|-H(X)$. Use the deterministic order of [the projection inequality](projection.md). At each step select a remaining coordinate of highest conditional entropy, averaging over the past before making the choice. Write $x_i$ for the random omission forecast given that past, and $e_i=\mathbb E h(x_i)$.

Keep the two experiments $b=0,1$ of [the two-experiment proof, §§1–2](../proof.md). Their first pairs are respectively independent and positively correlated by the prescribed bit coupling. In each, $G_b$ is the first union and $U_b$ is the cross-union with a posterior copy. Keep the same coupling ranges, signals, prices $\kappa_0=191/250$, $\kappa_1=17/20$ and local scores $L_{b,i},R_{b,i}$, with the [two Gram matrices](../gram/#a-comparison-with-two-gram-matrices). Use
$$
 q=59831950/10^8,\quad s=23/1000,\quad \epsilon=25/10^8,\qquad
 D=1+\kappa_0+s(1+\kappa_1).
$$
Put $J_i=L_{0,i}+\kappa_0R_{0,i}+s(L_{1,i}+\kappa_1 R_{1,i})$. By the chain rule estimate there,
$$
 H(U_0)+\kappa_0H(G_0)+s(H(U_1)+\kappa_1H(G_1))\ \ge\ \sum_i J_i.       \tag{1}
$$

Use the following two intervals. All entries are exact.

| Lower endpoint $l$ | Upper endpoint $r$ | $\rho$ | Peak $c$ | Multiplier $w$ |
| ---: | ---: | ---: | ---: | ---: |
| 0.580 | 0.605 | 0.60 | 0.65 | 0.000038 |
| 0.470 | 0.490 | 0.46 | 0.72 | 0.000245 |

For each interval $I=[l,r)$ define
$$
 B_I(i)=
 \begin{cases}
 0 & e_i\ge r,\\
 w(r-e_i-\mathbb E\phi_I(x_i)) & l\le e_i<r,\\
 w\rho\,e_i & e_i<l .
 \end{cases}
$$
Here $\phi_I$ is the piecewise linear lower bound for $g_\rho$ in [§3 of the projection proof](projection.md#3-a-lower-bound-compatible-with-linear-interpolation). Use the first mesh point at or above $(c+1/2)/2$ as the start of the rising segment. One may use a different mesh at different steps.

The $e_i$ are nonincreasing. The indices in an interval therefore form a consecutive stretch when nonempty, and those with $e_i<l$ are precisely the subsequent indices. Equation (1) of the projection proof gives
$$
             \sum_i B_I(i)\ge -w\rho\,\Delta .                         \tag{2}
$$
If the stretch is empty the sum is already nonnegative. Let $B=\sum_I w\rho=271/2000000$.

The certificate establishes
$$
             J_i\ \ge\ (D+\epsilon)e_i+\sum_I B_I(i).                 \tag{3}
$$
This allows the score to fall below $(D+\epsilon)e_i$ at individual coordinates. Combining (1)–(3) and using union closure on all four outputs gives
$$
 D\ln|F|\ge(D+\epsilon)H(X)-B\Delta,\qquad
 (D+B)\ln|F|\ge(D+B+\epsilon)H(X).                                   \tag{4}
$$

## 2. Returning to a uniform family

We include the reduction because (4) involves the family size in addition to the input entropy. Adjoin the empty row to an arbitrary family if needed. The resulting size $N$ is at least two. Suppose the maximum frequency in the original family is at most $(1-q)(D+B+\epsilon)/(D+B)$. This still holds after adjoining the empty row.

Set $\alpha=(D+B)/(D+B+\epsilon)$. Draw a uniform row of the enlarged family with probability $\alpha$, otherwise use the empty row. The new law $Y$ has omission probabilities $q_i\ge q$ and entropy **strictly** above $\alpha\ln N$ by strict concavity.

Use the common mask of [the single-experiment reduction](../../proof.md#1-the-entropy-statement-and-its-consequence). On $a$ independent rows $Y_j$ and an independent array of bits $Z_{it}$, $1\le t\le b$, with zero probabilities $q/q_i$, form the row with bits
$$
 Y_{ji}\vee Z_{it}\qquad (1\le j\le a,\ i\in V,\ 1\le t\le b).
$$
Its omission probabilities equal $q$. Varying the inputs over their families and the masks over the full cube gives a union-closed family of size at most $N^a 2^{b|V|}$. Conditioned on the mask, the input rows are recoverable if every $i$ has at least one zero mask bit. This occurs with probability at least $1-|V|(1-q)^b$. Thus (4) implies
$$
 (D+B)(a\ln N+b|V|\ln 2)
 \ge (D+B+\epsilon)(1-|V|(1-q)^b)aH(Y).
$$
Divide by $a$ and let first $a$ and then $b$ tend to infinity. This contradicts $H(Y)>\alpha\ln N$. The resulting threshold is the displayed fraction.

## 3. Establishing the local comparisons

**Very small entropy.** For $0\le e\le1/4000$, use the two-square argument of [§3 of the two-experiment proof](../proof.md#3-very-small-conditional-entropy) with the present $s,q$ and with $22/5$ in place of $5$ as the bound on $f(x)/h(x)$. To detail the change, $\alpha_0=\kappa_0+3/4$, $\alpha_1=\kappa_1+3/4$, and $u=2.7,v=2.1$ as there. The first coefficient $\sqrt{(1+u^2+v^2)\alpha_0}$ is less than $4.39$. The same lower bounds $u\sqrt\eta>2.65$ and $v\sqrt{s\alpha_1/\ln 2}>0.472$ hold. On the region $x>0.9$, $t=\ln(1/(1-x))$, the needed estimate is
$$
 \frac{1.18\exp(t/2)}{t+0.9}
       \left(1.74-0.472\sqrt{t+0.1}\right)_+\le22/5.
$$
The [rational checker](check.py) checks this on the 117 intervals from $2.3$ to $14$ using the same upper bound for the exponential and lower endpoints for the two other terms. The positive part vanishes thereafter. Hence $J_i\ge2q\alpha_0 e_i-(22/5)^2e_i^2$. After subtracting $D+B+\epsilon$ the surplus per unit of positive entropy is at least $5803/31250000$, proving (3).

**From $1/4000$ to $0.366$.** The low-entropy calculation of [§4 of that proof](../proof.md#4-the-two-comparisons-on-rectangles) now uses 25 planes, with two additional subdivisions near zero in the auxiliary variable. The inequality $0.9(0.366)+0.1q\le0.39$ still holds. The verifier adds the entire charge $B$ to the required mean score coefficient because both intervals are above this range. The signal argument and curvature tests are unchanged.

**Higher entropy.** Use the comparison function called $B$ in the [Gram proof](../gram/#a-comparison-with-two-gram-matrices), here denoted by $P(x,y)$ to avoid a conflict. On a plane with entropy range inside $I$ subtract
$$
                   \frac w2\big(\phi_I(x)+\phi_I(y)\big)
$$
from this function in the pointwise comparison for experiment zero. Require the mean of the original plane to be at least $(D+\epsilon)e$ plus $w(r-e)$ on that interval, plus $w'\rho'e$ for each interval strictly above the current range. Here and outside the intervals always include all charges for higher intervals. Averaging over the **independent** forecasts in experiment zero yields precisely the correction in (3). No change is made to the comparison with experiment one or either positive semidefinite argument.

The [adjustment code](bands.hpp) checks the cutoff $c\le2^{-\rho}$ by interval arithmetic and computes the grid values. The subtracted functions are separately affine between grid points. Thus the curvature argument for rectangle corners is unchanged. The required mean score bound changes by an affine function of $e$, so the existing concavity check at both endpoints suffices. No plane crosses an interval boundary. Use the range starting at a boundary for ties there. The closed checks on both sides also permit the corresponding choice at the other mesh boundaries.

## 4. Replay

The floating point search used Gurobi to refit the planes and Gram vectors with the two new charges. The proof uses only the rational certificate. Run in this directory with Python 3.10 or later and GCC supporting C++20.

~~~sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum weights.txt
python3 -IB check.py > "$tmp/constants"
diff -u checked.txt "$tmp/constants"
g++ -std=c++20 -Wall -Wextra -Wpedantic -O3 -fopenmp -DORDERED_CERTIFICATE \
    -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all \
    ../check.cpp -o "$tmp/check"
OMP_NUM_THREADS=8 "$tmp/check" < weights.txt > "$tmp/replay"
diff -u verified.txt "$tmp/replay"
~~~

SHA-256 of the certificate

~~~text
ccb3bdeb918b4d0979bde941f1d87fd9cb84a1f003b0237589e00a33d0d4fc41
~~~

The [constant check](checked.txt) and [integer replay](verified.txt) cover the three ranges above. The C++ check runs through 1,193,500 low-entropy corners per experiment and 104,963,546 pairs of rectangles in total for the higher entropies. It retains the interval arithmetic and [file format of the Gram calculation](../gram/#reproduction). Without the ordered flag the earlier verifier modes remain available.

GCC 15.2 with OpenMP and Clang 21.1 without OpenMP gave identical output with the indicated sanitizers. The two older modes also reproduced their saved logs. Both compilers run the same proof checker.
