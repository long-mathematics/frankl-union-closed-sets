# Rounding a projection by selecting unpaired rows

29 December 2026 · [Agreement tests](README.md) · [Local checker](rounding.py)

In a smallest strict Frankl counterexample with $2h+1$ rows including the empty row, count the pairs differing only in a given point $p$. Write $e$ for their number. Then

* $e\le h-2$ for every point.
* **If $e=h-2$, at least six other points have degree $h$.** If $p$ itself has degree below $h$, at least eight other points have degree $h$.
* In particular when there are at most six tight points, $e\le h-3$ in every direction.

The argument below also specifies incidence patterns on the rows outside the pairs. It uses the option of retaining only part of the projection. The result is a necessary condition, and does not give a universal frequency improvement.

## The rounding inequality

Let $H$ be a union-closed family of $2h$ nonempty sets. Assume $\{p\}\notin H$ and every point $x\ne p$ has degree $h-s_x$ with $s_x\ge0$. Erase $p$ and let $E$ be the projected rows with both lifts. The remaining projected rows form $D=D_0\sqcup D_1$, according to the unique lift's bit at $p$. Put $e=|E|$ and $d=|D|=2h-2e$. For $x\ne p$ put $P_x=\{B\in D:x\in B\}$.

Choose $C\subseteq D$ with $J=E\cup C$ union-closed, nonempty and of even size. Each row of $J$ is nonempty. If $J$ has a strict majority point $x$, then

$$
s_x+|C\mathbin{\triangle} P_x|\le d/2-2. \tag{1}
$$

Indeed write $g_J(x)=2\deg_J(x)-|J|$. Twice the signed sum on $J$ counts the paired rows with their original multiplicities. On $D$ it differs from the original sum by $+1$ at each agreement of the selection with $P_x$, and by $-1$ at each disagreement. Hence

$$
2g_J(x)=-2s_x+d-2|C\mathbin{\triangle} P_x|.
$$

The left side is at least four. In particular, when $d=4$, a winner must be tight, have $P_x=C$, and win by margin two. Different choices require different points. Each such choice must be an upset of $D$ under inclusion, since every $P_x$ is one.

Conversely, every upset of $D$ gives a union-closed $J$. Indeed $E$ is union-closed, and a union involving a selected row either lies in $E$ or contains that row in $D$. There can be additional choices. In particular, the union of a member of $E$ with any member of $D_0$ belongs to $E$, by taking both lifts of the former.

For general $d$, this gives a covering test. Let $\mathcal C$ be any collection of admissible choices with strict winners. For every nonnegative weight function $w$ on the choices,

$$
\sum_{C\in\mathcal C} w(C)\le
\sum_{x\ne p}\sum_{\substack{C\in\mathcal C\\|C\triangle P_x|\le d/2-2-s_x}} w(C).
$$

A violation contradicts the assumption of winners. At $d=4$ the exact patterns, including their monotonicity, are more informative than the number of choices alone.

## Applying minimality

Take $H$ to be a smallest normalized strict Frankl counterexample with its empty row removed. There are no singletons, by the injection adjoining a singleton in the original family. Here $h\ge3$. Indeed for $h\le2$ the nonempty rows other than the top must be pairwise disjoint, which is impossible for three such rows, and a single such row is also impossible when $h=1$. Every smaller nonempty union-closed family of nonempty sets has a strict majority, since otherwise adjoining the empty row gives a smaller counterexample.

If $d=0$, $E$ has all its degrees at most half, a contradiction. For $d=2$, choose the empty selection when $e$ is even and a singleton maximal in $D$ when $e$ is odd. Then $J$ is nonempty and smaller, contradicting (1). For $d=4$, $e=h-2\ge1$, and every choice of the required parity gives a smaller family when closed. Also $|D_1|\le2$ since $\deg_H(p)\le h$. Thus $|D_0|\ge2$.

**Odd $e$.** Every singleton from $D_0$ gives a closed choice, so each of its elements is maximal in $D$. For each $A\in D_0$, the selection $D\setminus\{A\}$ is also closed. Producing $A$ without using it would require only $D_0$ inputs, since any input with a one-lift supplies a one-lift of the output. But the other $D_0$ members are incomparable with $A$. Thus $A$ is minimal as well.

