# Exact local exponents through five blocks

Research draft for independent review · 11 December 2026 · [General theorem](local-exponents.md) · [Checks](local_checks.txt)

Take $k$ designated blocks in a partition and bound each of their frequencies by $c$. The other blocks are unrestricted. Write $t$ for the number of rows with exactly the designated support. The [exponent theorem](local-exponents.md) gives order $t^{R(k,c)}$ for the minimum family size with multiplicity at least $t$.

The table gives **all** values for $2\le k\le5$. In each row the exponents are read from left to right, starting just above $1/k$. An interior endpoint belongs to the interval on its **left**, for both weak and strict frequency caps.

| $k$ | Interior endpoints | Successive exponents |
| --- | --- | --- |
| 2 | none | $1$ |
| 3 | $1/2$ | $2,\ 1$ |
| 4 | $1/3,\ 2/5$ | $3,\ 2,\ 1$ |
| 5 | $1/4,\ 2/7,\ 3/8,\ 2/5$ | $4,\ 3,\ 2,\ 5/4,\ 1$ |

In particular, at the Frankl cap $1/2$, three designated blocks force quadratic growth. For any $k\ge4$, even strict deficiency on the designated blocks is consistent with linear growth. This holds with the empty set present and every nonempty support of size at least $k$. The examples have abundant exterior points.

## 1. Disjoint labels

