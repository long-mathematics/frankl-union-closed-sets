# At most five centers in a normalized fifteen-point counterexample

Research draft for independent review · 12 December 2026

**Proposed theorem.** In a normalized strict counterexample on fifteen points, at most five points can dominate other columns. Equivalently, at least **ten** of the fifteen possible 14-sets must occur. The result applies whether or not the family contains triples. One linear certificate excludes both six and seven centers, over the full range of family sizes. There are no inputs from any earlier lower bound on family size or any small-rank Frankl-completeness calculation.

Here a strict counterexample is a family of distinct sets with full union, closed under unions and with every point in strictly fewer than half the rows. Use the stable normalization with distinct columns, the empty set and odd size, described below. Write $i>z$ when every row containing $z$ contains $i$ and the columns differ. Call $i$ a center and $z$ a leaf. Stability means that any row containing $i$ also occurs with $z$ added. The argument applies to the normalized family. Compression can change the column order.

## 1. Why six pairs suffice

Every leaf has exactly one strict superior. If two points dominated it, stability would force each of their columns to contain the other. In particular no center is a leaf, and there are at most seven centers. The union of all rows omitting $i$ misses precisely $i$ and its leaves. Thus the complement of a point is present exactly when the point is not a center.

If there are at least six centers, choose six and one of their respective leaves each. These six ordered pairs are disjoint. Leave the other three points unpaired, without prescribing their incidences. At least two of these three points have present complements. The complement of every selected leaf is present.

