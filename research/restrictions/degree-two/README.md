# The strict half bound for restrictions of generator degree at most two

Research draft for independent review · 12 December 2026 · [Restriction results](../README.md) · [Exact checker](check_scores.py) · [Transcript](scores.txt)

## Statement

Let $\mathcal F$ be a finite union-closed family with nonempty union and every point in fewer than half the rows. Include the empty row, adjoining it before counting. A **large restriction** keeps exactly the rows contained in a fixed set of points and retains at least half of $\mathcal F$. Write $a$ for its size and $g$ for its number of nonempty union-irreducible generators.

**Theorem.** If every point of the restriction belongs to at most two of its generators, then

$$
\boxed{a<2^{g-1}.}
$$

The [comparable-generator proof](../comparable/README.md) handles every restriction with a comparable pair. We give a separate proof for an antichain. This settles the case of the [antichain problem](../antichains/README.md) where all high traces are empty. Section 8 also treats mixed components with a fractional perfect matching on the generators with empty high traces and pairwise incomparable nonempty high traces. The proof excludes any component of this kind satisfying the entropy conditions below and having at least half as many distinct unions as selections. Thus it can be combined component by component with the earlier high-trace tests.

[Knill's graph-generated theorem](https://arxiv.org/abs/math/9409215) gives Frankl's conclusion for a whole family generated with maximum point degree two. Here the ambient family can have arbitrary generator degrees. An abundant point inside the restriction alone would give no half-frequency guarantee in the ambient family. The argument below uses the entropy contributed by the remaining rows. It does not require the 179-set bound.

The [grouped argument](../../full-conjecture/union-products/graph-restrictions/pendants/) now excludes every such large restriction, including those with comparable generators. The [forced-bit argument](../../full-conjecture/union-products/graph-restrictions/forced/) removes the assumption on the number of distinct unions if each generator without a private point meets at least two other generators.

## 1. Passing to one component

All logs are base two unless denoted by $\ln$. Each row of the restriction is a union of generators, by induction on size. Join generators that intersect. The components have disjoint supports, so the ratio $a/2^g$ is the product of their individual ratios, all at most one.

Suppose $a/2^g\ge1/2$. There is a component with union family $\mathcal H$, support $U$, $t$ generators and $l$ rows, and a random nonempty family $W$ of subsets of $U$ stable under adjoining any member of $\mathcal H$. For $Z$ uniform in $W$ conditionally on $W$, and $q_i$ the fraction of rows of $\mathcal H$ omitting point $i$, we have

$$
\Pr(i\in Z)<q_i,\qquad
\mathbb E\log\lvert W\rvert\le\log l,\qquad
\theta=l/2^t\ge1/2. \tag{1}
$$

Here is the [component reduction](../../full-conjecture/union-products/transfer.md). With $m=\lvert\mathcal F\rvert$ and $a<m$, take a uniform discarded row of $\mathcal F$. Reveal its exterior off each component in turn, conditioning on the entire exterior for that component. The possible traces form a stable family, since adjoining a retained row preserves a point outside the restricting set. Their mean conditional entropies sum to at most $\log(m-a)\le\log a$ by the entropy chain rule. Choose a component whose mean is at most $\log l$. Use its random trace family with probability $2(1-a/m)$ and $\mathcal H$ otherwise. This gives $\Pr(i\in Z)=2\Pr_{\mathcal F}(i)-\Pr_{\mathcal H}(i)<q_i$, writing probabilities for inclusion. If $a=m$, take $W=\mathcal H$ in any component. A strict counterexample has $m>2$, so there is a generator.

No point is common to the entire component. Such a point would have $q_i=1/l$, while the full support belongs to $W$ by stability, giving $\Pr(i\in Z)\ge\mathbb E(1/\lvert W\rvert)\ge1/l$. Thus $t\ge3$.

## 2. A graph and a uniform subset of the cube

The vertices of the connected simple graph are the generators $S_v$. An edge $uv$ represents all points belonging to exactly those two generators. Mark $v$ if it has a private point. Every leaf is marked by incomparability, since otherwise its generator would be contained in its neighbor. Points with the same incidences give identical information about rows in $\mathcal H$. They may still behave differently in $W$, where we keep them all.

Let a bit equal one when its generator is *absent* from a selection. A private point is omitted by the union exactly when its bit is one. A point of an edge is omitted exactly when both bits are one. Delete from the set of one-bits every isolated unmarked vertex of its induced graph. This preserves all omissions and leaves precisely the vertices detected by omitted points. Hence there is a bijection between rows and subsets in

$$
\mathcal B=\{B\subseteq V:\text{every unmarked vertex in }B
                      \text{ has a neighbor in }B\}.
$$

In particular $\mathcal B$ has fair cube probability $\theta$. For independent uniform bits $X_v$ let $E$ be the event that their set of ones belongs to $\mathcal B$. For edge $e=uv$ the common omission probability is

$$
q_e=\Pr(X_u X_v=1\mid E)\le 1/(4\theta)\le1/2. \tag{2}
$$

We will use the common conditioning event for all the edges simultaneously.

## 3. A weighted entropy inequality for every edge

For a point set $D$ write $h(D)=H(Z_D\mid W,Z_{U\setminus D})$. Enlarge each $S_v$ to $D_v$ by adjoining the generators of all its neighboring leaves. Write $h_v=h(D_v)$. An edge point is in its two original sets only. A private leaf point is now in the leaf and its neighbor. Consequently, for nonnegative vertex weights with $\gamma_u+\gamma_v\le1$ on every edge,

$$
\sum_v\gamma_v h_v\le \mathbb E\log\lvert W\rvert. \tag{3}
$$

Indeed each point has total weight at most one. In a fixed point order, the chain rule expansion on any $D_v$ conditions each point on at least the full past as well as $W$. Also $h(D)$ increases under inclusion.

Write $f$ for binary entropy. The key inequality, valid for $0\le x\le1$, is

$$
x h_u+(1-x)h_v>-\log q_{uv}+\tfrac12 f(x). \tag{4}
$$

In particular we have $h_v>1$ for every vertex. To see the endpoints directly, let $K_S$ be the fibre size in $W$ off generator $S$. Exactly one row in each fibre contains $S$, by stability. Thus $2^{-h(S)}\le\mathbb E(1/K_S)=\Pr(S\subseteq Z)<q_{uv}$ at an incident edge.

### Two nonleaves

Put $S=S_u$, $T=S_v$, $y=1-x$, and take $0<x<1$. Split a row containing both in proportions $x,y$ and count a row containing exactly one with weight one. With $I$ the indicator of $T\setminus S\subseteq Z$ and $J$ the indicator of $S\setminus T\subseteq Z$, this gives

$$
q_{uv}>\mathbb E\left[\frac{x^I}{K_S}+\frac{y^J}{K_T}\right].
$$

Each indicator is fixed on the corresponding fibre. Both differences contain a point on another edge, so both expectations of the indicators are at most $1/2$ by (1) and (2). Apply Jensen to the negative logarithm with weights $x,y$ and arguments $x^{I-1}/K_S,y^{J-1}/K_T$. This gives (4) already for $h(S),h(T)$.

### A leaf and its neighbor

Write $S$ for the generator of a leaf $u$, $T$ for its neighbor $v$, and $q$ for the omission probability of their edge. Let $P=S\setminus T$ and $R=T\setminus S$. Every point of $P$ is private to $u$, and $P$ is nonempty by incomparability. Vertex $v$ has another neighbor since a component consisting of just this edge would have a universal point. Let $q_b$ be the omission probability of any other edge $b$ at $v$.

First, the omission probability $r$ of a private point in $P$ satisfies $r\le1/2+q/4$. Indeed under the uniform law on $\mathcal B$, write $s$ for the probability that $v$ alone of the pair belongs to the subset. When $v$ is outside the subset, toggling $u$ preserves validity. Thus $r=1/2+(q-s)/2$. Among the subsets with both $u,v$, at least half have the other endpoint of the alternate edge, since inserting that endpoint preserves validity. Erasing $u$ on these subsets preserves support for $v$ and proves $s\ge q/2$.

For $1/2\le x\le1$, we claim

$$
x h(S)+(1-x)h_v>
-\log q+\frac12 f(x)+(1-x)(1/2-q_b),
$$

where $f$ is binary entropy and $h_v\ge h(S\cup T)$. Condition on $W$ and the exterior of $S\cup T$. In the resulting uniform fibre of size $n$, let $a$ count the distinct traces on $R$. Let $I=1$ when some row fails to contain all of the private part $P$, and $I=0$ otherwise. Put $w=(a+I)/n$ and $J=\mathbf 1_{a\ge2}$. We have

$$
\mathbb E w<q,\qquad
\mathbb E J\ge 1-q_b,\qquad
\mathbb E[I(1-wa/(a+1))]\ge 1/2-q/4.
$$

Indeed adjoining $S$ gives $a$ rows containing the shared edge and $P$. When $I=1$, adjoining $T$ to a row missing some part of $P$ gives another row containing the edge. When $a=1$ the only trace on $R$ must be full by stability, so the alternate edge point is present. Finally at most a fraction $I(1-a/n)$ of the fibre lacks the full private part, and the private point estimate bounds the mean of this fraction below.

Write $F=f(x)$, $y=1-x$, $\alpha=(F-y)/(1-q/2)$. We have $0\le\alpha\le1$ by $f(x)\ge 2(1-x)$ for $x\ge1/2$, $\max_x(f(x)-(1-x))=\log(3/2)<3/4$, and $q\le1/2$. In this fibre the contribution to $h(S)$ equals $\log n$ minus the entropy of the trace on $R$, hence is at least $\log(n/a)$. The weighted left side is therefore at least $\mathbb E[-\log w+G]$ with $G=\log(a+I)-x\log a$.

For $\phi(z)=-\log z+(z-1)/\ln 2$ we claim the pointwise inequality

$$
G+\phi(w/q)\ge yJ+\alpha I(1-wa/(a+1)).
$$

If $I=0$, use $G=y\log a$. If $I=1$ and $a=1$, use $G=1\ge\alpha$. Otherwise $G\ge F$ by the binary entropy inequality, and

$$
\phi(w/q)+2\alpha w/3\ge\log(1+2\alpha q\ln 2/3)\ge\alpha q/2.
$$

The first bound follows by minimizing in $w>0$, the second by $\ln(1+t)\ge t/(1+t)$ for $0\le t\le1/3$. These imply the claim since $a/(a+1)\ge2/3$ and $y+\alpha=F+\alpha q/2$.

Take expectations and use $\mathbb E w<q$ and $y/2+\alpha(1/2-q/4)=F/2$. Indeed $-\log w=-\log q+\phi(w/q)+(1-w/q)/\ln 2$, so the last term is strictly positive on average. This proves the desired estimate. For $0\le x<1/2$, the bound at $x=1/2$ suffices with the last gain replaced by $(1/2-q_b)/2$, since $h_v\ge h(S)$ and $f(x)\le1$.

## 4. Choosing the vertex weights

A uniform weight $1/2$ works well when edges can cover the vertices evenly. An independent set with fewer neighbors than vertices is the obstruction to such a cover. We first remove those sets, using a larger weight on the independent side.

In the current induced graph, while possible, choose a nonempty independent set $A$ maximizing

$$
\rho=\lvert A\rvert/\lvert N(A)\rvert>1.
$$

Put $B=N(A)$ and remove $A\cup B$. The remainder has no isolated vertices. Indeed any independent set $A'$ there can be added to $A$, since it has no edges to $A$. The combined neighborhood is $B\cup N_{\rm rem}(A')$, so maximality gives $\lvert A'\rvert\le\rho\lvert N_{\rm rem}(A')\rvert$. This also proves that the successive ratios cannot increase.

