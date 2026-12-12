# Excluding exactly four centers on fifteen points

Research draft for independent review · 12 December 2026

**Proposed theorem.** A normalized strict counterexample on fifteen points cannot have exactly four centers. Together with the exclusions of [six or more](Frankl-centers.md) and [exactly five](Frankl-five-centers.md), this forces **at most three centers** and **at least twelve 14-sets** in the normalized family.

One certificate treats triples, four-sets and larger minimum sizes together. It includes all choices of additional leaves. The crucial extra test keeps track of which centers occur without their chosen leaves. For each fixed set of such positions we can form squares using the remaining pairs as single units. The same joint membership probabilities must also give the correct counts on the original fifteen points, including after one random deletion.

The proof requires no earlier numerical bound on the size of a counterexample.

Let $\mathcal F$ be a family of distinct sets with full union on fifteen points, closed under unions, with all frequencies strictly below half its size $m$. Use the normalization in Section 4. Assume exactly four centers. Set $s=3$, since adjoining a singleton or a pair to rows missing it rules out these two sizes. The following two ways of counting pairs must agree. One follows successive deletions, the other records the states on four disjoint center-leaf pairs. Equation (5) makes the two counts identical, separately for every pair of sizes and intersection size.

## 1. One random descent

Start at the top $K=[15]$. While $K$ is nonempty, choose $y$ uniformly in $K$, independently of past choices given $K$. Replace $K$ by
$$
 J=\bigcup\{A\in\mathcal F:A\subseteq K,\ y\notin A\}.
$$
The new set belongs to the family, since we included the empty set. Every member in $K$ that avoids $y$ lies in $J$. A single deletion may therefore remove several points without losing any of those members.

Record the sizes visited so far as a strictly decreasing sequence $p=(15,\ldots,k)$. With minimum nonempty size at least $s$ there are $2^{15-s}$ possible positive histories, including the start. These are indices in one system. We do not pick a history for the counterexample or solve a separate problem for each history.

For a history $p$ let $M_p(a,b,h)$ be the expectation of the following quantity, taken as zero unless the descent visits $p$. Count ordered pairs of members inside the current $K$ with sizes $a,b$ and intersection size $h$, and divide by
$$
 \binom ka\binom ah\binom{k-a}{b-h}.
$$
Equivalently, uniformly relabel the $k$ points and test membership of two specified sets. All entries are in $[0,1]$ and are **unnormalized** over the history event. Thus $M_p(0,0,0)$ is the probability of visiting $p$. Both the empty set and $K$ are always present on this event. At the root write $P=M_{(15)}$.

## 2. Linking parents and children

For $t=a+b-h\le k-1$, write $pj$ for the history obtained by appending $j$. Then
$$
 \binom{k-1}t M_p(a,b,h)
 =\sum_{0\le j<k,\ j\ge t}\binom jt M_{pj}(a,b,h). \tag{1}
$$
Ignore forbidden positive sizes below $s$. A fixed pair survives with probability $(k-t)/k$ because precisely the points of its union can destroy it. The surviving ordered pairs are exactly those inside $J$. The number of arrangements on a fixed $t$-point union is common to both sides and cancels. At $t=0$ this simply distributes probability, including the possible empty child.

When $j=k-1$, the deleted ground $K\setminus\{y\}$ itself is present. Two further identifications follow.
$$
 M_{pj}(0,i,0)=M_p(i,j,i),\qquad
 M_{pj}(a,b,h)=M_p(a,b,h)\quad(a+b-h=j). \tag{2}
$$
The first counts an $i$-set inside a uniformly chosen present $(k-1)$-set, weighting by the probability that this last set is present. The second uses the fact that a present pair spanning the deleted ground forces its union to be present. The code identifies these entries directly, using symmetry, the diagonal and the known top and bottom indicators first. The empty child requires only its probability. Keys with tag 200 encode a history and pair type. The root uses the empty tuple for the constant, one rank for a single membership and a triple for a pair.

## 3. Linear tests on each restriction

All the restrictions used here are union-closed and inherit the same forbidden configurations, since their sets are original members. No local restriction is assumed to be a strict counterexample. **The frequency inequalities are applied only to the global profile.**

