# Coupling products on different matchings

[Two-point theorem](README.md) · [Common blocks](blocks.md) · [Rational replay](cycles.py) · [Output](cycles.txt) · [Research log](../../../ongoing.md)

**Research draft, 26 December 2026 UTC.** The two rows can use unrelated pairings of their columns. An alternating path allows a sequential coupling. On a directed cycle the entropy estimate can lose a term, which we bound using a product of determinants of binary transition matrices. A single three-member chain pays this cost. Without such a chain one can change the read order to avoid the cycle.

## 1. Product theorem

Use bits. Suppose $X$ and $Y$ each have a product law over blocks of size one or two on the same ground. The partitions may differ. Each block law is admissible in the [two-point theorem](README.md), meaning that its support is union-closed and its masses weakly increase along inclusion within the support. Give each point the weight from that theorem in its own block, using the bit entropy for a singleton. Write $a_i(X)$ for these weights, $q_i(X)$ for omission probabilities and similarly for $Y$. We prove there is a coupling satisfying
$$
                H(X\cup Y)\ge\sum_i[q_i(Y)a_i(X)+q_i(X)a_i(Y)].       \tag{1}
$$
The weights on each side depend only on that input law and its partition.

Split every pair with a constant bit into singletons. This preserves weights and admissibility. Join the points of every remaining pair with an edge of the corresponding color, one color per input. A double edge is an isolated component covered by the two-point theorem. All other components are paths, isolated vertices or alternating even cycles of length at least four. We can couple components independently.

Orient each edge from its first point to its second in the entropy allocation of the two-point theorem. On a diagonal law supported on the empty and full pairs, orient toward the second point by choosing as first the point with **larger omission probability in the opposite input**, breaking ties arbitrarily. This allocates all the entropy to that point, so the resulting right side is at least the original one. An upward-closed support uses the point of larger omission probability in its **own** law first. A three-member chain uses its middle member's point first.

In every oriented pair the initial omission probability is at most $1/2$. Conditional on the initial bit, the second omission probability belongs to $[0,1/2]\cup\{1\}$. Use a fresh independent uniform $T_i$ on $[0,1]$ per point, **shared by the two colors**. An initial bit or singleton is omitted if $T_i$ is below its omission probability. A second bit is omitted if $T_i$ is below its omission probability conditional on the initial bit of the same pair. This defines the two rows even if the orientations give a directed cycle. Each factor in a given row uses only the uniforms at its own points, so both product marginals are correct.

## 2. Components without a directed cycle

