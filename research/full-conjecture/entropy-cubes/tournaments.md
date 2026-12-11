# How much does near-maximum entropy tell us about height?

Research draft for independent review · 11 December 2026 · [Height cutoff](cutoff.md) · [Finite checks](tournament_checks.txt)

The [fixed-height theorem](cutoff.md) applies to a random member $X$ of a union-closed family of size $m$. Here we test the importance of its entropy deficit $\Delta=\ln m-H(X)$. We show that **the order $\log\log m$ for the necessary height is sharp if $\Delta=O((\ln\ln m)^2)$ is allowed**. For the uniform law the required height could still be much larger.

More precisely, in the class of laws satisfying that deficit bound and with all point probabilities below half, the theorem implies
$$
h\ge\log_2\ln m-3\log_2\log_2\ln m-O(1).
$$
Indeed take $t=(1+1/(h+2))/2$ there and use $\bar r\le h$ to obtain
$\ln m\le (2+h\ln2+\Delta)(h+2)\exp(2)\,2^h$. It suffices to consider $h\le\log_2\ln m$ before taking logs.

We construct examples with full support, all probabilities below half and
$$
h\le (8+o(1))\log_2\ln m,\qquad \Delta=O((\ln\ln m)^2).
$$
Every family in the construction actually has a **strict majority point under uniform counting**. These are obstructions to strengthening an entropy argument and give no counterexample to Frankl.

## 1. An orientation with no large one-way cut

Let $a\ge2$ be an integer, $k=2^a-1$, $r=2a$. On the $k$ nonzero binary vectors of length $a$ form all triples $\{x,y,x+y\}$ for distinct $x,y$, using addition modulo two. Each unordered pair occurs in exactly one triple. Orient the three edges of every triple cyclically, independently choosing one of the two directions with equal probabilities. Every vertex then has outdegree and indegree $(k-1)/2$.

There is a choice with **no disjoint $r$-sets $S,T$ having all edges directed from $S$ to $T$**. For fixed disjoint sets, if one triple contains two cross edges, cycle orientation makes the event impossible. Otherwise the $r^2$ requirements are independent, with probability $2^{-r^2}$ of success. The union bound is at most $k^{2r}2^{-r^2}<1$. Fix such a tournament.

## 2. A union-closed family with short chains

Replace each vertex $i$ by a disjoint block $V_i$ of $N\ge3$ points. For each $x\in V_i$ make a generator
$$
A_{i,x}=(V_i\setminus\{x\})\ \cup\ \bigcup_{i\to j}V_j .
$$
Take the family of all unions, including the empty union. There are $kN$ different generators, since just one block is partial and it identifies $i$ and $x$.

Every union has **at most one partial block**. Each nonempty block is full or misses one point. If two different blocks were partial, both would have contributed generators, but the directed edge between them makes one full.

Consider a sequence of single-generator additions starting at the empty set, every step strictly increasing the union. This suffices to bound height, since every chain can be reached in order by successively adding generators of its members and skipping unchanged steps. Call a step an activation if some previously empty block becomes nonempty.

* At most $2r-1$ activations can occur. If there were $2r$, the first $r$ activation centers would be distinct, since repeated use of a center activates no new block. From each of the next $r$ activations choose a newly occupied block. These $r$ blocks are distinct and disjoint from the early centers. All their edges must point **toward** those centers, since the reverse direction would already have filled the block.
* Any strict step without activation fills the only partial block. It cannot make a new one. An activation creates at most one partial block, so at most as many steps occur without activation as with it.

Thus $h\le4r-2=8a-2$. Also the set of occupied blocks is specified by just the set of activation centers. Specifying a partial block and its missing point if present finishes the description. Therefore
$$
kN+1\le m\le (1+kN)\sum_{j=0}^{2r-1}\binom kj
\le(1+kN)(1+k)^{2r-1}. \tag{1}
$$

## 3. Three different probability laws

**Uniform on the generators.** Write $P$ for this law. Every point has probability
$$
p_0=\frac{N(k-1)/2+N-1}{kN}
=\frac12+\frac1{2k}-\frac1{kN}.
$$
For each fixed $a$, (1) gives $\Delta=O_a(1)$ even as $N\to\infty$. Thus a limiting positive frequency gap valid for **all laws of bounded deficit** at height at most $8a-2$ can be no larger than $1/(2(2^a-1))$. In particular exponential dependence on a height cap is necessary in that version of the problem. The deficit bound in this statement can depend on the height cap.

**Uniform on the whole family.** Write $U$ for this law. Each nonempty union has size at least $kN/2+(N-2)/2$. There are strictly more than $kN$ nonempty unions, since the full ground is an extra union. The total excess in size above $kN/2$ on the nonempty rows exceeds the loss $kN/2$ at the empty row. Thus the average size exceeds half the ground size, proving strict majority for at least one point.

**A law below half.** Let $P'=(1-1/k)P+(1/k)\delta_{\varnothing}$, where $\delta_{\varnothing}$ denotes the point mass at the empty set. Each marginal is below $1/2-1/(2k^2)$. For full support use
$$
X\ \sim\ (1-\varepsilon)P'+\varepsilon U,\qquad \varepsilon=1/(4k^2).
$$
The increase of a marginal is at most $\varepsilon$, so each remains below half. Concavity of entropy gives $H(X)\ge(1-1/k)\ln(kN)$ since $H(U)=\ln m$ is largest.

Now take $N=2^k$ and let $a$ grow. By (1), $\log_2 m=k+O(a^2)$ and
$$
\Delta\le\ln(m/(kN))+\ln(kN)/k=O(a^2).
$$
As $a=(1+o(1))\log_2\ln m$, this proves the claimed upper construction. It also explains why extending the height method requires control over actual multiplicities. The generators can carry almost all of the entropy while differing substantially in frequency from the full family.

## Reproduction

Run `python3 -IB check_tournaments.py` in this directory. The [checker](check_tournaments.py) builds finite examples, verifies the tournament condition, and computes the actual closure, height and marginals. The probabilistic existence argument and the asymptotics above are independent of the computations. This work was prepared with AI assistance.