The proof uses two additional facts. First, singletons and pairs are impossible. Adjoining a singleton to an avoiding row gives an injection. For a pair the same injection sends rows avoiding both into rows containing both, so the sum of the two frequencies is at least the family size. Second, in every direction there are at least five edges, where an edge is a pair of rows differing at that point alone. The latter uses the [fourteen-point result](https://github.com/long-mathematics/frankl-union-closed-sets/tree/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/fourteen) via the [directional argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/rank-entropy/rank.tex), included in Section 5.

## 2. Keeping all three states of a pair

A row has one of three states on each pair, 0 for neither, 1 for the center only and 2 for both. A union takes the coordinatewise maximum. Stability lets us change a 1 into a 2 in any present row.

Randomly permute the six pair positions and independently the three remaining points. Put $p=6$, $q=3$. For a specified row $A$ let $a=(a_0,a_1,a_2,i)$ count its pair positions in each state and its $i$ unpaired points. Then
$$
 |A|=a_1+2a_2+i,\qquad S(a)=\frac{p!}{a_0!a_1!a_2!}\binom qi.
$$
Write $x_a$ for its membership probability. Its value is 1 for the bottom, top, and the type missing just a selected leaf. Other present candidates have size at least three. For two specified rows $A,B$ let $h_{uv}$ count pair positions in state $u$ in $A$ and state $v$ in $B$. Let $i,j$ be their respective unpaired counts, and $t$ their intersection among the unpaired points. Their joint membership probability $y$ is indexed by $(h,i,j,t)$ up to transposition and exchange of $i,j$. The types $a,b$ are obtained by row and column sums. The number of ordered pairs represented is
$$
 W=\frac{p!}{\prod_{u,v}h_{uv}!}\binom qi\binom it\binom{q-i}{j-t}.
$$
The checker substitutes $x_a$ for the diagonal and removes forced indicators. All remaining variables belong to $[0,1]$. Each quantity is an average for a fixed family under relabeling. We make no symmetry assumption on the family itself.

## 3. The linear inequalities

* The joint probability is at most each single probability and at least $x_a+x_b-1$.
* Replacing $B$ by $A\cup B$ cannot decrease the joint probability. Send each cell $(u,v)$ to $(u,\max(u,v))$ and change $(i,j,t)$ to $(i,i+j-t,i)$.
* In a nonempty cell $(u,1)$ choose one pair position. Changing its second state to 2 cannot decrease the joint probability. Apply the corresponding single-row inequality too.
* For each fixed $A$ consider five groups of points. These are the centers in states 0, 1 and 2, and the unpaired points inside and outside $A$. For a group of size $s$, let $e$ be its number of points in $B$. The five $e$ values are $a_0-h_{00}, a_1-h_{10}, a_2-h_{20}, t, j-t$. Multiply $2\deg(z)+1-|\mathcal F|\le0$ by the indicator of $A$ and sum over the group. Averaging gives
$$
 f=s x_a+\sum_B (2e-s)y\le0.
$$
Here each pair type has multiplicity $W/S(a)$ in the sum for fixed $A$. To multiply by the complementary indicator instead, take $d=p$ for a center group or $d=q$ for an unpaired group. For each row type $b$ let $v_b=p-b_0$ or $v_b=j$, respectively. Symmetry within that class gives
$$
 s\left(d+\sum_b S(b)(2v_b-d)x_b\right)-d f\le0.
$$
* For every $a$ the sum of joint probabilities over pairs with first type $a$ and second row the complement of an unpaired point, including multiplicities $W$, is at least $2 S(a)x_a$.
* In the ordered pairs with $A\subset B$ and $|B|=|A|+1$, the changed coordinate adds either a center, a selected leaf or an unpaired point. Sum $Wy$ over each of these classes. The totals must be at least $5p,5p,5q$ respectively.

## 4. Replay

All expressions are written with right side zero and sign $\le$. The checker omits expressions with no positive coefficient. It generates 213,009 rows, uses a nonnegative integer multiplier for each, and checks the weighted sum. Its constant is 9,999,999,382. The absolute sum of negative nonconstant coefficients is 699,665. Therefore even setting every variable with negative coefficient to 1 and every other variable to 0 leaves a **positive margin of 9,999,299,717**. This contradicts the nonpositive sum.

Extract the archive and run with Python 3.10 or later.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
~~~

MOSEK was used for discovery. The replay needs only the Python standard library. The audit builds three union-closed families with the six pairs, with an extra leaf on an existing center or with a seventh center in the last two cases. It checks joint counts and substitutions against explicit rows. The examples have frequent points. For degree and edge constraints the test verifies the exact left sides by counting, without assuming the desired signs. This is a test of implementation. The proof relies on the universal argument and the integer certificate.

## 5. Normalization and the edge bound

Write the normalized family size as $m=2D+1$, and $\delta_z=D-\deg(z)$.

For clarity we include the relevant argument from the linked rank proof. It suffices that every union-closed family with nonempty union on at most fourteen points has a frequent point. Equal columns could then be merged, or unused points discarded, to contradict strict failure. Adding the empty set preserves strict failure. At an even size, removing a minimal nonempty row preserves closure and leaves all degrees below half the new size by integrality. The top cannot be lost, since a single nonempty member would already give a frequent point.

If column $z$ is strictly below $i$, move each $i$-row missing $z$ to its enlargement by $z$ when that enlargement is absent. Targets are distinct and the new degree of $z$ is at most the degree of $i$. A union involving a moved row is the old union with $z$ added, which is available. If a union of two unchanged rows were moved, one of the rows would contain $i$ and have its enlargement present, forcing the enlarged union already. This proves closure. Each effective move increases total incidence, so the process terminates. No nonempty row gets smaller.

Fix a point $i$. Write $P_i$ for the lower endpoints of the edges in direction $i$, meaning pairs of members differing only at $i$. Let $r=|P_i|$, $j_z$ be the number of these lower endpoints containing $z$, and $d=\min_{z\ne i}(\delta_z+j_z)$. Project away $i$. The projected family has size $m-r$ and maximum degree $D-d$ because precisely the edges coalesce. The fourteen-point theorem gives $r\ge2d+1$, so at least one edge exists.

Let $M_i$ be the union of the members avoiding $i$. Joining it to an upper endpoint shows $M_i\in P_i$. If $j_z=0$, then $z$ is absent from $M_i$ and all $r$ upper endpoints. Hence $\delta_z\ge\delta_i+r$ and this point does not attain $d$.

Suppose a minimizer $z$ has $j_z=1$, so $d=\delta_z+1$. The only lower endpoint containing $z$ is $M_i$. Let $\mathcal D$ consist of rows containing $z$ strictly inside $M_i$. At least $r-1$ of the $i$-rows miss $z$. Counting the $z$-rows inside $M_i$ gives
$$
 |\mathcal D|\ge r-2+\delta_i-\delta_z\ge r-2d.
$$
Every $A\in\mathcal D$ satisfies $A\cup B=M_i$ for every $B\in P_i$, by joining $A$ with both endpoints. Thus every $y\ne i$ with $\delta_y+j_y<r$ belongs to every such $A$. Indeed $y\in M_i$ by the zero case, and some $B$ omits it.

Delete the first $r-2d$ rows of $\mathcal D$ in increasing size from the projection. No projected subset of a deleted $A$ could lift to a row containing $i$, since adjoining $A$ would create the forbidden edge over $A$. Thus a representation of $A$ as a union of two proper projected subsets would use a smaller member of $\mathcal D$ already removed. Closure and the projected top survive. The remaining size is $2(D-r+d)+1$. Each point with $\delta_y+j_y<r$ lost $r-2d$ occurrences, and all others had degree at most $D-r$ already. This contradicts the fourteen-point theorem. Therefore $d\ge2$ and $r\ge5$.

The remaining cases with zero through five centers are open. The derivation and its translation into the finite system require independent review.