**Even $e$.** If $D_1$ is nonempty, take a maximal $B$ in $D_1$. For each $A\in D_0$, the pair $\{A,B\}$ gives a closed choice. A union involving $B$ has a one-lift, so it can only land in $E$ or at $B$. Since every such pair is an upset and there are at least two choices of $A$, the $D_0$ rows are mutually incomparable.

If $D_1$ is empty, suppose $A\subsetneq B$ in $D_0$. For either of the other two rows $C$, the pair $\{A,C\}$ cannot be closed because it omits $B$. Thus $A\cup C$ is a third row of $D_0$. The comparable pair $\{A,A\cup C\}$ is closed, so $A\cup C=B$ by the upset condition. Both other rows therefore lie strictly below $B$. Their union must equal $B$, since any union in $E$ lying below $B$ would force $B\in E$ by joining with $B$, and the other two rows are incomparable with one another and with $A$ (any comparable pair among the three would be a closed choice omitting $B$). But the closed selection $\{A,B\}$ requires a point in $B$ missing both other rows. This contradicts their union being $B$.

Now every pair in $D_0$ gives a closed choice, since its union has a zero-lift and cannot be in the antichain $D_0$. This excludes any $D_0$ row lying below a $D_1$ row. In the reverse direction, when $|D_1|=2$ use the closed choice $D_1$. When $|D_1|=1$ use its pair with any other $D_0$ row. This proves that every $D_0$ row is isolated in the inclusion order on $D$ in both parities.

**Counting.** The only possible comparison is between two $D_1$ rows. If none exists then all eight choices of the required parity are upsets. If one exists, exactly two of the eight fail to be upsets (include the smaller and exclude the larger, then choose the other two bits subject to parity). Each of the remaining choices needs a distinct tight point outside $p$. In the latter case $|D_1|=2$, so $p$ itself is tight. This proves the stated bounds.

## A smallest exceptional family

Consider instead a [smallest exceptional family](README.md#a-reduction-to-unique-abundance) $H$ of $2h$ nonempty rows. Its sole strict majority point $p$ misses some row. Assume $\{p\}\notin H$ and $h\ge5$. Then $d\ge4$. If $d=4$, at least four other points have degree exactly $h$. This improves to six when $e$ is even and to eight when $e$ is odd and $p$ has degree $h+1$.

Indeed a smaller nonempty union-closed family $J$ of nonempty rows must have a strict majority. If it did not, it would have at least three rows. Add a new point to every row except one minimal row. Union closure survives and the new point becomes the sole strict majority, missing one row. This contradicts minimality. Therefore the previous argument still excludes $d=0,2$.

At $d=4$ each closed selection of even total size gives a family with size at least four and strictly less than $2h$. Its winners have margin two by (1), so none is universal. A sole winner would again contradict minimality. Thus each admissible selection forces at least **two** distinct points of degree $h$. A linear extension of the inclusion order on $D$ gives nested upsets of sizes zero through four. For even $e$ this supplies three choices of even total size. For odd $e$ this supplies two. If also $\deg_H(p)=h+1$, then $|D_1|=3$ and the single $D_0$ row is isolated by the odd-$e$ argument above. Its singleton and its complement are two choices. A maximal $D_1$ singleton and the complement of a minimal $D_1$ singleton give two more, proving the last bound.

## Verification

Run `python3 -IBS rounding.py`. The [checker](rounding.py) tests the identity on 19,946 selections from 1,746 labelled families on four bits with neither the empty row nor the distinguished singleton. The identity itself does not require even sizes. Separately it enumerates 931 relaxed tables for the four-row Frankl case. It allows each incomparable pair to have either a paired output or any common upper bound with a compatible lift. It tests choices forced closed by those data and checks that each such choice respects inclusion and all unions recorded inside $D$. Only the antichain and the single comparison within $D_1$ survive. This table check concerns $|D_1|\le2$. The exceptional-family extension is analytic. No existence of a counterexample realizing the boundary is asserted.