Give vertices of $A$ weight $s$ and vertices of $B$ weight $1-s$ using

$$
s=\begin{cases}
3/5 & 1<\rho<2,\\
37/50 & 2\le\rho<3,\\
1 & \rho\ge3 .
\end{cases}
$$

Give every vertex of the final remainder weight $1/2$. The constraints of (3) hold within each block because $A$ is independent. Edges to later blocks can only leave $B$, and every later weight is at most $s$.

**Stars in a removed block.** Assign each vertex of $A$ to a neighbor in $B$ so that each center in $B$ receives either $\lfloor\rho\rfloor$ or $\lceil\rho\rceil$ vertices. For a direct proof, put $a_0=\lvert A\rvert$, $b_0=\lvert B\rvert$. Make $b_0$ copies of each vertex of $A$ and $a_0$ copies of each vertex of $B$, preserving adjacencies. Maximality gives $b_0\lvert D\rvert\le a_0\lvert N(D)\rvert$ for all $D\subseteq A$, hence Hall's condition for the copies. Divide their perfect matching by $b_0$ to obtain edge flows of total one at each vertex of $A$ and $\rho$ at each center. Keep the former totals fixed and allow the latter totals to range from floor to ceiling. Integral flow with these integer bounds gives the assignment. Equivalently, round on alternating cycles of fractional edges, then on paths between fractional leaves, whose endpoints must be centers. Each perturbation can continue until one more edge is integral.

