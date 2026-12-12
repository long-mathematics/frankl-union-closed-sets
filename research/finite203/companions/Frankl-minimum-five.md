# Excluding minimum nonempty size five on fifteen points

Research draft for independent review · 12 December 2026

**Proposed theorem.** A finite union-closed family of distinct sets on fifteen points with full union and every nonempty member of size at least five has a point in at least half its members. Equivalently, a strict counterexample on fifteen points must contain a triple or a four-set. Indeed a singleton or pair is impossible by adjoining that set to the members missing it.

This is a computer-assisted proof conditional on the stated mathematical inputs. It uses the fourteen-point theorem and local Frankl-completeness results. It uses no earlier numerical lower bound on family size, no 123-member cap for rank five and no marked-output corrections. Each certificate works over the full range of family sizes.

The first certificate forces at least four centers in the compressed column order. The other four each treat one possible number of centers, 4 through 7. Each center is matched to just one leaf, regardless of its other leaves. Collapsing the matched pairs gives a smaller union-closed family. Its pair counts must fit inside the original pair counts, and the rows lost in the collapse are counted separately. This gives a contradiction for each number of centers.

Suppose a strict counterexample exists. Include the empty set and use the normalization in Section 4. Write $m$ for the resulting number of members, $s=5$, and $\mathcal F$ for the normalized family. Throughout, $1\le m\le2^{15}$.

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

## 4. Comparable columns at minimum five

