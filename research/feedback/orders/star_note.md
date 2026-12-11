# A bound on star sizes from projection and conditional entropy

**Theorem.** Choose a counterexample to Frankl’s conjecture of minimum cardinality, then minimum number of distinct nonzero incidence columns. Include the empty set and stabilize the order by Lo Faro compression. Write $m$ for the number of members and $n$ for the ground size. If $n\ge15$ and $m\in\{151,153,155,157,159\}$, then every star in the resulting column order has **at most three vertices**, including its center.

The theorem concerns the normalized minimum. It does not exclude all families of these sizes. No bound on the number of triples, prescribed small members, or upper bound on $n$ is needed for the check.

## Structural input

We use the normalization and directional projection lemmas on pages 2–3 of [Rank counts and entropy in union-closed families](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/entropy/finite/rank-entropy/rank.tex). Put $m=2t+1$. Write $f_i$ for point degrees and $\delta_i=t-f_i$. A leaf occurs only with its center. Whenever its center occurs, a missing leaf can be added. The omission mark $M_i$ consists of all points except $i$ and the leaves strictly below it. The top and the $n$ omission marks are distinct. Dropping them and the empty set leaves $L=m-n-2$ ordinary rows, each of rank at least three. Every ordinary degree is at most $t-n$ and every direction still has at least two edges.

Fix a center $x$ with $\ell$ leaves. Let $P$ consist of the lower endpoints of the $r$ pairs differing only at $x$. By the directional lemma, $r\ge5$. There exists a maximal point $z\ne x$ with
$$
 j=|\{B\in P:z\in B\}|\ge 2,\qquad
 j+\delta_z\le\lfloor(r-1)/2\rfloor .
$$
Indeed deleting $x$ leaves $m-r$ rows and point degrees $f_i-|\{B\in P:i\in B\}|$. The directional lemma proves that each maximizer of the projected degree occurs in at least two lower endpoints. Choose a maximal such point in the column order. It lies outside the star.

Every $B\in P$ avoids the whole star, and adjoining $x$ and any subset of its leaves gives $2^\ell$ distinct rows, with no coincidences for distinct $B$. In particular
$$
 f_x\ge 2^\ell r,\qquad
 f_x-f_y\ge 2^{\ell-1}r\quad\text{for each leaf }y .
$$
For $t\le79$, this already gives $\ell\le3$. The full-star cell contains the top and the $n-\ell-1$ exterior omission marks. Only $M_z$ among these marks misses $z$. At least $r-j$ full-star lifts miss $z$, so the cell has at least $n-\ell+r-j-1$ rows. Consequently
$$
 f_x\ge (2^\ell-1)r+n-\ell+\lfloor r/2\rfloor.
$$
These inequalities apply at arbitrary sizes under the same projection hypotheses.

## Sorting the outputs of a union

Suppose a finite union-closed family has $a$ members, including the empty set, and its rows have nonnegative input weights. Sort the rows in a linear extension of inclusion. Write $u_i$ for the input weight and $w_i$ for the ordered mass of pairs whose union is row $i$. Then
$$
 \sum_{s\le i}w_s\le\left(\sum_{s\le i}u_s\right)^2.
$$
Indeed both operands precede or equal their union. Equality holds at the final index and at index one. The same inequality holds with exponent $k$ for $k$ independent draws.

For our application the rows are the subfamily $A$ omitting $x$. Put weight $c=14$ on the empty row, zero on its top $M_x$, and one on every other row in $A$. The cumulative upper bounds are $b_i=(\min(i,a-1)+c-1)^2$. Keep index one fixed and take the lower convex envelope of the points $(i,b_i)$, $1\le i\le a$. Write $v_1=c^2$ and let $v_2,\ldots,v_a$ be its successive slopes at unit spacing. Then
$$
 \sum_{i=1}^a w_i\log w_i\ge B(a):=\sum_{i=1}^a v_i\log v_i .
