# Two arbitrary chains of nested choices

Research draft for independent review · 11 December 2026 · [One chain with binary choices](chain.md) · [Checks](two_chain_checks.txt)

**Theorem.** Take two finite chains
$$
 T_0\subseteq\cdots\subseteq T_{d-1},\qquad
 U_0\subseteq\cdots\subseteq U_{e-1},
$$
allowing repeated rows. Let $m$ count all distinct $T_r\cup U_s$. Let $P_r$ be the probability that replacing $T_{r-1}$ by $T_r$ changes the output with a uniform choice from the other chain. Define $Q_s$ symmetrically. Then
$$
 \boxed{\quad
 \ln m\ \ge\
 \sum_{r=1}^{d-1} P_r\ln\frac{r+1}r+
 \sum_{s=1}^{e-1} Q_s\ln\frac{s+1}s .
 \quad} \tag{1}
$$
Neither chain has to begin with the empty set. Differences in one chain may intersect any number of differences in the other.

**Consequence.** The [averaged inequality equivalent to Frankl](equivalence.md) holds for arbitrary mixtures of chains and [private-point families](markers.md). In particular the [previous restriction](chain.md) to one fixed chain in such a mixture is removed.

For a chain without repetitions, choose one marker in each difference and assign it weight $\ln((r+1)/r)$. These weights sum to $\ln d$. The marker being absent from the other input suffices for the change measured by $P_r$. Thus for any two chain families $A,B$,
$$
 \ln|A\vee B|\ge w(A)\cdot q(B)+w(B)\cdot q(A)
$$
with the same weights for all partners and $q$ the vector of omission probabilities. Mixed pairs satisfy the [one-chain theorem](chain.md), and pairs with private points satisfy the [marker theorem](markers.md) using weights in nats. Average over independent draws and use $\mathbb E w(A)\cdot\mathbb E q(B)\ge (1-\max_i\mathbb E p_i(A))\mathbb E\ln|A|$.

## 1. A grid of missing points

Write $[d]_0=\{0,\ldots,d-1\}$. A finite grid family $F\subseteq[d]_0\times[e]_0$ in this proof contains the origin and is closed under coordinatewise maximum. Let $a_i$ be the smallest second coordinate of an entry in row $i$, using $e$ for an empty row. Let $b_j$ be the smallest first coordinate in column $j$, using $d$ for an empty column. Thus $a_0=b_0=0$. Membership is exact from the minima,
$$
 (i,j)\in F\quad\Longleftrightarrow\quad j\ge a_i,\ i\ge b_j.
$$
For the reverse implication take the maximum of $(i,a_i)$ and $(b_j,j)$.

Set $\lambda_{d,i}=\ln((d-i+1)/(d-i))$ for $1\le i<d$. We will prove
$$
 \boxed{\quad \ln |F|\ge
 \sum_{i=1}^{d-1}\lambda_{d,i}(1-a_i/e)+
 \sum_{j=1}^{e-1}\lambda_{e,j}(1-b_j/d).\quad} \tag{2}
$$

To deduce (1), ignore points forced by either initial row. Give each other point the pair $(d-r,e-s)$ where $r,s$ are its first entry indices, using $d,e$ respectively if absent throughout. Take $F$ to be the maxima of all subsets of these masks, with the empty maximum the origin. At choices $T_{d-1-i}$ and $U_{e-1-j}$ the missing points are exactly those with masks below $(i,j)$. Their maximum recovers the same missing points and ranges over $F$, so $m=|F|$. At $i>0$ the condition $j\ge a_i$ means that some mask with first coordinate exactly $i$ has second coordinate at most $j$. Indeed a maximum with first coordinate $i$ needs such a constituent mask. Thus $1-a_i/e=P_{d-i}$ and likewise for the other coordinate. Substitution gives (1).

## 2. Removing unused levels

It is enough to prove (2) when there are no empty rows or columns. Here is the reduction for rows. It works equally with columns by symmetry.

Suppose row $h>0$ is empty. Replace this gap by $t$ consecutive empty rows, shifting the higher levels, and call the resulting size of the axis $D=d-1+t$. The family still has $|F|$ entries. As a function of $z=1/D$, the right side of (2) is convex on $0\le z\le1/(d-1)$. Indeed the occupied row terms above the gap are unchanged. For $0<i<h$ the coefficient becomes
$$
 \ln(1-(i-1)z)-\ln(1-iz),
$$
convex by differentiation. The column terms are affine in $z$, since the number of levels at or above a column minimum is either constant or $D$ minus a constant.

The endpoint $z=1/(d-1)$ deletes the gap. The limiting value at $z=0$ is bounded above by the score on the grid obtained by collapsing the rows through $h$ to a single bottom row and shifting higher rows down by $h$. The lower row contributions vanish in the limit, and the higher ones are unchanged. Any column with minimum below the gap has limiting factor one, still one after collapse. All other columns have limiting factor zero. This collapse preserves maxima and cannot increase cardinality. At least one of these two smaller grids therefore has score at least the original score. This proves the reduction by induction. An axis of size one is harmless, since after deletion of all gaps the resulting one-dimensional grid is full and the coefficients telescope.