The assigned edges form disjoint stars. If $s=1$, retain just three assigned leaves per center in the calculation. Each omitted leaf still contributes $h_v>1$ to (3). This truncation only removes terms from a score to be defined below. The original graph, conditional entropies, event $E$ and density $\theta$ are unchanged. Write $n$ for the number of vertices used in the score. We have $n\ge3$.

**Balanced remainder.** Every independent set in the remainder has at least as many neighbors as vertices. The same inequality holds for arbitrary vertex sets $D$ with open neighborhood $N(D)$, which can meet $D$. Indeed $D\setminus N(D)$ is independent and all its neighbors lie in $N(D)\setminus D$. Hall's theorem on two copies of the remainder now gives a permutation sending each vertex to a neighbor. Split its even cycles into matching edges and retain its odd cycles. Thus the vertices here are partitioned into pairs and odd cycles. Extra edges throughout the graph remain subject to the weight constraints, even though they need no score.

## 5. From the entropy packing to a single score

Use only the assigned star edges, matching edges and odd cycle edges for the following calculation. A leaf of an assigned star need not be a leaf of the original graph.

* On a star with $k$ assigned leaves put $C=ks+1-s$ and $c_e=C/k$ for every spoke. Apply (4) with weight $x=s/c_e$ on the leaf and multiply by $c_e$. Summing gives the desired vertex weights and an entropy gain of $C f((1-s)/C)/2$.
* On a matching edge use $c_e=1$ and on a cycle edge use $c_e=1/2$. In both cases take $x=1/2$. The gain per edge is $c_e/2$.

