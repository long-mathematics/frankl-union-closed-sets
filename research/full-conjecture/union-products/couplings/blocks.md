# Dependence within pairs of columns

[Two-point coupling](README.md) · [Earlier bit criterion](../../../../tensor/amplification/descent/blocks/signals.md) · [Research log](../../../ongoing.md)

**Research draft, 26 December 2026 UTC.** The half-frequency criterion below allows a different law on each pair of points in each class. It includes the Cartesian powers of the three-member chain which obstruct the corresponding criterion on individual bits. We first prove a transfer principle for fixed block size. The only local hypothesis is an entropy inequality on that many points. The ground of the original family can be arbitrarily large compared with the logarithm of the number of rows.

## 1. Statement

Let $F$ be a finite union-closed family of $m>1$ rows. Use bits, $L=\log_2 m$, and let $P$ be the maximum point frequency of the uniform row. Write $X$ for the uniform row restricted to any fixed set of columns. Partition the chosen columns into blocks $V_j$ of size at most $d$, and write $X_j$ for the block word. The partition is common to all rows. Take any finite signal $B$ about $X$. Put
$$
       C=\sum_j H(X_j\mid B)-H(X\mid B).
$$
This is the expected total correlation between blocks. Dependence within a block is unrestricted.

**Theorem.** For $d=2$, along any sequence with $m\to\infty$,
$$
       H(X\mid B)=L-o(L),\qquad C=o(L)
       \quad\Longrightarrow\quad \liminf P\ge1/2.                    \tag{1}
$$
The signal, projection and partition can vary with the family. For example, partition the rows into $m^{o(1)}$ classes with the uniform row in each class having independent blocks of size one or two. With all columns retained (1) applies immediately. The classes do not have to be union-closed.

More generally (1) holds for any fixed $d$ for which the following **local hypothesis** holds on all grounds of size at most $d$. For a pair of probability laws put
$$
        J(\mu,\nu)=\max_{\text{couplings}} H(U\cup V),
                  \qquad U\sim\mu,\quad V\sim\nu .
$$
For each admissible $\mu$ there must be a vector $a(\mu)$ in the convex hull of the entropy increments of the different point orders, satisfying for all admissible $\mu,\nu$
$$
        J(\mu,\nu)\ \ge\ \sum_i
               [q_i(\nu)a_i(\mu)+q_i(\mu)a_i(\nu)].                 \tag{2}
$$
Here $q_i$ is the omission probability. Admissibility means union-closed support and probabilities weakly increasing under inclusion on that support. The [two-point theorem](README.md) proves (2) for $d=2$, including the one-bit case. We do not assume (2) for larger grounds.

## 2. Coupling the blocks with appreciable entropy

The following observations apply on a fixed finite alphabet of subsets. The function $J$ is uniformly continuous in the two input laws. Indeed take an optimal coupling and change the two words separately to the new marginals by maximal couplings with the old marginals. The chance that the output changes is at most the sum of the total variation distances. Use entropy continuity in both directions.

We claim
$$
       G(\mu)=J(\mu,\mu)-H(\mu)\ge0,\qquad
       G(\mu)=0\ \Longleftrightarrow\ \mu\text{ is admissible}.       \tag{3}
$$
Using identical inputs gives the inequality. If the support is not union-closed, choose two positive atoms whose union is missing. In the identical coupling move a common small mass from each of their diagonal cells to the two cross cells. The new output atom gives a strict entropy increase for small enough mass. If there are positive comparable atoms with the smaller set more likely, the same move transfers output mass from the more likely atom to the less likely one. Conversely, for admissible $\mu$ the union stays in its support and $-\log_2\mu(U\cup V)\le-\log_2\mu(U)$ in every coupling. Cross entropy bounds output entropy from above. This proves (3).

Given class $b$, write $\mu_{jb}$ for the law on block $j$, $h_{jb}=H(\mu_{jb})$, and $C_b$ for the total correlation between blocks in this class. Thus $\mathbb E C_b=C$. For any order of the blocks, the sum of the expected divergences from $\mu_{jb}$ of their conditional laws given their respective pasts equals $C_b$ by the chain rule. In any joint generation of two rows we may at each step couple the two next laws given the two pasts, using for each marginal its own conditional law. This preserves the prescribed input laws by induction. Conditioning on both pasts bounds each output entropy increment from below.

Fix a positive cutoff $\tau$. A block in class $b$ is called large here if $h_{jb}>\tau$. The expected number of such blocks is $O_\tau(L)$ since $\mathbb E\sum_j h_{jb}=L+o(L)$. On any list of this expected length, replacing the optimal coupled entropy of the next conditional laws by $J$ at the corresponding class marginals costs $o(L)$ in total, provided each arm has the prescribed conditional law given the class names. For a fixed total variation tolerance, Pinsker bounds the expected number of exceptions by a constant times $C=o(L)$ for each arm. Each exception costs at most $d$. Uniform continuity controls the rest, after which the tolerance tends to zero. The order may depend on the class names but is fixed before generating the words.

Take the same class in both arms. Read all small blocks first, identically, and then couple successive large blocks optimally. The entropy of the initial common word is at least the sum of its block entropies minus $C_b$. Since the union is supported on at most $m$ words, we obtain
$$
                    \mathbb E_b\sum_{j:h_{jb}>\tau}G(\mu_{jb})=o(L).
                                                                    \tag{4}
$$
Indeed the input block entropies already sum to $L+o(L)$ in expectation. By (3) and compactness, for every fixed positive distance from the admissible laws only $o(L)$ large blocks in expectation can lie farther away.