Use $S,\mathcal L,\mu,a,w,g,P$ as in the [optimization](local-exponents.md#1-the-finite-optimization). For $h$ pairwise disjoint labels in $\mathcal L$ their private sum is
$$
 \sum_U g_U=h-a\left(\bigcup U\right)\ge h-1.
$$
Let $1\le r\le k-1$ and $c\le 2/(k+r-1)$. Then $\mathcal L$ has at least $r$ singleton labels. Otherwise give weight one to $r-1$ indices covering the singletons and weight $1/2$ to every other index. Each label has weight at least one while the expected weight is strictly less than $c(k+r-1)/2\le1$. Choose $r$ singletons. Some label avoids them all since the sum of their probabilities of being met is strictly below $rc\le1$. This proves $R\ge r$.

There is a finite version with explicit constants. Write $m$ for the family size, $Z$ for the number of rows meeting all designated blocks, and $N(U)$ for the number meeting no designated block outside $U$. For disjoint $U_1,\ldots,U_h\subseteq S$,
$$
 m Z^h\ge t^{h-1}\prod_{j=1}^h N(U_j). \tag{4}
$$
Indeed in the proof of the [lower bound](local-exponents.md#3-the-lower-bound) take all traces supported **inside** $U_j$, including the empty trace if available. Their distinct count is at least $b_{U_j}N(U_j)/Z$. Independent choices of the traces give distinct unions by disjointness. The product of the $b_{U_j}$ is at least $t^{h-1}$ since each block of the exact-support family occurs in at least $h-1$ complement projections. For $t=1$ the last assertion holds directly.

Order the indices with $N(\{i\})$ nonincreasing. Apply the preceding weights with the first $r-1$ indices of weight one. The empty trace costs zero, singleton traces outside the first $r-1$ cost half, the $Z$ full-support traces cost $(k+r-1)/2$, and all other traces cost at least one. Thus
$$
 (k-r+1)N(\{r\})\ \ge\
 [2-(k+r-1)c]m+(k+r-3)Z+(k-r-1)N(\varnothing).
$$
The number missing all first $r$ blocks is at least $(1-rc)m+(r-1)Z$ by counting their incidences. Take the $r$ singletons and their complement in (4). For $c\le2/(k+r-1)$ this gives
$$
 m\ge t^r\left(\frac{k+r-3}{k-r+1}\right)^r
 \left((1-rc)\frac{m}{Z}+r-1\right).
$$
For instance $k=4,c=2/5,r=2$ gives $m\ge t^2(1+m/(5Z))\ge 3t^2/2$. For $k=3,c=1/2,r=2$ this gives $4t^2$, with a [stronger inequality](triple-multiplicity.md) available under extra hypotheses.

## 2. Three constructions

Each construction specifies labels, probabilities and weights in the finite optimization. Collections containing $S$ always have private sum at most one. In each construction take $a$ concentrated on one singleton label's index. This label then has zero charge.

1. Take all $k$ singleton labels with equal probabilities. The other singletons have unit charge, giving $R\le k-1$ whenever $c>1/k$.
2. For $k\ge3$ partition into $k-2$ singletons and one pair. Use equal probabilities and put a unit of charge on one index of each remaining label. Then $R\le k-2$ for $c>1/(k-1)$.
3. For $k\ge4$ take $k-3$ singletons and all three pairs on the last three indices. Give each singleton probability $2/(2k-3)$ and each pair $1/(2k-3)$. Every marginal is $2/(2k-3)$. Give a unit of charge to each remaining singleton and charge each pair half at each endpoint. The three pairs contribute at most one in total to any private sum. Selecting two pairs leaves one endpoint of each private, and selecting all three leaves none. Thus $R\le k-3$ when $c>2/(2k-3)$.

The first two bounds are sharp on $1/k<c\le1/(k-1)$ and $1/(k-1)<c\le2/(2k-3)$ respectively, in their stated ranges, by Section 1. Extra designated indices can always be included in $S$ alone with $a_i=0$. In particular the four-block construction gives $R=1$ for all $k\ge4$ and $c>2/5$.

## 3. The exceptional five-block pattern

Suppose $k=5$ and $c\le2/5$. There is a singleton $\{i\}$ by Section 1. If three disjoint labels occur, $R\ge2$. Otherwise the labels avoiding $i$ are pairwise intersecting. Condition on avoiding $i$. Each remaining marginal is strictly less than $c/(1-c)\le2/3$ on these four indices.

No singleton can occur among the conditioned labels since its index would then be certain. The two-element labels cannot all be contained in three indices. Otherwise every label meets those three in at least two indices, contradicting the strict marginal bounds. So the pairs are an intersecting graph using all four vertices. They are exactly the three edges of a star. Indeed two distinct edges share a vertex, and a pair meeting both while using the fourth vertex must contain that common vertex. The three leaves together must also form a label, since some label omits the center.

Write $b$ for the center, $T$ for the three leaves and $E_j=\{b,j\}$ for $j\in T$. With weight two on $b$ and one on each leaf, every conditioned label has weight at least three. Some conditioned marginal is therefore at least $3/5$, forcing $c>3/8$. This proves $R\ge2$ throughout $c\le3/8$.

For $3/8<c\le2/5$, in the star case add the private sums for the three collections $\{\{i\},E_j,T\}$ and the one collection consisting of $\{i\}$ and all three edges. Each edge contributes its center charge once and leaf charge once. Each charge of $T$ occurs twice. Hence
$$
 4R\ge4(1-a_i)+\sum_{j\in T}(1-a(E_j))+2(1-a(T))=6-a_i\ge5.
$$

This is sharp. Use just the singleton, three star edges and $T$, of probabilities $3/8,1/8,1/8,1/8,2/8$ respectively. Each marginal is $3/8$. Put $a_i=1$, charge each edge $7/12$ at the center and $5/12$ at its leaf, and charge $T$ uniformly with $1/3$ per leaf. With no $T$, the largest private sum is $15/12$ from all three edges. With $T$, one edge gives $7/12+2/3=5/4$ and two or more edges leave at most one leaf of $T$ private. This completes the table.

The [exact replay](check_local.py) checks these witnesses and the finite counting inequalities. The arguments and code were prepared with AI assistance and require independent review.

Run `python3 -IB check_local.py | diff -u local_checks.txt -` with Python 3.10 or later. The tests verify the displayed witnesses and selected finite inequalities. The proof of optimality uses the arguments above.
