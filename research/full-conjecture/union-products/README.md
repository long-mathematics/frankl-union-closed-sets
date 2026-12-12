# An entropy inequality for all pairwise unions of two families

Research draft for independent review · 11 December 2026 · [Ongoing research](../../ongoing.md) · [An alternative using only one side of a split](components.md)

**Update.** The [averaged two-family inequality](equivalence.md) is equivalent to Frankl. It also yields an equivalent linear program using projection sizes of a single family, and an equivalent local condition using two independent stable families. The unrestricted statements remain open.

For a [sunflower with at least 16 petals](sunflowers.md), the product inequality holds against any union-closed family using an order that reads the exterior and core before the petals. The [two-sunflower theorem](sunflower-pairs.md) permits both families to use fixed weights with a small contribution from each core.

The [block rising map](rising.md) proves the weighted product inequality on any ground when one family consists of all unions of disjoint blocks. For $n\ge1000$ it also establishes the local comparison for restrictions containing all unions of at least $k$ blocks when $k\le0.47n$.

We give an inequality for two possibly different union-closed families on up to five points. It extends to products on arbitrarily many points. Applied to the fibres of a larger family it compares **the actual sizes of the fibres** and their point frequencies. A proof of this inequality in all dimensions would imply Frankl. We give a ten-point obstruction to this particular choice of weights.

A [different argument](components.md) allows arbitrary structure on one side of a coordinate split. For **each** point of a counterexample, the generators avoiding it must have a component with [at least six generators on at least seven points](overlap.md). In that component at least a quarter of generator selections repeat unions. A [distributive restriction](ideals.md) retaining at least half the family suffices to prove Frankl for the whole family. The [layer comparison](shadows.md) covers restrictions containing all unions of at least $k$ blocks out of $n\ge\lceil16k/7\rceil+6$. The [earlier argument](dense.md) gives examples that escape both the packing and ordering tests.

## 1. The weights and the theorem

For any nonempty family $A$ on a finite ground write $p_i(A)$ for its uniform frequency at $i$ and $q_i(A)=1-p_i(A)$. Read a uniform member by repeatedly querying a **most frequent varying point among the remaining possibilities**, breaking ties uniformly. The remaining possibilities are exactly the members consistent with all the answers so far. At each query charge the binary entropy in nats of the answer to its point. Denote by $w_i(A)$ the expected total charge to point $i$. Thus a singleton family receives zero weight. With $R$ the set of possible first points, $A_{j,b}$ the two subfamilies for bit $j$ and $f$ binary entropy,
$$
 w_i(A)=\frac1{|R|}\sum_{j\in R}\left(
 {\bf1}_{i=j} f(p_j(A))+
 \sum_{b=0}^1\frac{|A_{j,b}|}{|A|} w_i(A_{j,b})\right)
$$
when $|A|\ge2$. In particular all weights are nonnegative and $\sum_i w_i(A)=\ln|A|$ by induction.

**Theorem.** Let $A,B$ be nonempty union-closed families on the same ground of size at most five. They need not contain the empty member or have the same union. Set $A\vee B=\{a\cup b:a\in A,b\in B\}$, counting distinct results. Then
$$
 \boxed{\quad
 \ln |A\vee B|\ \ge\ \sum_i\big(w_i(A)q_i(B)+w_i(B)q_i(A)\big).
 \quad} \tag{1}