Let $G$ be the total gain. For the original independent fair bits set

$$
L=\sum_e c_e,\qquad Y=\sum_{e=uv}c_e X_u X_v,\qquad
\bar q=\frac{\mathbb E[Y\mid E]}{L}=\frac{\sum_e c_e q_e}{L}.
$$

Jensen, (3) and the strict edge estimates give

$$
\mathbb E\log\lvert W\rvert>
(t-n)+G-\sum_e c_e\log q_e
\ \ge\ (t-n)+G-L\log\bar q .
$$

Since $\log l=t+\log\theta$, a contradiction to (1) follows once we establish

$$
n-G+L\log\bar q+\log\theta\le0. \tag{5}
$$

The graphs used for $Y$ have disjoint vertex sets, so their scores are independent **before** conditioning. Nothing requires conditional independence given $E$.

## 6. At least 30 vertices in the score

Let $V_Y$ denote the unconditioned variance of $Y$. Each edge indicator has mean $1/4$ and variance $3/16$. Distinct adjacent edge indicators have covariance $1/16$ and disjoint ones have covariance zero. In particular $\mathbb E Y=L/4$. Applying Cauchy to $Y$ and the indicator of $E$ gives

$$
L\bar q\le L/4+\sqrt{V_Y(1-\theta)/\theta}.
$$

Use $\lambda=4$. For $z>0$ we have $\log z\le\lambda z-291/100$. Indeed the maximum of $\log z-\lambda z$ is $-\log(\lambda\,\mathrm e\ln 2)$, and $(\lambda\cdot2.718\cdot.693)^{100}>2^{291}$. Bounding the square root by the arithmetic-geometric mean inequality, the left side of (5) is at most

$$
n-G+(\lambda/4-291/100)L+\frac43 V_Y
+3\frac{1-\theta}{\theta}+\log\theta .
$$

The last two terms decrease in sum on $[1/2,1]$ and contribute at most $2$. The other terms are additive. Here are the inputs for one piece with $j$ vertices. The fourth column gives its contribution to $G$.

| Piece | $j$ | Mass | Gain | Variance |
| --- | ---: | ---: | ---: | ---: |
| Matching edge | $2$ | $1$ | $1/2$ | $3/16$ |
| Odd cycle | $j$ | $j/2$ | $j/4$ | $5j/64$ |
| Star with $k$ leaves | $k+1$ | $C$ | $C f((1-s)/C)/2$ | $(C/k)^2k(k+2)/16$ |