Read the points in topological order. For the union bit at $i$ condition on all earlier uniforms. This can only decrease the entropy increment because the earlier output bits are determined. The two omission thresholds $x,y$ are then known and the entropy is $h(\min(x,y))$. The [one-bit comparison (2)](README.md#1-statement-and-weights) gives
$$
                       h(\min(x,y))\ge y h(x)+x h(y).                \tag{2}
$$
Before conditioning, the two thresholds at a point are independent. Each nonconstant threshold depends only on the uniform at the first point of its own edge, and those points are different since double edges have been removed. Thus averaging separates each term into the required omission probability times the corresponding entropy increment. Sum over points.

Suppose now that all arrows go around a cycle. Index its directed edges by $i\to i+1$ cyclically, and write $u_i,v_i$ for their initial and final marginal omission probabilities. If there is no three-member chain, $u_i\ge v_i$ for all edges including diagonals, so for some $i$ we have $u_{i+1}\ge v_{i-1}$. These are the opposite-color omissions at the final and initial points of edge $i$. Reverse that edge. The weight transferred to its formerly final point is the mutual information of its two bits, so the target does not decrease. The new first point still has omission probability at most $1/2$. The preceding argument now applies.

## 3. Paying for a directed cycle

Let the length be $n\ge4$. Leave the cyclic orientation in place when there is a three-member chain. Write $A_i=1_{\{T_i<u_i\}}$ for the initial omission on edge $i$, and $W_i$ for omission in the union. For a function $p_i$ of a single bit,
$$
 W_i=1_{\{T_i<p_i(A_{i-1})\}},\quad
 p_i(b)=\min(u_i,r_i(b)),\quad
 r_i(b)=\Pr(\text{edge }i-1\text{ omits its final point}\mid A_{i-1}=b).
$$
Thus $W_i\le A_i$. The $A_i$ are independent. Conditional on the entire word $A$, the $W_i$ are independent and their laws depend only on $A_{i-1},A_i$. It follows by expanding $H(A,W)$ that
$$
 H(W)=\sum_i H(W_i\mid A_{i-1})+\sum_i H(A_i\mid A_{i-1},W_i)-H(A\mid W).
                                                                    \tag{3}
$$

For a letter $w$ let $K_i^w(b,c)=\Pr(A_i=c\mid A_{i-1}=b,W_i=w)$. For $w=1$ take both rows concentrated at $c=1$, including on null events. For $w=0$ the probabilities in column 1 are
$$
                        \frac{u_i-p_i(b)}{1-p_i(b)} .
$$
In particular $|\det K_i^0|\le u_i\le1/2$. For each output word of positive probability the product $\prod_i K_i^{w_i}(a_{i-1},a_i)$ is positive on the conditional support. Its sum over $a$ is
$$
    Z(w)=\operatorname{tr}\left(\prod_i K_i^{w_i}\right)
        =1+\prod_i\det K_i^{w_i}.
$$
The sum is the cyclic matrix product expansion. A two-state stochastic matrix has eigenvalue one, giving the last equality. Cross entropy with this product divided by $Z(w)$ bounds $H(A\mid W)$ by the second sum in (3) plus $\mathbb E\log_2 Z(W)$. Hence
$$
          H(W)\ge\sum_i H(W_i\mid A_{i-1})
                      -\frac1{\ln2}\prod_i|\det K_i^0|.             \tag{4}
$$
Only the all-zero output word can give a nonzero log term. Each summand is the mean of $h(\min(u_i,r_i(A_{i-1})))$, so (2) gives the desired charges from the sum.

To cover the error take a chain on edge $j$. Set $u=u_j$, $s=u_{j+1}$ and $m=r_{j+1}(0)$. We have $r_{j+1}(1)=1$, $0<m\le1/2$ and $(1-u)m\ge u$ by increasing masses on that chain. If $m\ge s$, the two thresholds $p_{j+1}$ agree and the product of determinants is zero. Otherwise
$$
        |\det K_{j+1}^0|=(s-m)/(1-m)\le 1-2m .
$$
At point $j+1$ the surplus in (2) is
$$
 \begin{aligned}
 (1-u)[(1-s)h(m)-m h(s)]
 &\ge (1-u)m[4(1-s)(1-m)-1]\\
 &\ge u(1-2m).
 \end{aligned}
$$
Here $h(m)\ge4m(1-m)$ as in the two-point proof. Edge $j$ contributes a determinant of magnitude at most $u$, and the other $n-2$ factors beyond $j,j+1$ are at most $1/2$. The error in (4) is thus at most $u(1-2m)/(4\ln2)$, within this surplus. This proves (1).

## 4. Different partitions in the signal criterion

In the [block criterion](blocks.md#1-statement), allow a different partition $\mathcal P_b$ into singletons and pairs for each signal value $b$. The projection still uses the same points. With $L=\log_2|F|\to\infty$ and $X$ the projected uniform row, assume
$$
 H(X\mid B)=L-o(L),\qquad
 C=\mathbb E_b\left[\sum_{D\in\mathcal P_b} H_b(X_D)-H_b(X)\right]=o(L). \tag{5}
$$
Here $H_b$ uses the law conditional on $B=b$. Then the largest original frequency satisfies $\liminf P\ge1/2$.

We detail the modifications to [the proof for a common partition](blocks.md). Choose the large blocks in each class by the same cutoff $\tau=2^{-k}$ on block entropy. The argument comparing two draws from the **same** class in §2 there applies without change, including the conclusion that the expected count of large blocks at any fixed positive distance from admissibility is $o(L)$. Choose the weights there from the nearest admissible laws on large blocks. On all small blocks restrict a single global point order.

Take independent class names $b,b'$. We compare the expected union entropy to the sum of the charges in (1) for these assigned weights and the actual class marginals. Generate all small blocks on each side with their joint class law, independently across the two sides. Let $D$ be the set of points in small blocks on both sides. The union on $D$ is now fixed.

**Small on both sides.** Read the union on $D$ in global point order, conditioning further at each point on all preceding small-block bits of both sides, including those outside $D$. The input histories are independent. As in [estimate (7)](blocks.md#3-small-blocks), the independent entropy defect summed over $D$ is at most $6/k$ times the sum of the small-block entropies on the two sides. Conditioning on earlier small bits outside a point's own block can reduce its assigned entropy increment. The losses are nonnegative and their sum over **all** small bits of one side is exactly the total correlation of its small blocks by the chain rule, at most that class's between-block total correlation. This pays the charges on $D$ up to the indicated errors.

**Remaining points.** Lower bound the remaining output entropy by conditioning on both entire small-block words. For the moment replace the large blocks in each arm by the product of their nearest admissible laws. At every remaining point where an arm is small, use the already fixed bit as a constant singleton in that arm. Apply (1) on the remaining points. Averaging over the small words turns each constant omission indicator into the true class omission probability. This pays all the large-block weights for these idealized marginals.

Here are details of the errors in returning to the actual laws. There are $O_k(L)$ large points in expectation. The expected sum of total variation distances of the large block marginals from their nearest admissible laws is $o_k(L)$ by the same-class comparison and boundedness of total variation. The subscript means that $k$ is fixed. Uniform continuity of entropy increments for finitely many orders and bounded block size allows the charges above to be replaced by the large-block charges at the true marginals up to $o_k(L)$, including changes of opposite omissions.

Conditional on the small words, couple each ideal product arm to the true conditional law of its large blocks. One such coupling reads the blocks in succession. At each step maximally couple a fresh block of the ideal product to the next true law given its own earlier blocks and its small word. The expected number of mismatched blocks is $o_k(L)$, by the preceding total variation bound and Pinsker applied to the sum of expected conditional divergences from the true block marginals. This sum is at most the between-block total correlation by reading the small blocks first. Attach the resulting correction kernel given the ideal word separately to each arm of the coupling from (1). The ideal product marginal was fixed even given both small words, so this produces the required true conditional marginals. The expected number of changed output bits is $o_k(L)$. The expected entropy loss is also $o_k(L)$ by recording the bit error pattern. For expected length $N=O_k(L)$ and expected number of errors $e$, conditional entropy of that pattern is at most $N h(e/N)$ by subadditivity and concavity, interpreted as zero for $N=0$.

The omitted charges of small blocks against large blocks at a point are bounded by the smaller of the two block entropies there. As in [§4 of the common-partition proof](blocks.md#4-independent-class-names), average over $R\le k<2R$. At each point the sum over cutoffs of the mixed losses is at most twice the larger block entropy there. Summing over points counts any block at most twice. Thus all mixed losses and independent entropy defects together cost $O(L/R)$ after averaging, in addition to $o_R(L)$ from the finitely many fixed cutoffs. The target is at least $2(1-P)(L+o(L))$ in expectation by independence of class names. The bound $L$ on output entropy proves the claim by first taking the size limit and then sending $R$ to infinity.

**Product mixtures.** Consequently [inequality (8)](blocks.md#5-a-consequence-for-approximation) still holds with some $c_\eta>0$ when **each mixture component chooses its own partition into pairs and singletons**. Use exactly the posterior argument there, applying conditional total correlation for the partition of the posterior label. Cartesian powers allow separate choices on each copy.

## 5. Scope and verification

Run `python3 -IBS cycles.py | diff -u cycles.txt -` from this directory with Python 3.10 or later. The test constructs the full joint distribution by intersecting intervals on each shared uniform. It checks both product marginals and the entropy bound by rational comparisons for the listed finite examples. The arbitrary-length proof and the transfer are analytic arguments pending independent review. No assertion that all union-closed families meet (5) is made.
