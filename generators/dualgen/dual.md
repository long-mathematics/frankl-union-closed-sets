# Mean frequency for linear generators of point degree three

Let a nonempty finite system of distinct generators be $k$-uniform and linear, meaning that two generators intersect in at most one point. Suppose each ground point is in exactly three generators. Count each distinct union once, including the empty union. Write $\overline p$ for the arithmetic mean over points of the fraction of unions containing that point.

**Theorem.** For every $k\ge4$ we have $\overline p>0.5297$. The following stronger lower bounds hold. Each entry is strict.

| $k$ | Lower bound | $k$ | Lower bound | $k$ | Lower bound |
|---:|---:|---:|---:|---:|---:|
| 4 | .5297 | 14 | .7936 | 24 | .8547 |
| 5 | .5847 | 15 | .8038 | 25 | .8575 |
| 6 | .6276 | 16 | .8127 | 26 | .8600 |
| 7 | .6624 | 17 | .8206 | 27 | .8621 |
| 8 | .6911 | 18 | .8275 | 28 | .8639 |
| 9 | .7153 | 19 | .8336 | 29 | .8655 |
| 10 | .7358 | 20 | .8390 | 30 | .8668 |
| 11 | .7535 | 21 | .8438 | 31 | .8680 |
| 12 | .7688 | 22 | .8479 | 32 | .8689 |
| 13 | .7820 | 23 | .8516 | $\ge33$ | .8660 |