$$
The proof is by [exhaustive integer comparison](#4-proof-of-the-finite-theorem). Taking $A=B$ gives $\sum_i w_i(A)(2p_i(A)-1)\ge0$. The use of two different families is important for the application to projections.

**Products.** Suppose $A$ is the Cartesian product of families on disjoint blocks, meaning that all combinations of their members occur. Its weights on each block are exactly the weights calculated within that block alone. This follows by induction on the number of varying points. Conditional on the first query being in a given block, the tie rule there is uniform among its own maximizers. The resulting children are products with only that block changed. For every other block the conditional expected charge is unchanged. This proves the assertion for any distribution of the first block consistent with the tie rule.

Consequently (1) holds whenever $A,B$ admit a common partition into blocks of size at most five on which each is a Cartesian product. Indeed $A\vee B$ then has the same factorization with each factor replaced by the corresponding product of unions. Sum (1) over the blocks.

## 2. A test using fibres

Let $\mathcal F$ be union-closed on disjoint grounds $S,T$. For each occupied trace $s$ on $S$ let $A_s$ be the family of traces on $T$ over it, and $m_s=|A_s|$. Each $A_s$ is union-closed and
$$
 A_s\vee A_t\subseteq A_{s\cup t}.
$$
Suppose each pair of fibres satisfies (1), including equal pairs. For example, $|T|\le5$ suffices, or the common block condition can be checked **separately for each pair**.

Draw $s,t$ independently from the same probability vector $\mu$ on occupied traces. Put $\bar w_i=\sum_s\mu_s w_i(A_s)$ and $\bar p_i=\sum_s\mu_s p_i(A_s)$. Averaging (1) gives
$$
 \boxed{\quad
 \mathbb E\ln\frac{m_{s\cup t}}{\sqrt{m_s m_t}}
 \ \ge\ \sum_{i\in T}\bar w_i(1-2\bar p_i).
 \quad} \tag{2}
$$
The sum of the weights is $\mathbb E\ln m_s$. In particular if this sum is positive and the left side is nonpositive then some point of $T$ occurs with probability at least half when sampling a trace and then a uniform member over it.

For $\mu_s=m_s/|\mathcal F|$, the member law is uniform. Thus in a strict counterexample, whenever at least one fibre has more than one member, the expected log size of the fibre **must increase** when taking the union of two prefix traces. Quantitatively, with $D$ an upper bound on the degrees on $T$, the required gain is at least $(1-2D/|\mathcal F|)\mathbb E\ln m_s$. This test applies even if the candidates specify only the fibre counts and degree cap, provided the pair hypothesis is available. For example, counts nonincreasing under inclusion already suffice to prove abundance on $T$.

**A single prefix point.** Suppose $S=\{x\}$ and both fibres admit a common factorization as above. If $x$ is deficient then $m_0>m_1\ge1$. Write $\alpha=m_0/(m_0+m_1)$. The left side of (2) is
$$
 \alpha(1-\alpha)\ln(m_1/m_0)<0.
$$
Thus some other point has frequency **strictly above half**. More precisely its frequency is at least
$$
 \frac12+\frac{\alpha(1-\alpha)\ln(m_0/m_1)}
 {2(\alpha\ln m_0+(1-\alpha)\ln m_1)} .
$$
This argument would work on every ground if one could find nonnegative weights summing to log size for the two fibres, satisfying the two self comparisons and the cross comparison. The displayed greedy rule does not do this in general.

## 3. Two limitations of the rule

**A fixed order fails on four points.** Number bits from least to most significant, identifying a row with its binary mask. Let
$$
 A=\{1,5,6,7,9,10,11,13,14,15\},\qquad B=\{12,14\}.
$$
Both are union-closed. If the order is chosen by original frequency with uniform tie breaking and never updated, the right side of (1) exceeds $\ln 3=\ln|A\vee B|$. The [integer check](check_limits.py) averages the six possible orders of the last three bits for $A$.

**The conditional rule fails on ten points.** Let $U$ have eight points, choose disjoint triples $P,Q\subset U$ and put
$$
 G=\{a\subseteq U:|a|\ge4\}\cup\{P,Q\}.
$$
Use two further points $y,z$ and the families
$$
 A=2^U\ \cup\ \{a\cup b:a\in G,\ b\in\{\{y\},\{y,z\}\}\},
 \qquad B=\{U,U\cup\{y\},U\cup\{y,z\}\}.
$$
The family $G$ is upward closed, so $A$ is union-closed. Also $A\vee B=B$. Here $|G|=165$, $|A|=586$, and $y$ occurs 330 times compared with at most 328 occurrences for each point of $U$. Thus the greedy rule starts with $y$. Put $p=165/293$. The weights for $y,z$ are $f(p),p\ln 2$ in $A$, since conditional on $y$ being present, $z$ is an independent fair bit. In $B$ the weights are $f(2/3),(2/3)\ln2$. The other points make no contribution to (1). Its right side exceeds the left by
$$
 \frac13 f(p)-p\ln(3/2)>0.
$$
Equivalently $293^{293}2^{495}>165^{165}128^{128}3^{495}$. If we read all eight points of $U$ first in $A$, the new excess is $p(f(2/3)/2-\ln(3/2))<0$. Thus the pair itself admits a better cross comparison. Both families have abundant points. This failure concerns the weighting rule alone. [Checks](limits.txt)

## 4. Proof of the finite theorem

It suffices to work on five points by adjoining unused points, which do not affect the algorithm. The [verifier](check.cpp) enumerates all nonempty union-closed families and evaluates the recursive definition directly. The exact [replay](checks.txt) gives 2,771,103 families, 29,327 first-factor representatives, 42,739,482,736 pair comparisons, and 82,441 comparisons requiring the second test below. All the latter had identically zero prime coefficients.

**Coverage.** A family is a 32-bit mask of its rows. Process row indices in descending order, first skipping and then including if possible. All unions of a new row with earlier selected rows have greater indices and must already be present. This enforces precisely union closure. Every nonempty proper union-closed subfamily has a smaller mask and is processed earlier. The two children at every split are among these subfamilies.

The weights are equivariant under relabeling because ties are averaged. For any pair, take a larger factor first, permute the points to minimize its family mask, and apply the same permutation to the second. For each retained first factor the program tests **all** second factors of at most its size. The union product mask is computed by OR-ing four table entries. Each table entry is the union of the contributions of its selected row indices in one byte of the second mask. A single selected row $b$ contributes all $a\cup b$ with $a\in A$.

**Integer representation.** Write $\nu(k)$ for the vector of prime exponents of $k$ for the eleven primes through 31. For $D=8640$ store a vector for each point whose dot product with the natural logs of the primes is $D|A|w_i(A)$. At a split into children of sizes $u,v$ with $m=u+v$, add
$$
 D\big(m\nu(m)-u\nu(u)-v\nu(v)\big)
$$
to the queried point and include the vectors of both children. Average over tied choices. Denominators divide the product of the least common multiples of $1,\ldots,j$ for $j=1,\ldots,5$, namely $8640$, since at least one varying point disappears per level. All divisions are checked. The sum over points must equal $Dm\nu(m)$.

**Signs.** Multiply the residual in (1) by $D|A||B|$. Its prime coefficient vector has absolute sum at most $105D|A||B|$. Indeed $\|\nu(k)\|_1\le5$ for $k\le32$. Each split adds absolute mass at most $10Dm$, with at most five levels and averaging over ties. Thus each family's vectors have total absolute mass at most $50Dm$ and the left term adds at most $5D|A||B|$.

The first comparison replaces each log by its floor after scaling by $2^{28}$. An integer result greater than the coefficient bound certifies strict positivity. Otherwise form the exact vector, accepting equality for the zero vector. Any remaining comparison must clear the same error test with scale $2^{76}$. The tables are computed by rational arithmetic using the positive series for $\ln((1+x)/(1-x))$ through degree 99 and tail bound $2x^{101}/(101(1-x^2))$, after reducing to $x\in[0,1/3]$. Each floor is checked at both endpoints. Signed 32-bit vector entries suffice even before dividing by up to five ties, since $5\cdot50D\cdot32<2^{31}$. The coarse and fine dot products use signed 64-bit and 128-bit integers respectively, since $105D\cdot32^2\cdot4\cdot 2^k$ fits at the corresponding scale $k$.

## Replay

Use a C++20 compiler with 128-bit integer support and Boost.Multiprecision headers. OpenMP only parallelizes the outer loop. The Python example checker uses the standard library.

~~~sh
g++ -std=c++20 -O3 -march=native -fopenmp check.cpp -o /tmp/frankl-union-products
OMP_NUM_THREADS=14 /tmp/frankl-union-products | diff -u checks.txt -
python3 -IB check_limits.py | diff -u limits.txt -
~~~

The proof, calculations and software were prepared with AI assistance. The replay is a check of the finite statement and examples, with the mathematical reductions and implementation subject to independent review.
