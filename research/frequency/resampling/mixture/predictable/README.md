# A frequency bound from predictable coordinates and labelled resampling

[Improved bound above 0.40181748618](shift.md) · [Transfer to labels and projections](labels.md) · [Integer certificate](weights.txt.gz) · [Verifier](../check.cpp) · [Replay](verified.txt) · [Rational checks](check.py) · [Research log](../../../../ongoing.md)

**Computer-assisted research draft for independent review, 13 December 2026.** In every finite union-closed family of distinct finite sets with nonempty union the maximum uniform point frequency satisfies
$$
 \boxed{\displaystyle p>\frac{43495283}{108247250}>0.40181420775.}
$$
This still leaves $0.425$ and Frankl's conjecture open.

Two changes contribute to the bound. The [refined information inequality](../../../golden/tail.md) reduces the loss from bits that are almost determined by earlier ones. This permits a larger weight on resampling with one parent fixed. With the previous passage to a family we get $0.40181111500\ldots$. We then use the labels and two-copy mask of the [weighted projection manuscript, §§1 and 8](../../../../weighted-projections-20261213/weighted-revised.txt) with the [signal-selection correction](../../../../weighted-projections-20261213/audit.txt). Tracking the labels reduces the price of adding an empty row to the input law. We give the details [separately](labels.md), including the application to trace fibres.

## 1. Local comparison

