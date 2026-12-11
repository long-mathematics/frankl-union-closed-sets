# A section inequality and the equality issue at density one third

Let $A$ be any $k$-element subset of the $n$-cube. Put $E(k)=\sum_{j=0}^{k-1}\operatorname{popcount}(j)$, let $e(A)$ count its internal edges, and put

$$
D(A)=2(E(k)-e(A)),\quad
s_i(A)=\sum_{x\in A}(2x_i-1),\quad b(A)=\sum_i |s_i(A)|.
$$

The proposed inequality is $D(A)+b(A)\ge k$ for $k\le 2^{n-1}$. This is $I(A)+B(A)\ge F(c)+2c$ at density $c=k/2^n$ in the manuscript's normalization. We use the symmetric version with right side $\min(k,2^n-k)$ when taking sections. Both $D$ and $b$ are invariant under taking the complement of $A$. For $D$ this follows by writing it as the excess boundary above the lexicographic minimum, whose profile is symmetric.

## Two unrestricted coordinates beyond a symmetric block

**Theorem.** Choose disjoint coordinate blocks $P,Q$ covering the ground set. Suppose $A$ is invariant under simultaneously reversing all bits of $P$. Suppose also that all but at most two coordinates of $Q$ are unate: for each of these, a fixed choice of increasing or decreasing orientation makes the indicator monotone in that coordinate. Then $D(A)+b(A)\ge\min(k,2^n-k)$. The membership rules in the two exceptional bits can be arbitrary. Either block may be empty.

Thus four arbitrary antipodal sections in $P$, arranged on the two extra bits in any order, always satisfy the proposed bound. Both a positive imbalance smaller than $k$ and non-antipodal families occur here. The proof also applies when the relevant conditional biases have aligned signs without monotonicity.

**Section computation.** By complementation take $k\le 2^{n-1}$. Split on bit $i$, obtaining sections $C,D$ on a cube of size $N=2^{n-1}$, ordered by $x=|C|\le y=|D|$. Write $t=|C\cap D|$, and define the total singleton cancellation

$$
L=\sum_{j\ne i} (|s_j(C)|+|s_j(D)|-|s_j(C)+s_j(D)|).
$$

Let $T(A)=D(A)+b(A)-\min(k,2^n-k)$. The symbols $D(A)$ and $D$ denote respectively the edge deficit and the larger section. Internal edges split as $e(A)=e(C)+e(D)+t$. The newly split coordinate contributes $y-x$ to $b(A)$. Since $x+y\le N$, subtracting the two child slacks gives the exact identity

$$
T(A)-T(C)-T(D)
 =2(E(x+y)-E(x)-E(y)-t)+(y-x)-L-(2y-N)_+ . \tag{1}
$$

Hart's inequality gives $E(x+y)-E(x)-E(y)\ge x$. If $L=0$, the right side of (1) is at least $\min(y-x,N-k)$. In particular the step is strict at a below-half root with unequal sections.