$$
To see this, take the tangents to $s\log s$ at $v_i$ for indices $i\ge2$. Summation by parts of $\sum_{i=2}^a(1+\log v_i)(w_i-v_i)$ leaves nonnegative terms. The slopes increase only at corners, where the cumulative discrepancy is nonpositive. The total discrepancy and the first discrepancy vanish. In this application the slopes are positive. This is a direct upper bound on union entropy with no assumption about the order between incomparable rows.

## Conditional test on the entire star

It remains to exclude $\ell=3$. The prefix partitions all rows by their star traces. In the second test it additionally records the bit at $z$. Give the ordinary rows weight one and the empty set weight $c$, with all $n+1$ nonempty marks receiving zero weight. Let $N=L+c$, $q=L-(t-n)=t-1$, and $Q=q+c$. For each prefix $p$ let $F_p$ be its full family size, $X_p$ its input mass, $Y_p=\sum_{u\vee v=p}X_uX_v$ its ordered union mass. Use natural logarithms and take $0\log0=0$. Let $H$ denote the entropy of the suffix of the union conditional on its prefix. The following are necessary inequalities, with $P_0=1.6180339$.
$$
\begin{aligned}
N^2 H &\ge P_0Q\left(\sum_p X_p\log X_p-c\log c\right)+D,\\
N^2 H &\le \sum_{p:x\in p}Y_p\log F_p
+\sum_{p:x\notin p}Y_p\log Y_p-B(a),\qquad a=m-f_x .
\end{aligned}
$$

For the upper bound, condition on the union prefix. When it contains $x$, use the full cell capacity. All other outputs come from pairs in $A$. Their total unnormalized conditional entropy is the sum of $Y_p\log Y_p$ over those cells minus the sum of $w_i\log w_i$ over $A$. The sorted bound applies even after the extra split on $z$.

For the lower bound, reveal the remaining bits in reverse greedy deletion order. Condition on both input histories. For independent history-conditioned absence probabilities $s,t'$ use [Chase and Lovett, Corollary 3.2](https://arxiv.org/abs/2211.11689), in the form
$$
 h(st')\ge\tfrac{\varphi}{2}(s h(t')+t'h(s)),\qquad
 \varphi=(1+\sqrt5)/2 ,
$$
where $h$ is binary entropy. Each absence mass is at least $Q$ and the conditional input entropy, multiplied by $N$, is $\sum X_p\log X_p-c\log c$. The additional quantity $D$ bounds the slack due to deterministic absences.

## Computing the slack

The reverse deletion recurrence follows the [rank proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/entropy/finite/rank-entropy/rank.tex) and [reserved-cell argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/main/entropy/finite/universal-frontier/universal151/weighted/README.md). Its states use the original ordinary rows only. At $s$ remaining free bits and $J$ identifications there are $L-J$ distinct projected rows. Delete a free bit of minimum edge count $d$. At the corresponding reveal, there are $d$ ordinary split classes with a total $b$ absent operands. For
$$
 E(u,v)=(u+v)\log(u+v)-u\log u-v\log v,
$$
their total unnormalized input entropy is at least $E(b,2)$ if $d=1$ and $(d-1)E(1,1)+E(b-d+1,1)$ otherwise. The intervals for $b$ are $[2,J]$ and $[d,J+d]$ respectively. In the former case two original edges have merged. In the latter, use monotonicity in the present counts and concavity in the absent counts.

A deterministic absence on either history gives slack $(2-\varphi)$ times the product of its mass and the unnormalized split entropy, after summing both orientations. Therefore multiply the preceding lower estimate by $0.381966(q_0-b)_+$ and minimize at the two interval endpoints, clipping the upper end at $q_0$. The product is concave before clipping. Use $q_0=q$ in general. Adding empty mass preserves each previously deterministic absence and does not lower a split entropy. **At the first two reverse deletions use $q_0=Q$**. No ordinary row can be supported on the one or two bits deleted so far, including the bit being deleted. Thus the empty atom itself gives deterministic absence there.

