# Three replacements at equality and the parity of the full bases

29 December 2026 · [Seven classes](partners.md) · [Finite checks](parity.py)

Assume a smallest normalized strict Frankl counterexample with exactly three tight points and equality at thirty unpaired incidences. Use the [surviving profile](thirty.md) with $8N+19=2h+1$ members. Recall the four $X_J$ classes and the three $Y_i$ classes from [the parity projections](partners.md). They consist of exterior points of degree $h-1$. Let $X,Y$ denote the respective unions and $R$ the set of all other exterior points.

* For **even** $N$, there are at least **eight** exterior points of degree $h-1$, and $|Y|+|R|\ge7$.
* For **odd** $N$, $|R|\ge5$, and $|Y|+|R|\ge8$. At equality in the first bound only two patterns on $R$ survive the tests below.
* On a ground of size $n$, at least $18-n$ of the four even-sized projections $Q_J$ have a unique strict winner. For odd $N$ the bound is $19-n$.

These restrictions do not exclude the profile. They use no limit on the multiplicities of the seven classes.

## Three tests

For an exterior point let $A,S,H$ be its sets of indices on the three types of defective bases. Thus $S\subseteq H$. Write $f$ for its sum of membership signs over the $N$ full bases, with presence positive. We have
$$
f\equiv N\pmod 2,\qquad O=8f+2|A|+2|S|+8|H|-18\le-2.
$$
The original degree is $h+O/2$. Recall that a point with $A=[3]$, $S=\{i\}$ and $O=-2$ belongs to $Y_i$ by substitution into the [defining test](partners.md#3-three-more-classes). Such a point has $f=1-|H|$.

Use two new marks $u,v$. Put a full four-trace cube over each full base. In the table, $0$ denotes the single empty trace, a letter the corresponding single trace, a dash an omitted base, $U,V$ the principal upsets of the two letters, $P$ the three nonempty traces and $C$ the full cube.

| Test | $A_1,A_2,A_3$ | $S_1,S_2,S_3$ | $H_1,H_2,H_3$ |
| --- | --- | --- | --- |
| I | $0,0,0$ | $u,v,-$ | $U,V,P$ |
| II | $0,-,-$ | $0,u,v$ | $C,U,V$ |

Test III changes only the last entry of I from $P$ to the single trace $\{u,v\}$, with both marks present. Both marks balance in each test. There are $4N+12$ nonempty rows in I and II and $4N+10$ in III. An output at $H_i$ needs an input at $S_i$ or $H_i$, and its new traces absorb unions with arbitrary traces from the other input. An output at $S_i$ requires two inputs there, since no $A$ base is below $H_i$, and the other $S$ bases are excluded by off-diagonal noninclusion. An $A$ output requires two $A$ inputs. Keeping all three bare or just one bare preserves closure. The old projection is closed, and all other outputs are full. A strict exterior winner is necessary by minimality, since otherwise we could adjoin the empty row.

The following is the full list of possible winning patterns for the indicated parities. The indices of the $A$ bases can be permuted independently of the simultaneous permutation of the $S,H$ indices.

| Test | Parity of $N$ | $A$ | $S$ | $H$ | $f$ |
| --- | --- | --- | --- | --- | --- |
| I | even | all | $\{1\}$ or $\{2\}$ | all | $-2$ |
| I | even | any two | $\{1,2\}$ | all | $-2$ |
| I | odd | all | $\{1\}$ or $\{2\}$ | $S\cup\{3\}$ | $-1$ |
| II | odd | one or two including 1 | any two including 1 | $S$ | $-1$ |
| III | even | all | $\{1\}$ or $\{2\}$ | $S$ | $0$ |

For verification, if $w_i$ are the nine trace counts in a test and $\epsilon_i$ the corresponding membership signs, require $4f+\sum w_i\epsilon_i>0$. This forces $f>-3$ since the weights sum to at most twelve, and $O\le-2$ forces $f\le2$. The [checker](parity.py) enumerates the signs and integers in this range, also checking down to $-4$ for the additional projections below. All winners of I and III have $O=-2$. In II the odd winners have $O=2|A|-6$. All displayed winners have new margin two.

## Even number of full bases

Call an index $i$ private if some point in $Y_i$ has $H=\{i\}$. Call it shared if some point in $Y_i$ has $H=[3]$. Every index has at least one designation by the parity of $f=1-|H|$. Test III gives a private index in every pair. Thus at least two indices are private. Test I gives, for each pair $i,j$, either a shared index in the pair or a point of $R$ with
$$
|A|=2,\qquad S=\{i,j\},\qquad H=[3],\qquad O=-2. \tag{1}
$$
If all three $Y_i$ are singletons, at least two of them are private only, forcing (1). Otherwise $|Y|\ge4$. Together with the four $X$ classes this proves the eight-point bound.

If $i$ is not private, **at least two points of $R$ have $H=\{i\}$**. Indeed use $F\cup\{A_l,H_i\}$ for each $l$, where $F$ is the family of full bases. This is closed because a union involving an $A$ and a full base is full, and any output at an $H$ requires its own $S$ or $H$ as input. A winner satisfies $f+\epsilon_{A_l}+\epsilon_{H_i}\ge2$, forcing $f=0$, $l\in A$ and $H=\{i\}$ by the sign check. Such points are in $R$. If a single one serves all three choices, it lies in every $A_l$. If it also belongs to $S_i$ it is a private $Y_i$ point. Otherwise, use $F\cup\{S_i,H_i\}$, also closed. A winner satisfies $f+\epsilon_{S_i}+\epsilon_{H_i}\ge2$. Here $f=2$ would require $A=S=H=\varnothing$ and fail to win. Hence $f=0$ and $i\in S$, forcing $H=\{i\}$ by $O\le-2$. This supplies the second point.

We know $|R|\ge2$ from the distinct $A$ bases. If $|R|=2$, the [two-point description](split_classes.md#two-remaining-points) shows that both points belong to every $S_i$ and just one $A$ base each. Thus all indices are private and (1) is unavailable, so at least two are also shared. This recovers $|Y|\ge5$ and nine points of degree $h-1$ in this case.

It remains to exclude $|R|=3$, $|Y|=3$. If one index is shared, it is not private. Two remaining points are then reserved for its singleton $H$ pattern. The other two indices force (1) on the last remaining point. This point is the only one in $R$ belonging to either of their $S$ bases. Both bases would lie inside each $A_l$ containing the point, impossible. If no index is shared, all three points of $R$ are forced by (1), one for each pair. Each $A_l$ must miss a point of $R$ or it would contain every $S_i$. There are just three omissions, so each $A_l$ misses a different one. Each $S_i$ now lies inside the $A_l$ missing the point for the complementary pair. This again contradicts noninclusion.

## Odd number of full bases

By I, each $H_k$ contains a point from some $Y_i$ with $i\ne k$. Thus when $|Y|=3$ the extra $H$ memberships of these three points form a directed three-cycle.

As in [the earlier odd case](partners.md#3-three-more-classes), use $F\cup\{A_l\}$. A winner has $f=1$ and $l\in A$. The inequality $O\le-2$ now forces $H=S=\varnothing$ since $|A|\ge1$. Thus each $A_l$ contains a point of $R$ outside all $H$ bases.

Let $D$ consist of the points of $R$ with $f=-1$, $1\le|A|\le2$ and $S=H$ of size two. By II the rectangles $A\times S$ from $D$ cover $[3]\times[3]$. Each row and each column needs at least two rectangles. Thus $|D|\ge3$. If exactly three suffice, all have both sides of size two, with the omitted rows distinct and the omitted columns distinct. For every $i$, there is then an $A_l$ containing both points of $D$ in $S_i$. Since all $Y$ points are in $A_l$, some further point of $R$ must belong to $S_i$ and miss $A_l$. It differs also from the point outside all $H$ bases. This proves $|R|\ge5$ whether $|D|=3$ or $|D|\ge4$.

### The two possibilities at five

One point has $A=[3]$ and $S=H=\varnothing$. Indeed there is room for only one point outside all $H$ bases. For each of the other four points the table lists $(A,S)$ in bit masks with weights $1,2,4$. In every case $H=S$. The indices on the two sides may be independently renamed.

| Size of D | Four columns |
| --- | --- |
| 3 | $(3,3),(5,5),(6,6),(0,7)$ |
| 4 | $(1,3),(2,5),(5,5),(6,6)$ |

For three rectangles the additional point must belong to all $S_i$ and miss all three corresponding $A_l$, giving the first line. For four rectangles use $F$ together with all $H$ bases and any two $S_i,S_j$. This is closed, since an omitted $S$ or $A$ cannot be produced. A winner has $f+\sum_k\epsilon_{H_k}+\epsilon_{S_i}+\epsilon_{S_j}\ge2$, forcing membership in both $S_i,S_j$ by the sign check. Thus each pair occurs in $D$. For each $l,i$, some rectangle covering column $i$ contains row $l$ and another misses it, by coverage and $S_i\not\subseteq A_l$. The three rows of the $A$ incidence table are distinct. The checker enumerates all multisets of four rectangles out of $6\cdot3$ possibilities subject to these tests. Only the second line survives up to permutation.

## Consequence for the smaller families

If $q$ of the four classes $X_J$ are singletons, then $|X|\ge8-q$. Substitute this and the bounds above into $n=3+|X|+|Y|+|R|$. Each singleton gives a different [projection](partners.md#1-four-classes-from-the-parity-of-a-projection) with at most $N+3$ nonempty rows on at most $n-3$ points. Its unique strict majority misses a row, since the margin is two and $N>2$. In particular on 16 points at least two such projections are forced, or three for odd $N$. These are necessary conditions only.

Run `python3 -IBS parity.py` for the local calculations. The proof of the counting implications is analytic. Independent review is pending.
