# Large unions of blocks in a restriction

Research draft for independent review · 11 December 2026 · [Stable-family question](transfer.md) · [Exact checks](dense_checks.txt)

**Update.** The [layer comparison](shadows.md) reduces the general sufficient threshold to $\lceil16k/7\rceil+6$ and the three-block threshold to nine. It also gives an obstruction to dropping union closure in the unrestricted comparison.

Here is a case of the [local comparison](transfer.md#1-a-local-question-sufficient-for-frankl) in which the number of generators, the number of blocks and their sizes can all be unbounded. It includes a class on which the [pair packing test](overlap.md) is insufficient.

**Theorem.** Partition the support of $H$ into $n$ nonempty blocks. Assume every member is a union of whole blocks, the empty union belongs to $H$, and **all unions of at least $k$ blocks** belong to $H$. Additional smaller unions may occur. The local comparison holds under any of these conditions.

| $k$ | Sufficient $n$ |
|---:|---:|
| 1 | Any positive $n$ |
| 2 | $n\ge12$ |
| 3 | $n\ge21$ |
| 4 | $n\ge103$ |
| $k\ge3$ | $n\ge 2(k-1)(4^{k-2}+1)+1$ |

In particular, if restricting a union-closed family to some set of points keeps at least half its members and gives such an $H$, the whole family has an abundant point. Include the empty member first. The remaining members of the original family can split any blocks they meet. To see the whole-family implication, use the [reduction](transfer.md#1-a-local-question-sufficient-for-frankl) with the entire restriction treated as one block of coordinates. The conditional entropy given the exterior is at most the log size of the rest of the family. The theorem may also be applied within individual components, together with other tests on the remaining components.

## 1. The inequality for one stable family

Use logarithms to base two. Regard $H$ as a collection of subsets of $[n]$, with $l=|H|$. Let $\mathcal M$ be the missing subsets. For $i\in[n]$ let $q_i$ be the fraction of members of $H$ omitting block $i$. Define
$$
 \Delta=\frac n2-\sum_i q_i
 =\frac1l\sum_{A\in\mathcal M}\left(\frac n2-|A|\right).
$$
This follows by subtracting the missing rows from the cube. In the stated ranges $\Delta\ge0$.

Let $W$ be **any** nonempty family of subsets of the original support stable under adjoining members of $H$. The rows of $W$ need not be unions of whole blocks, nor do we require $W$ itself to be union-closed. Draw $Z$ uniformly from $W$. Write $F(Z)$ for the indices of the blocks fully present and $p_i=\Pr(i\in F(Z))$. We will prove
$$
 \boxed{\qquad
 \log |W|+2\sum_i p_i\ \ge\ n+2\sum_i q_i .
 \qquad} \tag{1}
$$
Equivalently, the mean number of blocks not fully present in a row of $W$ is at most $(\log|W|)/2+\Delta$. This controls even the rows that meet every block but leave some of each block missing.

This implies the local comparison. Indeed in an ensemble of stable families satisfying the frequency hypothesis, the mean $p_i$ is less than $q_i$ since any single point of a full block is present. Averaging (1) gives mean log size greater than $n\ge\log l$.

## 2. A cost for missing extensions

Call block $i$ bad at $Z$ if filling it while keeping all other blocks unchanged does not give a row of $W$. Write $B$ for the mean number of bad blocks, and set
$$
 X=|W|/2^n,\qquad L=\log X,\qquad D=n/2-\sum_i p_i .
$$
For every $2\le c\le3$ we have
$$
 L\ge c(D-B).
 \tag{2}
$$

To see this, condition on the exterior of a block. If there are $u$ possible traces on this block then the conditional entropy is $\log u$. When the full trace occurs its probability is $1/u$. The elementary integer inequality
$$
 \log u+c/u\ge 1+c/2
$$
holds for $u=1,2,3$ by substitution and for $u\ge3$ by monotonicity in $u$ on this interval. It suffices to check the endpoints $c=2,3$ by linearity. If the full trace is absent, the conditional entropy is still nonnegative and $1+c/2\le c$, so subtracting $c$ from the required lower bound suffices. The conditional entropies sum to at most $\log|W|$ by the chain rule. Averaging and summing proves (2).

If no subsets are missing then $B=0$ by stability, proving (1). Henceforth let $\mathcal M$ be nonempty.

## 3. Bounding the number of rows with given full blocks

If $i$ is bad at $Z$ then $A=F(Z)\cup\{i\}$ is missing from $H$. Indeed adding this union to $Z$ would fill exactly block $i$ among the nonfull blocks. For $t=|A|$ write
$$
 m=n-t+1,\qquad
 N_t=\sum_{j=k-t+1}^{n-k}\binom{m}{j},\qquad
 a_t=\frac{t\,4^n}{N_t^2}.
$$
In our ranges $1\le t<k$ and $N_t>0$.

Fix $F$ of size $t-1$ and let $r_F$ count the rows of $W$ with precisely these full blocks. We claim
$$
 |W|\ge N_t\sqrt{r_F}.
 \tag{3}
$$
Choose a subset $J$ of the $m$ other blocks with both $|J|$ and $m-|J|$ at least $k-t+1$. Adjoining the blocks in $F\cup J$ to these rows gives exactly as many distinct outputs as their number of projections on the complement of $J$ among the $m$ blocks. Their full blocks are precisely $F\cup J$. The complementary choice gives the number of projections on $J$ instead. The product of the two counts is at least $r_F$, since together the two projections specify a row. Their mean is at least $\sqrt{r_F}$. Different choices of $J$ have disjoint output families by their full blocks. Summing proves (3).

Charge each bad block to the pair $(A,i)$ above. For each fixed pair the number of possible rows is at most $|W|^2/N_t^2$ by (3). Thus, with $R$ as below,
$$
 B\le \frac X{2^n} R,\qquad R=\sum_{A\in\mathcal M}a_{|A|}.
 \tag{4}
$$
In particular the number of distinct partial traces inside a block does not enter the estimate.

## 4. A second estimate when there are many rows

We need another bound because (4) grows with $X$. For an integer $0\le d\le k-2$ put $m=n-d$. For every $0<z\le |W|^{-1/m}$ define
$$
 U_d(z)=\sum_{j=k-d}^m \frac{\binom mj}{\binom{j+d}d}z^j.
$$
Then
$$
 \Pr(|F(Z)|=d)\le\frac1{U_d(z)} .
 \tag{5}
$$

Indeed fix $F$ of size $d$ with $r_F>0$. Take a uniform row among those with these full blocks. For each $J$ of size $j$ outside $F$ let $v_F(J)$ be the number of its possible projections on the remaining $m-j$ blocks. Then
$$
 \sum_{|J|=j} v_F(J)\ge\binom mj r_F^{1-j/m}.
$$
To check this, the logarithm of each projection count is at least the entropy of that projection. In a fixed order of the blocks, reading only the retained blocks conditions each on at most its full past. Each block is retained a fraction $1-j/m$ of the time. Hence the mean projection entropy is at least $(1-j/m)\log r_F$. Apply the arithmetic-geometric mean inequality.

For $j\ge k-d$, adjoining the blocks $F\cup J$ forces $v_F(J)$ rows with exactly $d+j$ full blocks. As $F,J$ vary for this $d$, an output row can occur at most $\binom{d+j}d$ times, since $F$ must be a subset of its full blocks and determines $J$ there. Dividing by this multiplicity and summing over $j,F$ gives
$$
 |W|\ge\sum_{|F|=d,\ r_F>0}\ \sum_{j=k-d}^m
 \frac{\binom mj}{\binom{d+j}d}r_F^{1-j/m}
 \ \ge\ U_d(z)\sum_{|F|=d}r_F .
$$
This proves (5). Only nonfull blocks can be bad and no block can be bad once $|F(Z)|\ge k-1$. Consequently
$$
 B\le\sum_{d=0}^{k-2}(n-d)/U_d(z_d)
 \qquad\text{for }0<z_d\le |W|^{-1/(n-d)} .
 \tag{6}
$$

## 5. Combining the bounds

Suppose (1) fails. Then $L<2(D-\Delta)\le n$. Substituting $D>L/2+\Delta$ into (2) with $c=3$ gives
$$
 L<6(B-\Delta).
 \tag{7}
$$
We will use the two numerical bounds
$$
 R/2^n\le\Delta,\qquad
 6R/2^n\le\frac{n/4}{2^{n/4}-1}.
 \tag{8}
$$
For $L\le0$, (4) gives $B\le\Delta$, contradicting (2) at $c=2$. For $0<L\le n/4$, (4), (7) and (8) imply
$$
 L<6(R/2^n)(2^L-1)\le L,
$$
using that $(2^L-1)/L$ increases for $L>0$ by convexity. This leaves $n/4<L<n$.

**Large dimensions.** Suppose $n\ge103$ and the theorem's thresholds hold. We have $k-1\le n/32$. The number of potential missing subsets is at most
$$
 V=\sum_{j=0}^{k-1}\binom nj
 \le 32^{n/32}(33/32)^n\le2^{5n/24},
$$
by weighting the binomial expansion with $1/32$ and using $(33/32)^{20}<2$.

For (8) we have $N_t\ge 2^{m}-2V$ with $m=n-t+1\ge31n/32$. Thus $N_t/2^m\ge1-1/(2n)$ since $2V/2^m\le2^{1-3n/4}$. The threshold gives $t4^{t-1}\le n/2-t-1/2$ for every $1\le t<k$. Consequently
$$
 a_t\le\frac{t4^{t-1}}{1-1/n}\le n/2-t.
$$
Summing over missing sets proves the first part of (8). For the second use $R\le nV/2$ and $V\le2^{n/2}$, since $2^{n/4}\ge12$.

For the remaining range $n/4<L<n$ it suffices to use a simpler version of the projection estimate in Section 4. For each fixed $F$ of size $d\le k-2$ there is no multiplicity loss as $J$ varies. Since $r_F\le |W|<2^{2n}$ and $m=n-d\ge31n/32$, a positive $r_F$ gives $r_F^{-1/m}>1/5$, using $5^{31}>2^{64}$. Thus
$$
 |W|\ge r_F\sum_{j=k-d}^m\binom mj 5^{-j}
 \ge r_F((6/5)^m-V)
 \ge r_F(2^{n/4}-V).
$$
The last inequality uses $(6/5)^{31}>2^8$. For each missing $A$ there are at most $k-1$ pairs $(A,i)$ to charge as in Section 3. Therefore
$$
 B\le\frac{(k-1)V}{2^{n/4}-V}
 \le\frac{n/32}{2^{n/24}-1}<n/24.
$$
This contradicts (7).

**Small dimensions.** For $k=2$ and $12\le n\le102$, or $k=3$ and $21\le n\le102$, the [rational checker](check_dense.py) verifies $a_t\le n/2-t$ for each $t$ and the second inequality of (8) using $\sum_{t=1}^{k-1}\binom nt a_t$ for $R$. It clears the fourth root by raising positive quantities to the fourth power.

For $(b-1)n/4<L\le bn/4$, $b=2,3,4$, we have $|W|\le 2^{(4+b)n/4}$. The checker uses the following choices of $z_d$ in (6), verifying $z_d^{4(n-d)}2^{(4+b)n}\le1$ and $6\sum_d(n-d)/U_d(z_d)\le (b-1)n/4$. This also contradicts (7).

| $b$ | $z_0$ | $z_1$ when $k=3$ |
|---:|---:|---:|
| 2 | 35/100 | 33/100 |
| 3 | 29/100 | 27/100 |
| 4 | 25/100 | 23/100 |

This proves (1) in all stated cases.

## 6. Why the other tests leave cases here

For example take $n\ge21$ and let $H$ consist of the empty union and all unions of at least three blocks. All triples of blocks are generators. The omission probabilities are equal to
$$
 q=\frac{2^{n-1}-(n-1)-\binom{n-1}2}{2^n-n-\binom n2}>\frac25 .
$$
The strict bound follows already from $(n-1)+\binom{n-1}2<2^n/10$, true at 21 and preserved on increasing $n$.

The [packing test on singles and pairs](overlap.md#1-entropy-and-the-overlap-of-forced-rows) cannot certify the comparison for this $H$, even if all nonempty members are used. To see this assign a hypothetical entropy of $\frac56$ per block and sum these numbers on each member. Each member then has value at least $5/2>\log(1/q)$. A pair has value at least $5>2\log(1/q)+2$. All single and pair inequalities of that test hold. Yet any feasible packing has total value at most $5n/6$ because the load on each block is at most one. This is less than $\log l$ since $l>2^{n-1}$. These are hypothetical values for the inequalities, not entropies of an actual stable family.

The [ordering test](ideals.md#1-assigning-a-weight-to-each-generator) also cannot succeed. All point masks are maximal, and adding their constraints would give $3\log l\le n\log(1/q)$, impossible. The extension counts above use information beyond both tests.

## Replay

Run `python3 -IB check_dense.py | diff -u dense_checks.txt -` with Python 3.10 or later. The calculation uses the standard library and exact rational arithmetic. [Output](dense_checks.txt). The proof and calculations were prepared with AI assistance for independent review. The unrestricted local question remains open.