If $y-x\le N/2$ and at most one summand of $L$ is nonzero, the right side of (1) is still nonnegative. For $y\le N/2$ apply Hart directly. For $y>N/2$ write $y=N/2+z$ with $0<z\le x$ and $x+z\le N/2$. By binary digit counting $E(N/2+s)=E(N/2)+E(s)+s$ for $0\le s\le N/2$. Hence $E(x+y)-E(x)-E(y)=x+E(x+z)-E(x)-E(z)\ge x+z$. In both cases (1) is at least $|C\mathbin{\triangle}D|-L$. For the only possibly cancelling coordinate $j$, its contribution is at most $|s_j(C)-s_j(D)|\le|C\mathbin{\triangle}D|$. The two digit-sum facts also appear as Lemmas 4 and 5 in the original antipodal paper. [Ellis and Leader](https://arxiv.org/pdf/1609.04270)

**Choosing the split.** With two unrestricted bits select the less imbalanced of the two. Its imbalance $y-x$ is at most $N/2$: for two coordinates $i,j$, the sum $|s_i(A)|+|s_j(A)|$ is at most $2\cdot 2^{n-2}=N$. Indeed after orienting each sign positively, a row contributes $2$, $0$, or $-2$, and at most $2^{n-2}$ rows contribute $2$. This is Ellis–Leader Lemma 6. In either section every $P$-bias vanishes, and all unate biases retain their common orientation. Only the other unrestricted bit can cancel. Apply (1). With one unrestricted bit, split on it and use $L=0$. Then split on any remaining unate bits, again with $L=0$. When only $P$ remains, the family is antipodal, so Ellis–Leader Theorem 2 proves the claim; a cube of dimension zero is immediate. Taking a complement at any node preserves all hypotheses and reverses the monotone orientations together. [Ellis and Leader](https://arxiv.org/pdf/1609.04270)

The condition on cancellation cannot simply be deleted from (1). For $A=\{000,111\}$, splitting any coordinate gives disjoint singletons of opposite orientation in **both** remaining bits. Here $L=4$ while the symmetric difference has size two. The desired inequality holds with equality by antipodality, but the slack of the child inequalities does not propagate via the nonnegativity of (1).

## A binary quotient argument in arbitrary rank

Let $f(x)=h(Mx)$ for a surjective binary matrix $M$ of rank $r$. Choose $r$ independent input columns as a basis of the quotient, and express the remaining columns in that basis. Suppose some subcollection of the extra columns has XOR equal to the vector $p=(1,\dots,1)$. For every $h$ and every $r$, $I(f)\ge g(c)$ at density $c\le1/2$.

Indeed write $I_v(h)=\Pr[h(y)\ne h(y+v)]$ for uniform $y$. An input coordinate contributes the influence along its corresponding quotient column. The basis columns give $I(h)$; by a union bound along successive translations, the sum of influences along the chosen extra columns is at least $I_p(h)$. Ellis–Leader's antipodal inequality applied to the two slices $h(y)$ and $h(y+p)$ gives $I(h)+I_p(h)\ge g(c)$. Every singleton Fourier coefficient of $f$ vanishes here. For a basis input $j$, an extra column hits $j$ since their sum hits $j$; changing that extra input and compensating in the basis preserves $Mx$ while reversing $x_j$. For a nonbasis input, compensating with the basis also preserves $Mx$. This proves the sharp correction for this class. For example, $h$ can depend on arbitrarily many independent block parities, each using at least two disjoint input bits, by choosing one basis and one extra column per block.

More generally let $U$ be the union of the supports of **all** extra columns. If some subcollection has XOR $p=\mathbf1_U$, the same comparison gives $I(f)\ge I(h)+I_p(h)$. The last quantity is the ordinary influence of the two-slice lift, now invariant under simultaneous reversal of the coordinates in $U$ and its new slicing bit. The lift has singleton sum $\sum_{j\notin U}|\widehat h(\{j\})|$, exactly $B(f)$ by the basis calculation. Thus the section theorem proves the correction whenever $h$ is unate in all but at most two coordinates outside $U$, including the case $|[r]\setminus U|\le2$ with completely arbitrary $h$. [Quotient normalization and finite tests](../README.md) · [Ellis and Leader](https://arxiv.org/pdf/1609.04270)

## Three general consequences of published inequalities

1. By Ellis–Leader Theorem 3, $2e(A)+|A\cap\bar A|\le2E(k)$, where $\bar A$ denotes the image under reversal of every bit and $k\le2^{n-1}$. Therefore **$b(A)\ge|A\setminus\bar A|$ is sufficient**. This can apply below $b=k$. The intersection may vanish even when all singleton biases vanish. [Ellis and Leader, Theorem 3](https://arxiv.org/pdf/1609.04270)
2. Ellis–Keller–Lifshitz give an absolute $C\ge1$ and an isometric lexicographic segment $G$ of size $k$ such that $|A\triangle G|\le C D(A)$. The segment lies in one coordinate halfcube. If $a$ points of $A$ lie in the other half, $2a\le |A\triangle G|$ and hence $k\le \max_i|s_i(A)|+CD(A)$. Thus $D(A)+b(A)\ge k/C$ for arbitrary $A$. More precisely, the $j$-th absolute imbalance of $G$ can fall by at most $CD(A)$ in passing to $A$. Summing the positive lower bounds gives $b(A)\ge\sum_j(|s_j(G)|-CD(A))_+$. Their Theorem 1.5 supplies an absolute factor, whereas the conjecture studied here asks for factor one on $D(A)$ using the sum of imbalances. [Ellis, Keller and Lifshitz, Theorem 1.5](https://arxiv.org/pdf/1612.06680)
3. At density $1/2$ Parseval gives $I+B\ge2+\sum_i a_i(1-a_i)$ for $a_i=|\widehat f(\{i\})|$. Equality implies either all singleton coefficients vanish or $f$ is a signed dictator. A dictator witnesses $I+B=2$ and $B>0$, explaining why the manuscript's Boolean Theorem 2 excludes zero mean. [Density manuscript, Theorem 2](../../frankl_density.tex)

## Why conditional density one third needs no extra rigidity conjecture

For dyadic $1/3<c\le1/2$, $g(c)=F(c)+2c\ge2$. The equality values are exactly

$$
c=\frac13+\frac1{6\,4^r},\qquad r=0,1,2,\ldots .
$$

Indeed, $g(c)-2=(g(4c-1)-2)/4$ on $[1/3,1/2]$. Above $1/2$ the first term of the Takagi series gives $F(y)\ge2(1-y)$, with equality exactly at $y=1/2$ or $1$ since the next term requires $2y$ integral. For $c>1/3$, the map $c\mapsto4c-1$ increases the distance from $1/3$ fourfold until reaching $[1/2,1]$. Inverting at $1/2$ gives the stated sequence. Inverting $1$ first gives $1/2$. The repository's Boolean Theorem 2 already handles $3/8$ and all below-half densities at least $17/48$ whenever $I+B\le2$. A proof of the weak profile for all $c$ would leave a logical equality question for *arbitrary* Boolean sets at $11/32,43/128,\ldots$. [Density manuscript, sections 1 and 4](../../frankl_density.tex)

For a counterexample to Frankl's conjecture the equality issue has a short independent resolution. Adjoin the empty row if necessary and write $A$ for this union-closed family, retaining strict rarity of every coordinate. The presence of a singleton would inject every row omitting it into the rows containing it. Hence $\varnothing$ has no internal cube edge. For $k\le 2^{n-1}$, delete this isolated vertex to form $A'$. Each $s_i(A)$ is a negative integer, so $b(A')=b(A)-n$. Also $e(A')=e(A)$. It follows **exactly** that

$$
T(A)=T(A')+2\operatorname{popcount}(k-1)+n-1.
$$

For $n\ge2$ the last two terms give a positive gain. If the proposed inequality holds at all sizes, applying it to $A'$ proves strict $I(A)+B(A)>g(c)$ for the counterexample. Karpas's bound gives $I(A)+B(A)\le2$ by the upper-shadow argument in the density manuscript. At or above one half use the already proved density theorem. This proves the implication from the proposed weak profile to Frankl at all densities at least one third, including the exceptional dyadics. Union closure of $A'$ is unnecessary for this inference. It also shows why the general Boolean equality statement and the union-closed consequence have different proof requirements. [Karpas, Theorem 1.3](https://arxiv.org/abs/1708.01434) · [Density manuscript, application](../../frankl_density.tex)

## Checks and scope

Run `python3 -B check.py` and compare with [checks.txt](checks.txt). The checker directly counts edges, signed imbalances and section losses on all 39,203 subsets of at most 16 vertices of a five-cube invariant under a fixed three-coordinate flip. Of these, 32,744 have $0<b<k$. There are 17 equality cases, none in that strict intermediate range. It also checks the scalar equality sequence through denominator 2,048. The section theorem is dimension-independent. The sharp inequality for arbitrary Boolean sets outside the conditions proved here remains open in this work.