In particular at least one point exceeds the indicated threshold. No girth condition beyond linearity is needed. The entropy argument alone gives $\overline p>0.4555$ at $k=3$. A [separate local inequality](cubic.md) strengthens this to $\overline p\ge1111/2182>0.5091$. The statement about the mean has a different scope from the pointwise bounds in [the high-girth argument](https://github.com/1337isnot1337/solved-conjectures/blob/c55315795107a6066f6203446ec8d0b6c2398fc2/results/frankl-generator-families/HIGH-GIRTH.md). Omitting the empty union only increases frequencies.

## Dual triples

Make one vertex for each of the $n$ generators. A ground point becomes the triple of vertices corresponding to its incident generators. This gives a linear, $k$-regular triple system. Call a vertex set valid if it is a union of triples, or equivalently if every vertex it contains belongs to a triple wholly inside it.

Each union $U$ of generators gives the valid set $S$ of generators not contained in $U$. Indeed $S$ is precisely the union of the triples for points outside $U$. Conversely, for a valid set $S$, take the union of all generators outside $S$. Every generator in $S$ omits from this union at least one of its points, witnessed by a triple inside $S$. Thus the constructions are inverse. A point is absent from the original union exactly when its triple is wholly in $S$.

Write $N$ for the number of valid sets. Let $S$ now be a uniform valid set, and let $\theta=1-\overline p$ be the mean probability that a triple is wholly in $S$. We bound $\ln N$ from above using $S$ and from below using a different distribution on valid sets. All entropies use natural logarithms.

## Counting deletions in a uniform valid set

For vertex $i$, let $D_i$ be the number of its incident triples for which both other vertices are in $S$. Let $P_j$ be the expected fraction of vertices in $S$ with $D_i=j$, and $Q_j$ the corresponding expected fraction outside $S$. Write $s=\Pr(i\in S)$ for a uniformly random vertex, so $s=\sum_jP_j$. Validity implies $P_0=0$.

An absent vertex may be added exactly when $D_i\ge1$. Addition and valid deletion pair up, preserving $D_i$. Consequently the expected fraction of occupied vertices whose deletion breaks validity is $2s-1+Q_0$. Among occupied vertices with $D_i=1$ this blocked fraction, measured relative to all vertices, is $P_1-Q_1$.

For a fixed valid set, each occupied vertex of degree one blocks deletion of the other two vertices in its unique full triple. These are all the obstructions. If a full triple has two degree-one vertices, its four blocking incidences hit only three vertices. A triple with three degree-one vertices has six incidences hitting three vertices. In either case, the overcount is at least half the number of degree-one vertices blocked there. A blocked degree-one vertex occurs in exactly one such triple. Counting and then averaging gives
```math
2s-1+Q_0\le 2P_1-\tfrac12(P_1-Q_1),
\qquad 3P_1+Q_1-4s-2Q_0\ge-2. \tag{1}
```

## Entropy upper bound on a star

The star at $i$ consists of the center bit $C=1_{i\in S}$ and the $2k$ other bits of its incident triples, grouped into disjoint pairs by linearity. Let $J$ count occupied neighbors in this star and $D=D_i$ count completely occupied pairs. For $x>1$, $y>0$, $v\ge1$, weight a possible star configuration by
```math
x^{CD}y^{J-2kC}v^{3C1_{D=1}+(1-C)1_{D=1}-4C-2(1-C)1_{D=0}}.
```
Exclude $C=1,D=0$. With $M=1+2y$, the total weight is
```math
Z=(1+y)^{2k}+(v^{-2}-1)M^k+(v-1)ky^2M^{k-1}
 +\frac{(xy^2+M)^k-M^k+(v^3-1)kxy^2M^{k-1}}{y^{2k}v^4}.
```
Indeed each pair has weight $M$ over its three incomplete patterns. The two center choices give the first three terms and the last term respectively.

The star entropy is at most $\ln Z$ minus the expected log weight by nonnegativity of relative entropy. Averaged over centers, $\mathbb E CD=k\theta$, $\mathbb E J=2ks$, and the mean exponent of $v$ is at least $-2$ by (1). Each bit lies in $2k+1$ stars. Shearer's inequality therefore gives
```math
\frac{\ln N}{n}\le\frac{\ln Z-k\theta\ln x+2\ln v}{2k+1}. \tag{2}
```
For completeness, expanding each star entropy in one common order gives at least the sum over its vertices of the entropy of each bit given all preceding bits. Sum these inequalities over stars and use the chain rule.

## Erasing isolated vertices in a Bernoulli sample

Select each vertex independently with probability $t\in(0,1)$, giving a random set $T$. Keep exactly the vertices in triples wholly contained in $T$, producing a valid set $R$. For each vertex the probability of selection followed by erasure is
```math
a=tq^k,\qquad q=1-t^2,
```
since the $k$ pairs through that vertex are disjoint. Write $h$ for binary entropy. We will prove
```math
\frac{\ln N}{n}\ge h(t)-\int_0^1(b+Bu)h\!\left(\frac{a}{b+Bu}\right)\,du, \tag{3}
```
where
```math
b=q^k,\qquad
B=2(1-t)t^2q^{k-1}\sum_{j=0}^{k-1}
\left(1-\left(\frac{t}{1+t}\right)^2\right)^j .
```

To bound $H(T\mid R)$, assign independent continuous uniform ranks in $[0,1]$, independent of $T$, and decode the bits of $T$ in increasing rank order. The chain rule holds for every order. When decoding $i$ with rank $1-u$, we know $R$ and all previously decoded selected vertices. There is uncertainty only if $i\notin R$ and no pair through $i$ is wholly among the known selected vertices. Call this observable event $E$. The probability of $E$ and $i\in T$, conditional on the rank of $i$, is exactly $a$.

If $i\notin T$ and no pair through $i$ is wholly in $T$, the contribution to $\Pr(E)$ is $(1-t)q^k$. Otherwise, still with $i\notin T$, take the first pair $`\{j,\ell\}`$ wholly in $T$ in a fixed ordering of these pairs. For $E$ to occur at least one endpoint, say $j$, must have been erased and have rank greater than that of $i$. Before requiring this to be the first such pair, the probability of $i\notin T$, $j,\ell\in T$, and $j$ erased and later is
```math
(1-t)t^2q^{k-1}u.
```
Indeed the other $k-1$ pairs through $j$ are disjoint and avoid $i,\ell$.

Conditioned on these events, the remaining bits, apart from the three fixed bits, are independent across blocks. Each block is either a single Bernoulli bit or a pair of Bernoulli bits conditioned to avoid $11$. The latter pair has nonpositive covariance and each marginal equals $t/(1+t)$. Two decreasing functions of disjoint coordinate sets have nonpositive covariance in this product of blocks. For one block this follows from the covariance of the two bits, or is equality for a constant function. For independent blocks, condition on the last block and use the result on the other blocks. The two conditional means remain decreasing functions on disjoint coordinates of the last block, completing the induction. Iteration gives the product upper bound for any number of nonnegative decreasing functions on disjoint sets of coordinates.

The endpoints of an earlier pair through $i$ belong to different blocks, since no pair of vertices occurs in two triples. Its conditional probability of being incomplete is at most $1-(t/(1+t))^2$. Thus requiring all $`j'`$ earlier pairs to be incomplete contributes at most the $`j'`$ th power of that quantity. Sum over pair positions and both possible erased endpoints. Including the cases above gives
```math
\Pr(E\mid \text{rank of }i=1-u)\le a+(1-t)q^k+Bu=b+Bu.
```
Given this rank, the conditional entropy of the bit given the decoder's information is at most $w h(a/w)$ for $w=\Pr(E\mid \text{rank of }i=1-u)$, by concavity on $E$ and determinism elsewhere. The function $w\mapsto w h(a/w)$ is increasing for $w\ge a$. Integrating and summing bounds $H(T\mid R)$. Since $\ln N\ge H(R)=nh(t)-H(T\mid R)$, this proves (3).

## Exact comparisons and the infinite tail

For the finite table set $c=b+B$ and $F(z)=z^2\ln(z)/2$. Direct integration gives the right side of (3) as
```math
L=h(t)+a\ln a+\tfrac12 a-
\frac{F(c)-F(b)-F(c-a)+F(b-a)}{B}.
```
For each indicated lower bound $f$ the accompanying program checks
```math
(2k+1)L-\ln Z+k(1-f)\ln x-2\ln v>0.
```
In view of (2), this excludes $\theta\ge1-f$. The rational parameters are in the table in `verify_dual.py`. The logarithm routine reduces each argument to $[1,2]$ by powers of two. For the reduced argument $w$, put $z=(w-1)/(w+1)$. It sums the series for $`2\mathop{\mathrm{atanh}}\nolimits(z)`$ through degree 79 with outward integer rounding. The remainder is at most $2z^{81}/(81(1-z^2))\le z^{81}$. Run `python3 verify_dual.py` to reproduce all comparisons.

For every $k$, take $t=1/2$ in (3). Then $a=b/2$, $b=(3/4)^k$ and $B\le3b$. By concavity and monotonicity of $w h(a/w)$, the entropy loss in (3) is at most $(5/2)b h(1/5)$. On the other hand, applying Shearer's inequality to the triples alone and grouping their eight patterns by whether all three bits equal one gives
```math
\frac{\ln N}{n}\le\frac{h(\theta)+(1-\theta)\ln7}{3}
=\ln2-\frac13 D_{\rm KL}(\mathrm{Bern}(\theta)\Vert\mathrm{Bern}(1/8)).
```
Here we used concavity to average over triples. Hence
```math
D_{\rm KL}(\mathrm{Bern}(1-\overline p)\Vert\mathrm{Bern}(1/8))
\le\frac{15}2 h(1/5)(3/4)^k. \tag{4}
```
At $\theta=.134$ the divergence exceeds the right side for $k=33$, as the last exact comparison verifies. It increases for $\theta>1/8$, proving the tail bound. In fact (4) proves uniform convergence of the mean to $7/8$ as $k\to\infty$.