Per vertex the cycle variance is smaller than for a matching edge, with the same mass and gain. In the five possible star types

$$
(s,k)=(.60,1),\ (.60,2),\ (.74,2),\ (.74,3),\ (1,3),
$$

lower bounds on $300 C f((1-s)/C)/2$ are respectively $145,194,158,180,0$. With these bounds, the first four terms $n-G-1.91L+4V_Y/3$ contribute less than $-.07j$ on every piece. The checker verifies the six rational comparisons, including the matching edge, and the entropy constants by exponentiation. Thus for $n\ge30$ the total is below $2-.07n<0$.

## 7. Three through 29 vertices in the score

We bound the conditional mean from above by filling the largest scores first, subject to a small amount of compulsory mass at score zero. We measure mass in units of $2^{-n}$. When bits have been ignored through truncation, the event $E$ may take only a fraction of a given score class.

**Compulsory zeros.** We use these bounds only for $n<10$.

* If no star has $s=1$, there was no truncation. Let $m_0$ count the distinct scored edges. The empty subset, every marked singleton and every pair joined by an unscored graph edge belong to $\mathcal B$ and have score zero. If the graph has $M$ edges and $P$ marked vertices, then $2M\ge2(n-P)+P$, since unmarked vertices have at least two neighbors. Thus at least $n+1-m_0$ units are compulsory.
* If there is just one assigned star and it has $s=1$, the first removed independent set had a single neighbor. There may be a balanced remainder. Every vertex in this original independent set was a leaf and hence marked. Every subset of these leaves alone belongs to $\mathcal B$ and has score zero. There are $n-3$ original vertices outside this independent set, giving at least eight units even when some leaf bits have been ignored.
* In other cases use zero compulsory units.

After reserving these zeros, fill the remaining required mass from the highest scores downwards, splitting ties. This maximizes the conditional mean by exchange. Between successive cumulative masses, the resulting upper bound for $\bar q$ has the form $A+B/\theta$ with $A\ge0$. The constant $B$ may be negative because of the reserved zeros. Where this bound is positive, the derivative of $L\log(A+B/\theta)+\log\theta$ has the sign of

$$
A\theta-(L-1)B .
$$

This expression is nondecreasing. It suffices to test the endpoints of the intervals cut by the cumulative masses and $1/2,1$. A zero upper mean is impossible for a retained event with positive edge probabilities and contributes no maximum.

**Enumeration.** The [checker](check_scores.py) lists all block sizes with $b$ centers and $b<a'\le3b$ assigned leaves, using $a'=3b$ to represent any truncated ratio. For $a'=kb+r$ the block contributes $b-r$ stars with $k$ leaves and $r$ with $k+1$. Sorting these types preserves their joint score law. The balanced remainder uses every partition into twos and odd parts at least three. Scoring a matching edge gives counts $3,1$ at scores zero and one. A star gives $2^k$ zeros for an inactive center and $\binom{k}{j}$ occurrences of $jc_e$ for an active center. For a cycle, extend a binary string keeping its first and last bits and the count of adjacent pairs of ones, then add the closing pair. Convolve the counts on disjoint pieces.

Multiply scores by 300 to work with integers. Use the integer lower bounds for 300 times each star gain from Section 6. These comparisons follow by clearing denominators and exponentiating. To upper bound a logarithm the checker extracts powers of two and rounds the normalized mantissa up on a grid of step $2^{-32}$. Repeated squaring with upward rounding, halving whenever the mantissa reaches two and recording the exponent, preserves an upper bound. After 14 iterations it bounds the remaining logarithm by one, or zero for mantissa one, then divides by $2^{14}$.

All **16,858 profiles** and **519,220 endpoints** pass. The smallest certified margin is at least $0.027236$ bits. This proves (5) and completes the argument.

## 8. An extension to mixed components

For an antichain, call a vertex **low** if its generator contains no point belonging to three or more generators. On the other vertices, the high trace is the set of points in that generator belonging to at least three generators.

**Corollary.** A component also cannot satisfy (1) if the nonempty high traces are pairwise incomparable and the graph induced by the low vertices admits a fractional perfect matching. Here edge weights in that matching are nonnegative and sum to one at each low vertex. In particular, the low vertices may be partitioned into adjacent pairs and odd cycles.