## 3. The estimate for a weighted subset of levels

Take $2\le d\le e$. Let $L_0,\ldots,L_{e-1}$ be nondecreasing, with $1/d\le L_j\le1$ and $L_{e-1}=1$. Extend the array to $[0,1)$ by $L(x)=L_{\lfloor ex\rfloor}$. Define
$$
 L_+=\frac d{d-1}\int_{1/d}^1 L(x)\,dx.
$$
For any $J\subseteq\{1,\ldots,e-1\}$,
$$
 \boxed{\quad
 \sum_{j\in J}L_j
 \ \le\ e L_+\left(1-\prod_{j\in J}\frac{e-j}{e-j+1}\right).
 \quad} \tag{3}
$$
To see this, both sides are linear in the array. Every allowed array is a convex combination of steps with value $1/d$ below a threshold $k$ and one from $k$ onward, $0\le k<e$. For instance use the successive increments of $(L_j-1/d)/(1-1/d)$ starting from zero.

For such a step put $n=e-k$ and let $h,l$ count the selected indices at or above $k$ and below $k$ respectively. Then $eL_+=\min(e,n+e/d)$. If $eL_+=e$, the parenthesis in (3) is at least $(h+l)/e$, by moving all selected indices to the earliest possible positive positions and telescoping. This suffices.

Otherwise put $R=n+e/d$. The high indices give product at most $(n-h+1)/(n+1)$ and the low ones at most $(e-l)/e$, again by moving each group to its earliest positions. Thus the right side of (3) minus the left side is at least
$$
 R\left(\frac h{n+1}(1-l/e)+l/e\right)-h-l/d
 = h\left(\frac R{n+1}-1\right)(1-l/e)+\frac{l(n-h)}e\ \ge0.
$$
Here $e\ge d$ ensures $R\ge n+1$. This proves (3).

## 4. Counting the occupied cells

By Section 2 suppose all rows and columns occur. Exchange axes to arrange $2\le d\le e$. Define the two arrays
$$
 L_j=\prod_{i:a_i>j}\frac{d-i}{d-i+1},\qquad
 K_i=\prod_{j:b_j>i}\frac{e-j}{e-j+1}.
$$
Both are nondecreasing and end at one. The first has $L_j\ge1/d$ by telescoping. Define $K(x)$ by the analogous step extension with $d$ intervals.

For each column $j$, its bottom occupied cell is $(b_j,j)$. Among positions from $b_j$ upward, let $s$ be the number of unoccupied cells. Each of these has $i>b_j$ and $a_i>j$. Thus
$$
 L_j\le\prod_{i=b_j+1}^{b_j+s}\frac{d-i}{d-i+1}
      =\frac{d-b_j-s}{d-b_j}.
$$
The product on the right takes the earliest $s$ possible positions. Consequently the column has at least $(d-b_j)L_j$ members.

Put $L_-=d\int_0^{1/d} L(x)\,dx$ and let $K_-$ be the mean of $K_0,\ldots,K_{d-2}$. Sum the column estimate and charge the missing prefixes one row at a time, using (3) with $J=\{j:b_j>i\}$. We obtain
$$
\begin{aligned}
 |F| &\ge d\sum_j L_j-\sum_{i=0}^{d-2}\sum_{j:b_j>i} L_j\\
     &\ge d\sum_j L_j-e L_+\sum_{i=0}^{d-2}(1-K_i)\\
     &=e\big(L_-+(d-1)L_+K_-\big).
\end{aligned}
$$
The last cell of the second array has $K_{d-1}=1$. Pair that value with the lower part of the first array. Apply the weighted arithmetic-geometric mean inequality to the last line, and log concavity on each part of the two arrays. This gives
$$
 \ln\frac{|F|}{de}\ge
 \frac1d\ln L_-+\frac{d-1}{d}\ln(L_+K_-)
 \ge\int_0^1\ln L(x)\,dx+\int_0^1\ln K(x)\,dx.
$$
The integrals are exactly $-\sum_{i>0}\lambda_{d,i}a_i/e$ and $-\sum_{j>0}\lambda_{e,j} b_j/d$. Since the two full sums of coefficients telescope to $\ln d,\ln e$, this proves (2) and the theorem.

## 5. Scope and verification

The proof of (1) uses no enumeration. The [integer replay](check_two_chains.py) checks the weighted subset lemma on step arrays, the column and aggregate bounds on full grids, and (2) including gaps. It also directly counts changes in example chains. [Recorded output](two_chain_checks.txt).

Run `python3 -IB check_two_chains.py | diff -u two_chain_checks.txt -` with Python 3.10 or later.

The proof covers two individual chains. A Cartesian product of chains is generally not a chain, so one cannot obtain a theorem for arbitrary numbers of interacting chains by regrouping. The [one-chain result](chain.md) still covers arbitrary numbers of additional binary choices with a single longer chain. The unrestricted conjecture remains open. This AI-assisted draft and software require independent review.
