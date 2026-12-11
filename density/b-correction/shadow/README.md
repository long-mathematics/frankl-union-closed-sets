# Upper shadows, mean rank and the one-third threshold

For every union-closed family the signed form of the Karpas shadow bound gives an average-rank inequality. Its right side is attained at every possible density from one quarter to one half if the ambient cube can have an unused coordinate. For families whose union is the full ground, Balla, Bollobás and Eccles give the exact adjustment. We also derive a constraint on the sizes and total rank of the individual root classes. The constraint rules out a small fractional obstruction. A separate construction shows why nonempty root classes and almost all of the strict directional inequalities still allow a shadow arbitrarily close to half the cube.

## The signed identity

Let $N=2^n$, $\mathcal A\subseteq Q_n$ be a nonempty union-closed family, $m=|\mathcal A|$, $\beta=m/N$, $d_i=|\{A\in\mathcal A:i\in A\}|$, and $a=m^{-1}\sum_A|A|$. In direction $i$ let $u_i$ count edges with lower endpoint in $\mathcal A$ and upper endpoint outside, and $b_i$ count edges with the reverse membership. Write $e=\sum_i u_i$, $b=\sum_i b_i$. The $u_i$ upper endpoints form the class $S_i$. Each such vertex $X$ has a unique root $i$, meaning no member of $\mathcal A$ contained in $X$ contains $i$. Indeed $X-i\in\mathcal A$ and union closure forbids any other contained member from covering $i$. Thus $e=|S|$ for the external upper shadow $S=\bigcup_i S_i$. No two different $S_i$ are cube-adjacent. To see this, if $X\in S_i$ and $X+j\in S_k$, then $k=i$ or $k=j$, since all other coordinates of $X$ are covered by $X-i$. The case $k=j$ would give $X\in\mathcal A$. Each component of $S$ therefore lies in a single $i$-facet and misses direction $i$. Kotlov's theorem as applied by Karpas gives $e\le N/2$. This edge definition also applies when the empty row is absent. [Karpas, §4 and Theorem 1.3](https://arxiv.org/abs/1708.01434)

Counting the two ends of each coordinate fibre gives $u_i-b_i=m-2d_i$. Write $I=2(e+b)/N$ for influence and $B=2\sum_i|u_i-b_i|/N$ for the absolute first-level correction. The signed correction $P=2(e-b)/N=2\beta(n-2a)$ satisfies
$$
 I+P=4e/N\le2.
$$
The substitution $B=P$ requires $d_i\le m/2$ for every $i$, as in a hypothetical strict counterexample. There $u_i>b_i$ for every $i$.

## Exact ambient mean rank

Let $J(m)=\sum_{j=0}^{m-1}\operatorname{popcount}(j)$. The edge-isoperimetric theorem bounds the internal edges by $J(m)$, so $I\ge F(\beta)=2(nm-2J(m))/N$. Consequently
$$
 a\ \ge\ \frac n2-\frac{2-F(\beta)}{4\beta}.