For the proof, mark private points as before. The selection model in Section 2 extends to arbitrary incidence sets. A point is omitted if all its incident generators are absent. Take the union of the incidence sets of all omitted points. This is a canonical absent set with exactly the same omissions, and it is determined by the row. Thus again we condition fair bits on one event of probability $\theta$. Every incidence set meeting a low vertex has size one or two.

On each vertex with nonempty trace use the original generator with coefficient $1/h(S_v)$. These coefficients are strictly below $1/2$ by the single-fibre bound at a high point, since a point belonging to $d\ge3$ generators has omission probability at most $2^{-d}/\theta\le1/4$. The load at every high point is less than one by [Section 12A of the antichain proof](../antichains/frankl-antichains.pdf). Indeed its entire incident list has incomparable high traces, so that section gives a sum of reciprocals less than $d/(d+\log\theta+1)\le1$. Its argument uses only the generators in that list and condition (1).

Give low vertices coefficient $1/2$ on their enlarged sets. Every leaf is low and its only neighbor must be low to meet the matching constraint. Thus the load on every remaining point is at most one. Each vertex with nonempty trace contributes exactly one bit. If there are no low vertices, all loads are strict and the coefficients can be scaled up, a contradiction.

The fractional perfect matching yields the pair and odd cycle decomposition of Section 4, since the matching constraints imply Hall's inequality for independent sets. Write $n$ for the number of low vertices. Each scored edge $e$ has a distinct adjacent edge $b$ in the full graph, possibly leading to a vertex with nonempty high trace. This edge $b$ still has a two-element incidence set. Section 3 applies to $e$, including the insertion and deletion argument at a leaf. At $x=1/2$ we may add the bonus

$$
(1/2-q_b)/2
$$

to (4). For two nonleaves this follows by retaining the bound $q_b$ for the corresponding indicator. For a leaf it is explicit in the joint fibre proof.

For $n\ge10$ the proof of (5) for the balanced remainder alone needed no compulsory zeros and ignores any extra bits. It applies unchanged, with the one-bit contributions of the other vertices replacing the terms for truncated leaves. For $2\le n\le9$ the checker repeats the balanced calculation with no reserved mass. In this case $L=n/2$ and $G=n/4$. The required inequality without bonuses is

$$
\log(4\bar q)+(2/n)\log\theta\le1/2.
$$

Exponentiating base two and raising to the power $2n$ gives an integer comparison after clearing denominators. Of the 18 profiles, only three matching edges and two matching edges with a triangle require a further argument.

For either of these profiles, take any edge $b$ touching the scored vertices other than a scored matching edge. One has

$$
\log(4v)\le(82/25)v-5/8\quad(v>0)
$$

by maximizing the difference, using $(2.718\cdot.693\cdot82/25)^8>2^{21}$. For $b=ij$ apply the same upper-tail calculation to the score

$$
T=\frac{82}{25}\frac{Y}{L}+\frac14 X_iX_j .
$$

The checker verifies $\mathbb E[T\mid E]+(2/n)\log\theta\le5/4$. Between breakpoints the derivative of $A+B/\theta+(2/n)\log\theta$ has the sign of $2\theta-nB\ln2$, so endpoints suffice. There are 44 choices of a pair using the support and one extra vertex, which represents an arbitrary outside endpoint. The checker covers all 225 endpoints by integer comparisons. It follows that

$$
\log(4\bar q)+(2/n)\log\theta\le1/2+(1/2-q_b)/4.
$$

Choose one such adjacent edge for each scored edge and average with weights $c_e/L$. The available bonus is at least the required correction. This proves the corollary.

## Reproduction and scope

Run in this directory with Python 3.10 or later and assertions enabled. The checker uses only the standard library. The comparison should produce no differences.

~~~sh
python3 -IB check_scores.py > actual.txt
diff -u scores.txt actual.txt
~~~

The [transcript](scores.txt) records the profile counts and certified margins. As a consistency check, direct enumeration of every bit string reproduces all 107 score distributions through 11 vertices. The checker verifies the scalar inequalities and the finite range. The reductions, entropy inequalities and proof of coverage require mathematical review. The general antichain case remains open, including mixed components outside the sufficient conditions proved here and in the earlier drafts.