The replay minimizes the total charge along the recurrence. It updates $J$ to $J+d$ and stops at $J\ge q$. With no free bits left the largest possible prefix support is 18, less than $L-q=t-n$ in the range where the correction is evaluated. The remaining admissibility conditions are the following.

* $1\le d\le\min(t-n,\lfloor(L-J)/2\rfloor)$. When $J<2$, $d\ge2$. Each next $d$ is at least half the preceding one, rounded up, because a projected edge has at most two preimages.
* After $h$ deletions, $J\ge\lceil3h/2\rceil$ by the downward-compression argument in the rank proof. Compress deleted bits within each retained fiber. Edge counts cannot drop. Distribute unit weight on each nonempty mask in the resulting downsets equally among its points. Each deleted point receives at least two singleton weights or a singleton and a half from a pair. The total distributed is $J$.
* Let $V(0)=V(1)=0$ and $V(b)=\max_{1\le i\le b/2}\{V(i)+V(b-i)+i\}$. Splitting on a nonconstant coordinate shows this bounds the number of edges on $b$ cube vertices. Hence $sd\le V(L-J)$. For a more precise bound use $sd\le\max\sum_p V(b_p)$ over $\sum b_p=L-J$ and $1\le b_p\le\min(2^s,H_p)$ for occupied ordinary prefix cells of initial sizes $H_p$. Empty cells are omitted. Every free edge stays inside one prefix cell.

When $n\ge20$ the first test uses $D=0$. This avoids needing a recurrence in high dimensions.

## Complete coverage and integer arithmetic

For each mask $S\subseteq\{1,2,3\}$ let $x_S$ count rows with center present and leaf trace exactly $S$. All eight counts are at least five, monotone in $S$ by the leaf lifts, and sum to at most $t$. Sort the three singleton counts. The full mask has $x_{123}\ge n-1$ by the structural bound. Thus the search only needs $15\le n\le x_{123}+1$. The masks of size two each contain one mark and the full mask contains $n-3$. The other cell is $A$, with input mass $a+c-2$.

If needed, enumerate $5\le r\le x_{\varnothing}$, $2\le j\le\lfloor(r-1)/2\rfloor$, $0\le\delta_z\le\lfloor(r-1)/2\rfloor-j$. Among the $x_S$ rows, let $z_S$ count those containing $z$. Both $z_S$ and $x_S-z_S$ are monotone in $S$, with minima at least $j$ and $r-j$, respectively. The full mask has $n-4$ marks containing $z$ and one missing $z$. The three remaining center-present marks all contain $z$. Finally $t-\delta_z-\sum z_S$ is the number of rows of $A$ containing $z$, including $M_x$. These are all necessary conditions, so testing even extra unrealizable arrays is safe.

Run `python3 -IB star_test.py` with Python 3.10 or later. The replay uses the standard library. It scales logarithms by $10^{12}$, reduces arguments by powers of two, and bounds $2\operatorname{atanh}(u)$ for $0\le u\le1/3$ by its odd terms through degree 29 and the geometric tail starting at 31. Every comparison rounds the upper bound upward and the lower bound downward. The first test sorts the possible dimension-dependent terms for each full-mask count, so it can certify many dimensions in one comparison. The reported margin is a lower bound in units of $N^2H$ on the smallest positive difference between the lower and upper entropy bounds among the terminal comparisons.

| $m$ | Star count arrays | Arrays and dimensions requiring refinement | Witness tests | Margin at least |
|---:|---:|---:|---:|---:|
| 151 | 138,620 | 1 | 27 | 84 |
| 153 | 167,632 | 5 | 214 | 29 |
| 155 | 201,433 | 25 | 2,347 | 34 |
| 157 | 240,647 | 57 | 6,778 | 22 |
| 159 | 285,909 | 133 | 21,278 | 2 |