\tag{1}
$$
Every dyadic $\beta\in[1/4,1/2]$ attains (1) in its ambient cube of dimension $n\ge2$. Split off two coordinates, put $M=2^{n-2}$, $h=m-M$, and take the full tail cube in slice $00$ and the last $h$ binary tail words in slice $01$. The upper segment is an up-set and the family is union-closed. The unused bit supplies $m$ upward exits. The other distinguished bit supplies $M-h$, and there are no tail exits. Thus $e=N/2$. The upper segment is the antipode of the first $h$ words, so the internal edge count is $J(M)+h+J(h)=J(m)$. This also gives the exact ambient weight minimum in this density interval, consistent with the general theorem of Balla, Bollobás and Eccles. [Balla, Bollobás and Eccles, Theorem 3](https://www.igorballa.com/nov-30-UC.pdf)

Reimer gives $a\ge\tfrac12\log_2m$. Throughout $1/4<\beta<1/2$, (1) gives a strictly larger lower bound. In fact $F(\beta)\ge2\beta\log_2(1/\beta)$ by weak cube isoperimetry, and $\beta\log_2(1/\beta)>1/2$ there by strict concavity and equality at both endpoints. At either endpoint (1) and Reimer have the same right side. [Reimer, An Average Set Size Theorem](https://doi.org/10.1017/S0963548302005230)

For $1/3\le\beta\le1/2$, $F(\beta)+2\beta\ge2$ gives $a\ge(n-1)/2$. This scalar step admits equality at $1/3$ and at every $x_j=1/3+1/(6\cdot4^j)$, $j\ge0$. Indeed $g(x)-2=(g(4x-1)-2)/4$ on this interval for $g=F+2x$. On $[1/2,1]$ the recursion gives $g(y)=2+F(2y-1)/2$, which equals two only at its endpoints. The only ambient equality densities are thus the dyadic $x_j$; $1/3$ is a limiting density. For instance on five ambient points the integer masks $0,1,\ldots,7,13,14,15$ have density $11/32$, and their mean rank is exactly two. [Profile recursion](../../frankl_density.tex)

If $[n]=\bigcup\mathcal A$, then $a>(n-1)/2$ throughout $1/3\le\beta\le1/2$. For these $m$, Balla, Bollobás and Eccles give minimum total rank $f(m-1)+n$, where $f(m)$ is the unrestricted minimum. Their nested minimizing families grow by one row, of size at most $n-1$ because $m\le2^{n-1}$. Thus the full-ground minimum exceeds $f(m)$ by at least one. It also exceeds the bound in (1) by at least $1/m$ in mean rank throughout $[1/4,1/2]$. Above half density, Reimer already gives $a>(n-1)/2$. [Balla, Bollobás and Eccles, Theorems 3 and 12](https://www.igorballa.com/nov-30-UC.pdf)

## A root-class inequality

Put $L=\sum_{X\in S}|X|$ and let $T_2$ count missing nonempty rows with exactly two roots. Then
$$
 ne-L-\sum_i J(u_i)\ \le\ b+2T_2. \tag{2}
$$
For a missing nonempty $Y$ the roots are $Y$ minus the union of the family rows it contains. There is at least one root by union closure, with the union of zero rows taken as empty. From $X\in S_i$, count all increments $X\to Y=X+j$. Within $S$ these give at most $\sum_i J(u_i)$ internal edges by isoperimetry on each class. Those ending in $\mathcal A$ give at most $b$. For any other endpoint $Y$, every root lies in $\{i,j\}$ since $X-i\in\mathcal A$. A unique root $r$ would imply $Y-r\in\mathcal A$ by taking the union of the contained rows, since $|Y|\ge2$ and $Y-r$ is nonempty. This would put $Y$ in the shadow. Thus $Y$ is doubly rooted, $j$ is one of its roots, and such $Y$ can receive at most two increments. The total number of increments from $S$ is $ne-L$, proving (2).

For $e>0$, let $s=e/N$, $p_i=u_i/e$, $\bar k=L/e$, $D=e-b$, and let $H_2(p)$ be Shannon entropy in bits. Substituting $J(u)\le u\log_2(u)/2$ and $T_2\le N-m-e$ gives
$$
 s\left[1+\frac n2-\bar k+\frac12\log_2(1/s)+\frac12H_2(p)\right]+D/N
 \ \le\ 2(1-\beta). \tag{3}
$$
Thus many classes of comparable size require substantial mean shadow rank when the shadow is large. Mere nonemptiness gives no positive density-only improvement to $e\le N/2$, even under separation and almost all strict signs. [Construction](obstruction.md)

At $n=4$, $\mathcal A=\{0,4,8,12,15\}$ has density $5/16$, $(u_i)=(4,4,0,0)$, $(b_i)=(1,1,1,1)$, $L=16$ and $T_2=3$. Average its 24 coordinate permutations. The first moments then have $u_i=2>b_i=1$ in every direction and $e=8$. Substituting these integral mean counts into (2) would require $12\le10$. Thus (2) removes this spurious symmetric solution of the linear first-moment relaxation. No individual relabelling is a Frankl counterexample.

## Conditional application below one third

If the proposed inequality $I+B\ge g(\beta)$ holds, a strict counterexample must have $e/N\ge g(\beta)/4$. Therefore any upper bound $e/N<g(\beta)/4$ under the strict counterexample hypotheses rules it out. A saving $e/N\le1/2-\delta(\beta)$ suffices when $\delta(\beta)>(2-g(\beta))/4$. A uniform positive saving near one third would cover an interval below it by continuity. The pointwise assertion $\delta(\beta)>0$ alone does not compare the two sides at a given density. At one quarter the strict comparison requires $\delta>1/8$. Equations (2)–(3) currently give no such unconditional saving. The empty-row argument in the parent note also permits some equality cases and gives a finite-size correction. [Candidate, status and empty-row refinement](../README.md)

## Exact checks

The C++ enumeration generates each labelled union-closed family exactly once by assigning numerical masks in descending order and checking all unions whose two parents are already present. It includes families omitting the empty row. The maxima of $e$ equal $N/2$ at every size from $N/4$ through $N/2$ on four and five points even with full support. Requiring all $S_i$ nonempty lowers some maxima. Full-ground, all-class equality occurs at $(n,m)=(4,4),(5,10)$ in that range. The C++ replay also compares the exact mean-rank minimum for every listed size, checks the directional identities on every family, and verifies (2) and its edge accounting exhaustively on four points. The Python checker verifies the analytic constructions and computes their statistics from their actual cube vertices. Both use integer or rational arithmetic.

```sh
g++ -O2 -std=c++17 -Wall -Wextra -pedantic census.cpp -o /tmp/frankl-shadow-census
/tmp/frankl-shadow-census | diff - census.txt
python3 -IB check.py | diff - checked.txt
```
