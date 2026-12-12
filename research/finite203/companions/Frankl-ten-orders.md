# Ten possible column orders on fifteen points

Research draft for independent review · 12 December 2026

**Proposed result.** Normalize a strict counterexample on fifteen points as in Section 4. Each center has at most **two** leaves. This new exclusion of a center with exactly three leaves uses a single certificate across all sizes. It allows arbitrary additional stars and requires no numerical lower bound on the number of members.

To obtain the count, combine the new certificate with the [exterior trace proof](stars.md), which excludes four or more leaves, and the [four-certificate reduction](Frankl-four-certificates.md), which gives at most three centers and minimum nonempty size three or four. On each component of the column order there is an isolated point or one center above its leaves. Order types are therefore uniquely specified by the numbers $a,b$ of centers with one or two leaves. The remaining $15-2a-3b$ points are isolated. We have $a+b\le3$, giving the following complete list of candidates.

| Centers | Leaf multiplicities, up to permutation | Number of orders |
|---|---|---:|
| 0 | Empty list | 1 |
| 1 | 1 or 2 | 2 |
| 2 | 11, 12, 22 | 3 |
| 3 | 111, 112, 122, 222 | 4 |

This is exactly ten candidate order types. No assertion of realizability is intended. Each order may have many possible generators, minimum sizes, numbers of members and triple configurations. The count alone gives no bound on the number of searches needed to finish the proof. In particular one should keep triples and four-sets together in tests at a fixed order.

Assume there is a center with exactly three leaves. The proof below treats the center, its three leaves and the eleven exterior points as three classes. It links their pair counts to an ordinary deletion calculation, including the first deletion of this specific center. Write $s=3$ for the lower bound on each nonempty rank. Singletons or pairs give a frequent point by adjoining them to members avoiding their points.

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

## 5. Tracking all three leaves together

Let $c=(1,3,11)$, and let $a=(a_0,a_1,a_2)$ count the center, leaves and exterior points in a specified row $A$. Write $|a|$ for the sum of its coordinates. Only the empty row and types of size at least three are allowed, and $a_1>0$ implies $a_0=1$. Randomly relabel within the three classes. Write $X(a)$ for the membership probability. It equals one at the empty row, the top, every complement of a leaf, the eleven-point exterior and that exterior with the center. Indeed the exterior is the maximal row missing the center since it has exactly three leaves. Joining this row to any upper endpoint of a center edge gives the exterior with the center.

For a pair with types $a,b$ let $h$ be the type of the intersection. Its joint probability $Y(a,b,h)$ is invariant under interchanging the first two arguments. Diagonals and forced rows are substituted. The multiplicities for the first row and the second given the first are
$$
 C(a)=\prod_i\binom{c_i}{a_i},\qquad
 W(a,b,h)=\prod_i\binom{a_i}{h_i}\binom{c_i-a_i}{b_i-h_i}.
$$
Apply the following tests before averaging.

* Joint membership is at most either single membership and at least their sum minus one. Replacing the second member by the union cannot decrease joint probability. The new type is $a+b-h$ and the intersection becomes $a$.
* If the second row contains the center, adding a missing leaf cannot decrease joint probability by stability. Increment $b_1$ and also increment $h_1$ if the chosen leaf belongs to the first row. The tests use both choices whenever available.
* For each of classes 0 and 2 take the points in $A$ and outside $A$ separately. If a group has $v$ points, of which $u$ are in the second row, sum the frequency inequality of Section 4 times the first membership indicator. This gives $vX(a)+\sum_{b,h} W(a,b,h)(2u-v)Y(a,b,h)\le0$. Here $u=h_i$ inside, $u=b_i-h_i$ outside.
* Conditional on the first member, count second members contained in it by rank. Thus for fixed positive rank $r\le|a|$ the sum of $W Y$ over $|b|=r,h=b$ is at most $c(r,|a|)X(a)$ in the notation of Section 3. Apply the global rank caps from 3 to 8 as well.
* In each class $i$, count edges by summing $C W Y$ over $a=h$ with $b-a$ the unit vector in direction $i$. The result is at least $5c_i$.

For physical ranks $i,j$ and intersection size $t$ impose
$$
 \sum_{|a|=i,|b|=j,|h|=t} C(a) W(a,b,h) Y(a,b,h)
 = \binom{15}i\binom it\binom{15-i}{j-t}P(i,j,t).
$$
Both sides count exactly the same ordered pairs. For all permitted ranks on eleven points also impose
$$
 Y((0,0,i),(0,0,j),(0,0,t))\le15 M_{(15,11)}(i,j,t).
$$
Deleting the chosen center occurs with probability $1/15$ and gives exactly the exterior. Its contribution appears on the right. Other deletions reaching eleven points can only increase that side.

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

For the three classes take the product of these difference tests on independent lists of point pairs within the respective classes. Use arbitrary weights on the type $a$, setting weights for forced types except the empty type to zero. Expanding the square and averaging gives the product of the three kernels above times $C(a)W(a,b,h)Y(a,b,h)$. In the one-point class only order zero is possible. These are the first twelve blocks in the checker.

## 7. Replay

Extract the archive. Use Python 3.10 or later with assertions enabled.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
~~~

The checker reconstructs 274,459 linear rows and 7,862 square blocks. It sums nonnegative integer multiples of the nonpositive linear expressions and subtracts squares in integer directions. The resulting constant minus the absolute sum of all negative nonconstant coefficients is **9999999940671842673087641869837743887181**. This is positive. Since every variable lies between zero and one, the resulting expression is strictly positive, giving the contradiction. MOSEK supplied candidate weights only.

The separate audit computes explicit rows and pairs in three generated union-closed examples, with zero, one and two other centers. It checks the frequency and directional expressions by counting, the physical identities, first deletion, matrix symmetry and the order-zero outer products. The examples have frequent points and test the implementation only. Review of the mathematics, external inputs and their translation into the program remains necessary.