Assign weights separately to each block law in each class. For large blocks choose a nearest admissible law in total variation and take its convex combination of orders from (2), computing the actual increments under the original block law. On every small block use a fixed point order common to all classes. All weights sum on their block to $h_{jb}$. They also satisfy
$$
           \sum_{i\in D}a_i(\mu)\le H_\mu(U_D)                     \tag{5}
$$
for every subset $D$ of the block. Indeed each selected increment can only increase if one conditions just on the previous selected coordinates. When several assignments for the same law are possible, fix one at this cutoff.

## 3. Small blocks

Two estimates for independent inputs suffice. First for any weights satisfying (5) we have
$$
 H(U\cup V)\ge H(U\cup V\mid V)\ge\sum_i q_i(\nu)a_i(\mu),           \tag{6}
$$
by averaging projections to the complement of $V$. This pays for the $\mu$ side alone.

Second, if both input entropies are at most $2^{-k}$ with $k\ge1$, use the same order for both vectors of weights. Then
$$
 H(U\cup V)\ge\sum_i [q_i(\nu)a_i(\mu)+q_i(\mu)a_i(\nu)]
                    -\frac{3d}{k}[H(\mu)+H(\nu)].                  \tag{7}
$$
Here are details of the uniform error, which matters when the number of tiny blocks is very large. For omission forecasts $x,y$ the defect of the independent bit bound expands as
$$
 (\ln2)[x h(y)+y h(x)-h(xy)]
      =\sum_{j\ge2}\frac{(x-x^j)(y-y^j)}{j(j-1)} .
$$
Expand the logarithms, or use continuity at the endpoints. The diagonal sum for $x$ is at most $3\min(x,1-x)$. For $x\le1/2$ bound by $x^2$. Otherwise set $s=1-x>0$ and split at $N=\lceil1/s\rceil$. Use $x-x^j\le(j-1)s$ up to $N$ and one afterwards, giving $Ns^2+1/N\le3s$. The case $x=1$ is immediate. Twice a product is bounded by the sum of the squares, so the bit defect in bits is at most $3[\min(x,1-x)+\min(y,1-y)]$.

Read the two inputs in the common order. Conditioning on both pasts gives the term $h(xy)$ for the output. Independence separates the two cross terms on averaging. For either input, the expected smaller forecast probability is at most the smaller marginal probability $z$. This satisfies $z\le h(z)\le H(\mu)\le2^{-k}$ on the first side, so $kz\le h(z)\le H(\mu)$ and analogously on the other side. Summing proves (7).

## 4. Independent class names

Draw independent class names $b,b'$. We shall pay the target (2) on each block up to total expected error $o(L)$. For fixed cutoff $\tau=2^{-k}$, first read all blocks small on at least one side. Generate this entire initial portion independently across the two arms, using their respective class laws. Its union entropy is at least the sum of the individual block union entropies minus $C_b+C_{b'}$. To see this, compare the joint input to the product over blocks of its block-pair marginals. The divergence is bounded by $C_b+C_{b'}$, and passing to the unions is data processing.

Use (7) where both sides are small. Use (6) to pay the large side in a mixed block, losing at most the smaller entropy. Now read all remaining blocks with the optimal conditional couplings of §2. The same continuity argument and (4) give their targets up to $o(L)$ expected error. Indeed (2) holds for the nearest admissible laws, and the chain rule weights vary uniformly continuously for every fixed order, hence uniformly in convex combinations of orders.

It remains to control the sum of the smaller entropies in the mixed blocks. For $R\ge1$ average the estimates over integers $R\le k<2R$. For any two entropies $x\le y$ the total mixed loss over these cutoffs satisfies
$$
                  \sum_{k:x\le2^{-k}<y}x\le
                         \sum_{k:2^{-k}<y}2^{-k}\le2y .
$$
Consequently its expected average over all blocks is at most $4(L+o(L))/R$. The total error in (7) contributes at most $6d(L+o(L))/R$. The continuity errors are $o(L)$ for each of the finitely many fixed cutoffs.

At each cutoff the target summed and averaged over class names is at least $2(1-P)(L+o(L))$. Each weight depends only on its own class and the other class has mean omission probability at least $1-P$. The entropy of every output given the names is bounded by $L$, so
$$
             L\ge2(1-P)L-(4+6d)L/R-o_R(L).
$$
First let the family size grow with $R$ fixed, then send $R$ to infinity. This gives (1).

## 5. A consequence for approximation

Fix $0<\eta<1/2$. There is $c_\eta>0$ such that for $P\le1/2-\eta$, $m>1$, any projection $X$ and any model $Q$ mixing $K$ products over one common partition into blocks of size at most two satisfy
$$
       L-H(X)+\log_2 K+D_{\rm KL}(\mathcal L(X)\Vert Q)
                          \ \ge\ c_\eta L.                          \tag{8}
$$
Indeed take the posterior component name given $X$ under $Q$, assuming finite divergence. The joint divergence from the mixture with its component name is unchanged since the posterior is the same. It bounds expected conditional block total correlation by the chain rule and the variational characterization of the product of the block marginals. The signal costs at most $\log_2 K$. A ratio tending to zero in (8) would contradict (1). As in the [bit version](../../../../tensor/amplification/descent/blocks/signals.md#4-a-necessary-condition-in-terms-of-mixtures), if needed take Cartesian powers to make log sizes grow while preserving the ratio. This argument does not give an explicit constant for pairs.

The common partition is important. The proof does not compare arbitrary different matchings of the points in the two classes. Nor have we shown that the hypotheses of (1) hold for a sequence approaching a putative frequency infimum below half. The unconditional frequency bound is unchanged.

## Verification

The [local tests](checked.txt) concern (2) on a finite grid. The [transfer checks](transfer.py) test the entropy estimates for small input tables and the cutoff averaging. Run `python3 -IBS transfer.py | diff -u transfer.txt -` here. These checks complement the written proof. Independent review is pending.