The first objective (`stable`) is the number of 14-sets. We now specify the normalization used throughout. Write $m=2D+1$, take all columns distinct and assume stability under the column compression of the [repository rank argument, pages 2–3](https://github.com/long-mathematics/frankl-union-closed-sets/blob/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/rank-entropy/rank.tex). Assume at least five edges in every direction. The cited directional argument supplies this last hypothesis using the [fourteen-point theorem](https://github.com/long-mathematics/frankl-union-closed-sets/tree/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/fourteen). To reach this setting one can include the empty member, remove a minimal nonempty member if the resulting size is even, and compress until stable. These steps preserve strict failure and the minimum nonempty size restriction. Loss or identification of columns would contradict the fourteen-point theorem.

Call $i$ a center if some column $z$ is properly below it, meaning that every row containing $z$ contains $i$. Stability allows adding $z$ to any row containing $i$. If $z$ had two strict superiors, the ability to add $z$ would imply their columns were equal. Thus each center can be matched to a distinct leaf and no center is a leaf. A center is exactly a point with absent complement. Indeed the union of all rows missing $i$ omits precisely $i$ and the points strictly below it, by distinctness of columns. Write $x_i$ for the indicator that the complement is present, $c=15-\sum_i x_i$ for the number of centers, and $\delta_i=D-\deg(i)$.

For a center $i$ and its matched leaf $z$, every upper endpoint of an edge in direction $i$ contains $i$ and lacks $z$, since the lower endpoint lacks $i$. Consequently $\delta_z\ge\delta_i+5$. Summing over the matching, with nonnegative deficits at all other points, gives
$$
 \sum_i (1-2x_i)\,2\delta_i+10c\le 0. \tag{4}
$$
Dividing (4) by 15 gives the second row of `order_rows`. Expand $2\delta_i$ as twice the number of rows missing $i$ minus $m+1$. The product with $x_i$ only requires the root pair entries.

The remaining rows use $0\le c\le7$, also multiplied by each membership indicator and its complement. If $A$ is a member of size $a$, then every center missing from $A$ has its matched leaf missing too. Hence at most $\lfloor(15-a)/2\rfloor$ points outside $A$ are centers. This accounts for the last inequality for each $a$.

The certificate gives at most **11** members of size fourteen, hence **at least four disjoint comparable pairs**. This restriction on the normalized family does not assert the same order before compression.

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

## 5. The projection for a fixed number of centers

In this section let $p$ be the number of centers and $q=15-2p$. In `system.py` the short variables `m,n` denote $p,q$ locally. Choose one leaf of each center, once and for all. There are $p$ disjoint two-point blocks and $q$ remaining singletons. An unchosen leaf is a singleton. The argument permits every distribution of additional leaves.

For each row retain its centers and its singletons. Replace each retained center by its entire block. Stability makes the result a member, since the missing chosen leaves may be added one by one. Thus the projected family $G$ on $p+q$ coordinates is precisely the family of rows that are unions of blocks, read on the smaller ground. It is union-closed. It contains the empty set, the top and all complements of singleton blocks. Indeed every singleton is a noncenter and hence has a present complement. We never require that the complement of a two-point block be present.

A projected set of type $a=(a_0,a_1)$ has $a_0$ two-point blocks and $a_1$ singletons. Define
$$
 w(a)=2a_0+a_1,\qquad C(a)=\binom p{a_0}\binom q{a_1}.
$$
Only type zero and types of weight at least five occur. Set $c_0=p,c_1=q$. Independently relabel the two coordinate classes uniformly. Write $X(a)$ for the membership probability, $Y(a,b,h)$ for a pair probability with intersection type $h$, and
$$
 L(a,b,h)=\prod_{i=0}^1\binom{a_i}{h_i}\binom{c_i-a_i}{b_i-h_i}.
$$
Thus $C(a)L(a,b,h)Y(a,b,h)$ counts ordered pairs. Forced memberships and diagonals are identified. The linear rows include the single, pair and union inequalities of Section 3. In a fixed $b$-set, the number of present subsets obtained by removing one coordinate of class $i$ is at most $1+(b_i-1)x_b$ when $b_i>0$. Two distinct such subsets force their union. Multiply by a fixed membership indicator and by its complement. Among the deletions, $h_i$ decrease intersection with the fixed set and $b_i-h_i$ preserve it.

### Counting the other rows

A row projecting to a specified type-$a$ set can omit exactly $r$ of its selected leaves. For a prescribed choice of these $r$ omissions let $Z(a,r)$ be its membership probability. Write
$$
 H(a,r)=C(a)\binom{a_0}r Z(a,r),\qquad Z(a,0)=X(a).
$$
Keep only $0\le r\le a_0$ with physical size $w(a)-r$ at least five, together with the empty row. Stability gives $Z(a,r)\le Z(a,r-1)$ for $r>0$. At the top type, $Z((p,q),1)=1$ since a chosen leaf is a noncenter. Every physical row is counted exactly once. Let $B=\sum_{a,r>0}H(a,r)$ be the number of rows with at least one incomplete pair, summing over all $a$ and positive $r$.

Strict frequency bounds give $\sum_{a,r}(2a_i-c_i)H(a,r)+c_i\le0$ for each class, using the centers as representatives of the two-point blocks. The local physical rank caps of Section 3 also apply. For any projected coordinate $u$, the original point it represents occurs at least $\deg_G(u)$ times. Thus
$$
 2\deg_G(u)+1-|G|\le B.
$$
This still holds with the left side multiplied by a projected membership indicator, since $B\ge0$. Sum over points inside or outside a fixed type-$a$ set in one class. A type-$b$ partner contributes $h_i$ inside and $b_i-h_i$ outside. This proves the frequency rows for $G$ without assuming $G$ is a counterexample.

### Linking to the physical family

For every physical size $i$, sum over $(a,r)$ with $w(a)-r=i$. In the equations below skip an identity if its right side has an impossible intersection.
$$
\begin{aligned}
 \sum H(a,r)&=\binom{15}i P(0,i,0),\\
 \sum(i-a_0)H(a,r)&=i\binom{15}i P(i,14,i-1),\\
 \sum(15-p-i+a_0)H(a,r)&=(15-i)\binom{15}i P(i,14,i).
\end{aligned}
$$
A present 14-set omits exactly one noncenter. For any fixed row of size $i$, the number of noncenters inside it is $i-a_0$ and the number outside is $15-p-i+a_0$. Counting its 14-set partners proves both identities.

Finally for fixed physical ranks $i,j$ and intersection $t$,
$$
 \sum_{w(a)=i,\ w(b)=j,\ w(h)=t}
 C(a)L(a,b,h)Y(a,b,h)
 \le \binom{15}i\binom it\binom{15-i}{j-t}P(i,j,t).
$$
Every pair of unions of blocks expands to a distinct pair of physical members of the indicated type. This inequality couples the geometry of the smaller ground to the original deletion calculation. No positive rank is distinguished as a chosen generator.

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

For the projected family the same construction applies twice. Choose disjoint point pairs within the first class and separately within the second class. Multiply the two products of differences before squaring. Thus the coefficient is the product of the two displayed kernels, using the respective class sizes, subset sizes and intersections. Multiply by $C(a)L(a,b,h)$ from Section 5. Any restriction of rank weights is valid. The code omits forced types other than the empty type and uses only types admitting the required number of differences in each class.

## 7. Integer certificates and reproduction

Every linear constraint has the form $r\le0$. A certificate supplies nonnegative integer multiples of these expressions and integer directions whose squares are subtracted. Their sum $S$ satisfies $S\le0$. Write $C$ for its constant coefficient and $E$ for the sum of the absolute values of its negative nonconstant coefficients. All variables are in $[0,1]$, so $S\ge C-E$.

* In `check.py` the initial bound uses $S-L^2T$ for $T$ the number of 14-sets. Applying the same coefficient bound gives $T\le(E-C)/L^2$, which rounds down to 11. The checker reconstructs the sorted distinct rows.
* In `verify.py` each of the four cases gives $C-E>0$, an impossibility. Here the linear rows are kept in generation order. No objective estimate, floating-point tolerance or assumption on solver status enters the test.

The cases use 77,046, 72,233, 66,316 and 62,003 generated linear rows respectively. These are constraints within four systems. There is no separate search over histories, row counts or leaf assignments. MOSEK supplied trial multipliers in development. Only integer coefficients and elementary Python arithmetic are required to replay the five retained certificates.

Extract the archive and run the following in its directory with Python 3.10 or later.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
~~~

The first program checks all five certificates. The second checks the deletion identities on a generated union-closed family. It then tests the new projection identities, local closure inequalities, and links to physical counts on eight generated families, with one matched leaf per center and with an additional leaf at one center. It computes actual unions and counts pairs using rational arithmetic. The examples have frequent points. They test the structural identities and do not test the counterexample hypothesis. The calculations are recorded in `replay.txt`.

These AI-assisted results require independent mathematical review, including the reduction to stable columns, external inputs and translation to constraints. The cases with a triple or a four-set remain open.
