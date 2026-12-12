# Weighting the intervals of the block rising map

Research draft for independent review · 11 December 2026 · [Block rising](rising.md) · [Layer projections](shadows.md) · [Rational checks](tilt_checks.txt)

**Theorem.** Let $W$ be a nonempty union-closed family on $n$ disjoint nonempty blocks partitioning the ground. A member may split blocks. Suppose filling any $k$ or more blocks of any member gives a member. Let $R$ count incomplete blocks in a uniform member. Then
$$
 2\mathbb E R\le\log_2|W|
$$
under **any one** of these bounds.

| $n$ at least | $k/n$ at most |
| ---: | ---: |
| 1,000 | 0.490 |
| 2,000 | 0.492 |
| 5,000 | 0.494 |
| 50,000 | 0.495 |

This improves [0.47 for 1,000 or more](rising.md#3-filling-at-least-47-percent-of-the-blocks). The change is to count each row of every rising interval with weight $t^R$ for a suitable $t\ge1$. The number of incomplete blocks at **both** ends then contributes to the estimate.

**Consequence for Frankl.** Include the empty member. Suppose the members contained in a subground account for at least half the family. If this restriction $H$ consists of unions of whole blocks and contains all unions of $k$ or more blocks under a displayed bound, there is an abundant point in the original family. The remaining members may split blocks.

Indeed $|H|\le2^n$ and the mean number of full blocks in $H$ is at least $n/2$, since any missing rows of the block cube have fewer than $n/2$ full blocks. For the [local comparison](transfer.md#1-a-local-question-sufficient-for-frankl), a random family stable under $H$ with mean point frequencies strictly less than the corresponding omission probabilities of $H$ has mean $R$ strictly above $n/2$. Use any point of each block since its absence suffices for incompleteness. Applying the theorem to each realized family gives mean log size strictly above $n$, proving the comparison. Use the whole restriction as one piece in that reduction.

## 1. Reducing to the larger sizes

All logs are in bits. Fix a row of the following table with $n\ge N$ and $k/n\le1-v$. Put $d=\lceil vn\rceil$, $w=v+1/N$, so $v\le d/n\le w$.

| $N$ | $v$ | $D$ |
| ---: | ---: | ---: |
| 1,000 | 0.510 | 0.99410 |
| 2,000 | 0.508 | 0.99670 |
| 5,000 | 0.506 | 0.99854 |
| 50,000 | 0.505 | 0.99975 |

Let $U$ be the family obtained by arbitrary block fillings from $W$. It is union-closed. Every row of $U$ with at most $d$ incomplete blocks already belongs to $W$, since one can fill all the blocks that are full in that row, and $n-d\ge k$.

Suppose a violation exists. While $m=|W|<4^d$ and $W\ne U$, adjoin an inclusion-maximal missing member of $U$. Every proper superset of that row in $U$ is present, so the new family is union-closed and retains the required filling property. The full filling closure stays $U$. Since the new row has $R\ge d+1$,
$$
 2\sum_{X\in W}R(X)-m\log m
$$
strictly increases. Indeed the increment of $m\log m$ is at most $2d+1/\ln 2<2d+2$. A fully filling-stable family cannot violate the claim, by the conditional entropy argument in [block rising](rising.md#1-a-block-rising-map). We can therefore work with a violation satisfying
$$
 2v\le x=(\log m)/n<2 .
$$

## 2. An upper bound from low layers

Write $U_s$ for the number of rows of $U$ with $R=s$. We may assume $U_d>0$, since otherwise all higher layers are empty by filling and $W=U$. Put
$$
 z=\left(U_d/\binom nd\right)^{1/d}.
$$
By the [projection inequality](shadows.md#1-projections-of-a-layer),
$$
 U_s\ge\binom ns z^s\quad(s\le d),\qquad
 U_s\le\binom ns z^s\quad(s\ge d).
$$
As $U_d\le m$, the [binomial estimate](shadows.md#3-a-uniform-bound-on-the-number-of-blocks) gives
$$
 \frac1n\log\binom nd\ge h(w)-\frac{\log(2N)}{2N}>D,
 \qquad z\le 2^{(x-D)/v},
$$
using the monotonicity of binary entropy above half. If $z<1$ the upper bound is immediate.

For $x\le1.04$ the displayed bound yields $z<1.1$. Sum the lower bounds on layers $d$ through $d-15$. The ratio for a step downward is at least
$$
 \frac{d-14}{(n-d+15)z}\ge \frac{0.491}{0.510\cdot1.1}>\frac{0.96}{1.1}.
$$
Consequently $m\ge U_d\sum_{j=0}^{15}(0.96/1.1)^j> 2^{5/2}U_d$. In the binomial estimate with $n$ in place of $N$ the correction becomes $(\frac12\log(2n)-5/2)/n$, decreasing for $n\ge1000$. We may thus use
$$
 z\le 2^{(x-D')/v},\qquad
 D'=\begin{cases}D+5/(2N)&x\le1.04,\\ D&\text{otherwise}.\end{cases}
$$
The weaker choice $D'=D$ is always available.

For $t\ge1$ define $P(t)=\sum_s U_s t^s$. The low layers contribute at most $m t^d$, and the high ones at most $(1+zt)^n$. Hence
$$
 \frac1n\log P(t)\le\frac1N+
 \max\left\{x+w\log t,\ \log(1+t\,2^{(x-D')/v})\right\}. \tag{1}
$$

## 3. A lower bound from the two ends of each interval

Use the [block rising map](rising.md#1-a-block-rising-map) from $W$ to $U$. Each start $X$ has $R(X)$ incomplete blocks, of which $a_X$ are filled in the scan. Put $S_X=R(X)-a_X$. The partial fillings along those $a_X$ changes give disjoint collections for different starts. The contribution from one such collection is **exactly** $t^{S_X}(1+t)^{a_X}$. By the arithmetic-geometric mean inequality,
$$
 \frac1n\log P(t)\ge x+\frac{\mathbb E R}n\log(1+t)
                    -\frac{\mathbb E S}n\log(1+1/t).
$$

The final rows form a filling-stable family of size $m$. Given the exterior of one block, let $b$ count its possible traces in this family. The conditional entropy is $\log b$ and the conditional probability of incompleteness is $1-1/b$. By the chain rule the average of these conditional entropies over all blocks and exteriors is at most $x$. The graph of $1-2^{-u}$ is concave in $u$. Its secant through $u=\log j,\log(j+1)$ bounds the graph **above** at every $u=\log b$ for positive integers $b$, as there are no such points strictly between the endpoints.

Use the secants for $j=2,3$. Rounding their slopes with $1\le x\le2$ in mind gives either of the following upper bounds for $\mathbb E S/n$,
$$
 s_1(x)=\tfrac12+0.285(x-1),\qquad
 s_2(x)=\tfrac34-0.20075(2-x).
$$
In fact the first slope is $1/(6\log(3/2))<0.285$ and the second is $1/(12\log(4/3))>0.20075$. Since a violation has $\mathbb E R/n>x/2$, for either bound $s$ we have
$$
 \frac1n\log P(t)> x+\frac{x}{2}\log(1+t)-s(x)\log(1+1/t). \tag{2}
$$

## 4. Six intervals suffice

In each row use the indicated values in (1) and (2).

| Interval for $x$ | $t$ | Bound $s$ | $D'$ |
| --- | ---: | --- | --- |
| $[2v,1.04]$ | 1 | $s_1$ | $D+5/(2N)$ |
| $[1.04,1.65]$ | 1 | $s_1$ | $D$ |
| $[1.65,1.85]$ | 1.6 | $s_2$ | $D$ |
| $[1.85,1.90]$ | 2.1 | $s_2$ | $D$ |
| $[1.90,1.92]$ | 2.3 | $s_2$ | $D$ |
| $[1.92,2]$ | 2.4 | $s_2$ | $D$ |

The right side of (2) is affine on each interval and the right side of (1) is convex, since the log of a sum of exponentials is convex. The difference is therefore at least its smaller endpoint value. At all **48 endpoints counted with multiplicity**, the right side of (2) exceeds the right side of (1) by more than $8/100000$. This contradiction proves the theorem.

The [rational verifier](check_tilt.py) checks the endpoints and auxiliary bounds. To enclose $\log_2 y$ it reduces to $1\le y\le2$ and bounds $\ln y$ by the odd series in $(y-1)/(y+1)$ through degree 31 with a geometric upper bound on the tail. It encloses the exponential from above by finding a rational whose log lower bound is at least the exponent. The [recorded output](tilt_checks.txt) reports the certified margins.

Run `python3 -IB check_tilt.py | diff -u tilt_checks.txt -` with Python 3.10 or later. The endpoint checks do not use floating-point comparisons. This research draft and software were prepared with AI assistance for independent review. The argument leaves a gap to $k/n=1/2$.