We use the notation and experiments of the [fixed-parent proof](../anchor/) and the references there, including the [two first-pair laws](../proof.md), the [Gram comparison](../gram/) and [Mira's resampling argument](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/paper/paper.tex). Use natural logs. At each point let $\mu$ be the law of the forecast of omission given the row's own earlier bits and any initial label. Write $e=\int h\,d\mu$ for its mean binary entropy. Take
$$
\begin{aligned}
 q&=\int x\,d\mu=0.598196,\quad a=1-q,\quad
 \kappa_0=0.764,\quad \kappa_1=0.85,\\
 s&=0.016,\quad t=0.035,\quad \epsilon=0.000033,\\
 D&=1+\kappa_0+s(1+\kappa_1)+2t=1.8636,\quad
 C=\tfrac12+\kappa_0+t=1.299 .
\end{aligned}
$$
The mean $q$ must hold at each point after averaging over labels. It need not hold at each label.

Our claim for the scores of [the three experiments](../anchor/#1-the-entropy-estimate) is
$$
             S_0+s S_1+t S_*\ge(D+\epsilon)e.                       \tag{1}
$$
As in that proof, all intervals can be selected from the input law before sampling. Select one applicable comparison per coordinate, with all its signals, priors, trials and rescalings. Use the tiny range at $1/8000$ and fix a consistent rule at all other ties. No averaging across incompatible signal choices is needed. Use the correlations in (1) of [the two-experiment proof](../proof.md#1-coupling-the-first-pair) with its same four higher-entropy blocks.

With an independent fair symbol in the fixed-parent experiment the [first two score terms](../anchor/fixed.md#1-the-two-entropy-accounts) give at least $2qe$. For the information term use both the [golden-ratio bound](../../../golden/#2-a-conditional-comparison) and (1a) of the [refinement](../../../golden/tail.md), with loss function $\psi$ there. Thus
$$
           S_*\ge e\max\{2.618q,\ 2.846q-\mathbb E_\mu\psi(x)\},
            \qquad \mathbb E_\mu\psi(x)\le15e .                    \tag{2}
$$

**Up to $e_0=1/8000$.** The [two-square argument](../anchor/small.md) through the penultimate paragraph gives
$$
             S_0+sS_1\ge 2q(\kappa_0+3/4)e-49e^2 .
$$
The [rational checks](check.py) verify the constants in that argument at the new $q$, including the 127 intervals and the tail. Using (2) gives a surplus per unit of positive entropy over (1) of at least
$$
 2q(\kappa_0+3/4)+2.846tq-(49+15t)e_0-D-\epsilon
 =6876041/6250000000 .
$$
At $e=0$ the same inequalities give (1) directly.

**From $e_0$ to $0.366$.** Keep the 25 auxiliary-mean intervals in [§2 of the fixed-parent proof](../anchor/#2-checking-1), with new certificate data. Let $r=\int\sigma\,d\mu$, where $\sigma$ is the piecewise linear auxiliary function on the forecast mesh. We check $0\le\sigma(x)\le0.9 h(x)+0.1x$ at its knots, hence everywhere. Thus $r\le0.39$. An additional test gives
$$
                          9\sigma(x)\ge\psi(x) .                     \tag{3}
$$
Indeed, below $0.99$ compare with $0.846x$. On $[0.99,0.9998]$ the tangent at $199/200$ gives
$$
  15h(x)\le15\ln(200/199)+15(1-x)\ln199\le0.076+80(1-x).
$$
Above $0.9998$ use nonnegativity. These comparisons are affine on each piece. The checker tests both sides of every internal break as well as all mesh endpoints.

For intervals with right endpoint at most $0.015$ use $S_*\ge(2.846q-9r)e$ by (2)–(3). The test on the independent mean polynomial $B$ in (2) of the fixed-parent proof becomes
$$
  \mathbb E_{\mu\otimes\mu} B-(D+\epsilon-2.846tq)e-9tre\ge0 .
$$
This is still separately concave in $e,r$, since the change is affine in each variable separately. It suffices to test the four corners. For remaining intervals with left endpoint below $0.18$ use $2.618qe$. Starting at $0.18$ use the [full fixed-parent kernel](../anchor/fixed.md#3-corner-tests). All pointwise polynomial, curvature and transfer tests are as in that proof with the new $q,t,\epsilon$.

**From $0.366$ to $0.674$.** Use the full fixed-parent kernel throughout, with the same pair of Gram matrix comparisons and curvature caps as in [§2](../anchor/#2-checking-1). The verifier checks coverage through $h(q)$, including all shared endpoints. This proves (1) subject to the stated certificate and analytic inputs.

## 2. From the scores to a frequency

Without labels, the common-mask reduction of [§3 of the fixed-parent proof](../anchor/#3-passing-to-a-family) applied to (1) gives
$$
 p>a(D+\epsilon)/D=62401266161/155300000000 .
$$
With labels, [the transfer proof](labels.md) gives instead
$$
                  p>b=aC/(C-\epsilon)=43495283/108247250 .
$$
The rational comparison with the earlier [fixed-parent bound](../anchor/) is in [checked.txt](checked.txt). Neither deduction uses a numerical claim from the weighted projection manuscript.

## 3. Replay

The search used numerical optimization. Verification uses the same [integer interval checker](../check.cpp) and [data format](../anchor/#4-reproduction) as the fixed-parent certificate, with a new compile-time option and tests for (3). From this directory run with Python 3.10 or later, gzip, and GCC with C++20 and OpenMP.

~~~sh
set -eu
tmp=$(mktemp -d)
python3 -IB ../../../golden/check.py > "$tmp/golden"
diff -u ../../../golden/checked.txt "$tmp/golden"
python3 -IB ../../../golden/tail.py > "$tmp/tail"
diff -u ../../../golden/tail.txt "$tmp/tail"
python3 -IB check.py > "$tmp/tiny"
diff -u checked.txt "$tmp/tiny"
gzip -dc weights.txt.gz > "$tmp/weights"
sha256sum "$tmp/weights"
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -fopenmp -DPREDICTABLE_CERTIFICATE \
    -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all \
    ../check.cpp -o "$tmp/check"
OMP_NUM_THREADS=14 "$tmp/check" < "$tmp/weights" > "$tmp/result"
diff -u verified.txt "$tmp/result"
~~~

Uncompressed SHA-256

~~~text
ecaec062983105416987dd0513bb79bc939565a9902b47c04cbbfc6e1759dc8e
~~~

The [replay](verified.txt) covers 1,193,500 lower-entropy corners per experiment and 104,963,546 higher-entropy rectangle pairs in total. GCC 15.2 with OpenMP and Clang 21.1 without OpenMP produced identical logs under the indicated sanitizers. Both builds use the same implementation. With GCC the four earlier certificate modes also reproduced their saved logs. The comparisons verify the numerical part of the proof. The entropy arguments and the transfer to labels require mathematical review.