Use the local Frankl-completeness bounds in [Pulaj, Corollaries 11–12](https://arxiv.org/pdf/1903.02317) and [Pulaj and Wood, introductory summary and Theorems 2.2–2.5](https://arxiv.org/pdf/2301.01331). Write $c(i,r)$ for an upper bound on the number of $i$-members inside any $r$-set. Start at one for $i=r$. For triples use $\lfloor r/2\rfloor$ for $r\ge4$. For four-sets use $4,6,9,11$ on five through eight points. Use 13 five-sets on seven points and 25 six-sets on eight. Else use $\lfloor r c(i,r-1)/(r-i)\rfloor$ from summing over one-point deletions. These are mathematical inputs to the calculation.

For an $r$-set $B$ and $i<r$, writing $x_A$ for membership, use
$$
 \sum_{C\subset B,\ |C|=i} x_C\le
 c(i,r-1)+\big(c(i,r)-c(i,r-1)\big)x_B . \tag{3}
$$
If $B$ is absent the union of all the contained members is proper, so they all miss a common point. Multiply (3) by $x_A$ or $1-x_A$ before averaging. For $|A\cap B|=h$ the number of terms with $|C\cap A|=t$ is $\binom ht\binom{r-h}{i-t}$. For nonroot histories use these tests with $|A|<k$ and $r\le k$. The code also uses $x_Ax_B\le x_A$, $x_A+x_B-1\le x_Ax_B$, and $x_Ax_B\le x_Ax_{A\cup B}$.

For the global profile, the inequalities $2\deg(p)+1\le m$ and $1\le m\le2^{15}$ may likewise be multiplied by a membership indicator or its complement. Inside an $a$-set $A$ conditioned present, fix a disjoint exterior and count the traces of partners by size $g_i$. Each occupied trace family contains its full trace by union with $A$. Applying the immediate-subset bound gives $(a-i)g_i\le i g_{i+1}+\binom a{i+1}g_a$. The analogous inequality applies above a fixed present member, on the complementary ground. Finally $(m-1)(m-2^{15})\le0$ uses the sum of ordered pair counts for $m^2$.

## 4. The stable order

We now specify the normalization used throughout. Write $m=2D+1$, take all columns distinct and assume stability under the column compression of the [repository rank argument, pages 2–3](https://github.com/long-mathematics/frankl-union-closed-sets/blob/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/rank-entropy/rank.tex). Assume at least five edges in every direction. The cited directional argument supplies this last hypothesis using the [fourteen-point theorem](https://github.com/long-mathematics/frankl-union-closed-sets/tree/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/fourteen). To reach this setting one can include the empty member, remove a minimal nonempty member if the resulting size is even, and compress until stable. These steps preserve strict failure and the minimum nonempty size restriction. Loss or identification of columns would contradict the fourteen-point theorem.

Call $i$ a center if some column $z$ is properly below it, meaning that every row containing $z$ contains $i$. Stability allows adding $z$ to any row containing $i$. If $z$ had two strict superiors, the ability to add $z$ would imply their columns were equal. Thus each center can be matched to a distinct leaf and no center is a leaf. A center is exactly a point with absent complement. Indeed the union of all rows missing $i$ omits precisely $i$ and the points strictly below it, by distinctness of columns. Write $x_i$ for the indicator that the complement is present, $c=15-\sum_i x_i$ for the number of centers, and $\delta_i=D-\deg(i)$.

For a center $i$ and its matched leaf $z$, every upper endpoint of an edge in direction $i$ contains $i$ and lacks $z$, since the lower endpoint lacks $i$. Consequently $\delta_z\ge\delta_i+5$. Summing over the matching, with nonnegative deficits at all other points, gives
$$
 \sum_i (1-2x_i)\,2\delta_i+10c\le 0. \tag{4}
$$
Dividing (4) by 15 gives the second row of `order_rows`. Expand $2\delta_i$ as twice the number of rows missing $i$ minus $m+1$. The product with $x_i$ only requires the root pair entries.

The remaining `order_rows` inequalities use $0\le c\le7$, also multiplied by each membership indicator and its complement. If $A$ is a member of size $a$, then every center missing from $A$ has its matched leaf missing too. Hence at most $\lfloor(15-a)/2\rfloor$ points outside $A$ are centers. This accounts for the last inequality for each $a$.

### Why the normalization and five edges are available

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

## 5. Joint counts in three states

Choose one leaf for each center and pair it with that center. These disjoint pairs need not be the whole order. The seven remaining points include any unchosen leaves. Each remaining point and each chosen leaf has its complement in the family. In this section $p=4,q=7$ are the numbers of pairs and remaining points respectively. In `system.py` only, the short variables `m,n` have these meanings.

A row has one of three states on each pair, 0 for neither, 1 for the center only and 2 for both. A union takes the coordinatewise maximum. Stability lets us change a 1 into a 2 in any present row.

Randomly permute the four pair positions and independently the seven remaining points. For a specified row $A$ let $a=(a_0,a_1,a_2,i)$ count its pair positions in each state and its $i$ unpaired points. Then
$$
 |A|=a_1+2a_2+i,\qquad S(a)=\frac{p!}{a_0!a_1!a_2!}\binom qi.
$$
Write $x_a$ for its membership probability. Its value is 1 for the bottom, top and all types of size 14. Other present candidates have size at least three. For two specified rows $A,B$ let $h_{uv}$ count pair positions in state $u$ in $A$ and state $v$ in $B$. Let $i,j$ be their respective unpaired counts, and $t$ their intersection among the unpaired points. Their joint membership probability $y$ is indexed by $(h,i,j,t)$ up to transposition and exchange of $i,j$. The types $a,b$ are obtained by row and column sums. The number of ordered pairs represented is
$$
 W=\frac{p!}{\prod_{u,v}h_{uv}!}\binom qi\binom it\binom{q-i}{j-t}.
$$
The checker substitutes $x_a$ for the diagonal and removes forced indicators. All remaining variables belong to $[0,1]$. Each quantity is an average for a fixed family under relabeling. We make no symmetry assumption on the family itself.

### Linear inequalities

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
* For every $a$ the sum of joint probabilities over pairs with first type $a$ and second row the complement of an unpaired point, including multiplicities $W$, is at least $4 S(a)x_a$ (a weaker version of equality with $7 S(a)x_a$).
* In the ordered pairs with $A\subset B$ and $|B|=|A|+1$, the changed coordinate adds either a center, a selected leaf or an unpaired point. Sum $Wy$ over each of these classes. The totals must be at least $5p,5p,5q$ respectively.

In addition, for every type $a$, sum the joint probabilities with the second member of a specified rank $b$ in 3 through 7, including the multiplicities $W$. This is at most $S(a)x_a c(b,15)$. If instead the second member must lie inside the first, the upper bound is $S(a)x_a c(b,|A|)$, used for all allowed positive $b\le |A|$. These follow by applying the local bound separately to each present first member. In the latter case the code divides both sides by $S(a)$.

### Linking the two counts

The physical intersection size of the rows represented by the table $h$ is
$$
 t+h_{11}+h_{12}+h_{21}+2h_{22}.
$$
For fixed physical sizes $a',b'$ and intersection $t'$, sum over the tables and unpaired counts of precisely this type. Counting ordered pairs gives
$$
 \sum W y=\binom{15}{a'}\binom{a'}{t'}\binom{15-a'}{b'-t'}P(a',b',t'). \tag{5}
$$
Only the orientation $a'\le b'$ is needed. Both signs of this equation are used. This is where the proof combines the two entire systems. The physical variables use the prefix 900, except that both systems share the same constant.

### What the first deletion reveals

Write $H$ for the number of centers having exactly one leaf and put $u=(1,0,p-1,q)$. The $p$ words of type $u$ omit one center and its matched leaf. Such a word is present precisely when that center has no other leaf, by the description of the maximal member missing a given point. Thus $H=p x_u$. A member of type $a$ omits $a_0$ centers. Each of these having additional leaves forces at least one distinct unpaired omission. Consequently
$$
 S(a)x_a\max(0,a_0-(q-i))\le \sum_{b=u}W y,
$$
where the sum runs over all joint types with first type $a$ and second type $u$. The right side is the number of first members times $H$. Further, each of the $p-H$ centers with additional leaves supplies a distinct unpaired leaf of deficit at least five by Section 4. This gives
$$
 q+10(p-H)+\sum_a S(a)(2i-q)x_a\le0 .
$$

There are at least $p$ members of size 13 with $a_0+a_1=1$. For each center with one leaf take the member of type $u$ missing that pair. Otherwise join the maximal row missing the center to the upper endpoint of an edge in its direction. The latter row lacks all its leaves. The union lacks exactly those leaves. Add back all but the matched leaf and one additional leaf by stability. This gives the stated type, and the members for different centers are distinct.

The child at the first deletion has size 13 precisely when a center having one leaf was deleted. Thus $15M_{(15,13)}(0,0,0)=H$. Deleting a noncenter gives size 14. For each physical rank $b$ we obtain
$$
 \sum_{|A|=b}^{\rm types} S(a)x_a a_0
 =15\sum_{b\le j<14}\binom jb M_{(15,j)}(0,b,0).
$$
Here the sum on the left is over the types $a$ of that rank. Replace $a_0$ by $15-b-a_0$ and use only $j=14$ for the noncenter equation. Each side counts the ways to choose a member and then an omitted point of the specified class. Every member avoiding that point survives in the child.

## 6. Positive squares and exact verification

Use the same [rank kernels](https://github.com/long-mathematics/frankl-union-closed-sets/tree/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/rank-entropy) separately for every positive history. For any rank weights $d_a$ and $\ell$ disjoint ordered pairs of distinct points $(p_i,q_i)$ on a $k$-point ground, square
$$
 \sum_A d_{|A|}x_A\prod_{i=1}^\ell
 (\mathbf1_{p_i\in A}-\mathbf1_{q_i\in A}).
$$
Sum over such lists and divide by $2^\ell$. The coefficient per ordered pair of sets with intersection $h$ and union size $t$ is
$$
 \sum_{i=0}^\ell(-1)^i\binom\ell i
 (h)_{\ell-i}(k-t)_{\ell-i}(a-h)_i(b-h)_i ,
$$
where the parentheses denote falling factorials. Each coordinate pair uses either the intersection and common exterior, or the two differences with negative sign. Multiply by the ordered pair multiplicity and average on the indicated event. This proves positivity for each profile. At each $k$ the code uses ranks $0$ and $s$ through $k-1$ subject to $\min(a,k-a)\ge\ell$. Even a single admissible rank contributes a valid square test.

Five additional square tests apply to the three-state counts. Group the rows respectively by physical size, number of empty pairs, number of center-only pairs, number of unpaired points present, or the pair $(a_0,\min(a_1,1))$. For arbitrary integer weights on these groups, square the sum of the weights of all present rows. Expanding this square gives exactly the ordered-pair coefficients computed by `partial` in `system.py`.

### Squares at fixed split positions

Prescribe a set of $Y$ of the $p$ positions. Consider only rows with state 1 at exactly those positions. On the $v=p-Y$ other pairs they use states 0 and 2, and so are encoded by two ordinary subsets, of $v$ and $q$ coordinates. We use no closure or degree hypothesis about these selected rows.

Choose $r$ ordered disjoint point pairs in the first ground and $s'$ in the second. Square the sum of weights of present rows times the product of the two lists of differences as above. Weights may depend on both subset sizes. Sum over lists and divide by $2^{r+s'}$. For sizes $(d,i),(e,j)$ and intersections $(z,t)$ the coefficient is the product of the two rank kernels, on grounds $v,q$ and orders $r,s'$, times
$$
 \binom vd\binom dz\binom{v-d}{e-z}\binom qi\binom it\binom{q-i}{j-t}.
$$
Average over the original relabelings. The joint type has table
$$
 \begin{pmatrix}
 v-d-e+z&0&e-z\\
 0&Y&0\\
 d-z&0&z
 \end{pmatrix}.
$$
Thus these squares use the existing joint variables directly. The positions were fixed, so there is no additional factor $\binom pY$. The function `spectral` uses every $Y$ from 0 to 4 and every admissible order in each ground. There are 36 such blocks.

## 7. Certificate and audit

The checker reconstructs 433,443 linear expressions, all nonpositive, and 7,891 blocks of squares. It sums nonnegative integer multiples of the expressions and subtracts squares with integer directions. The result must be nonpositive. Write $C$ for its constant and $E$ for the absolute sum of its negative nonconstant coefficients. All variables are in $[0,1]$, so the result is at least $C-E$. The exact positive difference in `replay.txt` gives the contradiction. The optimizer supplied candidate multipliers only. No numerical solver or tolerance is used for verification.

Extract the archive and run with Python 3.10 or later.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
~~~

The audit makes three concrete families with four chosen pairs and varying numbers of extra leaves. It checks the local membership and union inequalities, the degree and edge expressions against direct counts, every equation linking to the physical profile and the five grouping matrices against their direct outer products. It also performs the fifteen possible first deletions, checks the new omission equations, and reconstructs the square coefficients by enumerating signed matchings recursively on two binary sets. These examples have frequent points. They test the counting code and do not assert the signs of the counterexample-specific inequalities. The proof of the universal claim is the mathematical reduction followed by integer replay.

Independent review of the argument, its translation into constraints and the inherited mathematical inputs is still needed. The lower center counts remain open.
