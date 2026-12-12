# Nine blocks when every nonempty row meets at least four

Research draft for independent review · 11 December 2026 · [Eight blocks](eight-blocks.md) · [Triple multiplicities](triple-multiplicity.md) · [Checks](nine_checks.txt)

**Update.** The [general nine-block proof](nine-general.md) now includes three-block supports. It uses Sections 3–5 below for exterior traces meeting at least three blocks.

**Theorem.** Partition the union of a finite union-closed family with nonempty union into nine nonempty blocks. If every nonempty row meets at least four blocks, some block meets at least half the rows.

**Consequence.** In a strict counterexample with exactly nine distinct maximal incidence columns, some nonempty row meets exactly three of those columns. Indeed assign each point to a maximal column containing its column. A row meets a block exactly when it contains the representative of its maximal column. Supports of size one and two are impossible by the [small-support injection](eight-blocks.md#1-a-normal-form-preserving-the-support-counts).

The proof uses two counts. We group rows by which blocks are partial and by their exact contents there. The only deficits that need separate attention occur at four-block supports. For each such support we find enough classes of larger rows to cover its deficit, allowing for several supports using the same class.

## 1. Classes and their contributions

Assume the contrary. Include the empty member, adjoining it if necessary. Let $I$ be the nine block indices. The **support** of a row is the set of blocks it meets. All nine co-singleton supports $I\setminus\{i\}$ occur. Otherwise some block column is contained in another, since the union of all rows missing $i$ is a row. Merging the two gives eight deficient blocks, contrary to the [eight-block theorem](eight-blocks.md).

Use the [compression in that proof](eight-blocks.md#1-a-normal-form-preserving-the-support-counts). It preserves every support and permits filling any occupied block while leaving the others unchanged. A partial block is occupied but not full. Let $G$ denote the family of supports. A class specifies a set $P$ of partial blocks and their exact contents. Its rows are indexed by the set $T$ of full blocks. The resulting family $B$ of sets $T$ is union-closed. For each $R\in G$ disjoint from $P$ we have
$$
 T\in B\ \Longrightarrow\ T\cup R\in B, \tag{1}
$$
by adjoining a row full exactly on $R$, empty elsewhere. Thus $\bigcup B$ contains all these $R$. With $P=\varnothing$ we have $B=G$.

Give a nonempty row score $2|P|+2|T|-9$. The total score is nonpositive, by integrality of the strict half bounds after including the empty member. The only negative scores are $-1$ on rows of support size four.

A set of indices is a **transversal** if it meets every nonempty support. Temporarily remove from the count the negative rows with $|P|\ge3$ and $P$ a transversal. We keep the entire family for applications of closure. Write $D_S$ for the removed rows with support exactly $S$ and $d_S=|D_S|$. Each $S$ with $d_S>0$ is itself a transversal.

Here are lower bounds on the remaining score in each class. Put $p=|P|$ and $r=|\bigcup B|$.

* **$p=0$.** The full and nine co-singleton supports contribute $9+9\cdot7=72$. Let $q,u$ count supports of sizes four and six respectively. An absent six-set contains at most five of the four-sets. Their complements inside it are pairwise intersecting pairs, since disjoint pairs would force the missing union. Such pairs lie in a star or a triangle. Counting incidences gives $10q\le5(84-u)+15u$, so $72-q+3u>0$. This class is strictly positive.
* **$p=1$.** The full eight-set in $B$ contributes nine by (1). The only losses come from the $q$ triples in $B$. Each pair of distinct triples has a union of size four, five or six. One such union accounts for at most $6,15,10$ pairs respectively, by counting the triples on four points, disjoint complementary pairs on five, or complementary triples on six. The scores $1,3,5$ are at least one sixth of these counts. Thus the total is at least $9-q+\binom q2/6>0$.
* **$p=2$.** Some nonempty support avoids $P$. Indeed the number of rows missing both blocks exceeds the number meeting both by at least one, and the full support occurs. Hence $r\ge4$. The $q$ pairs in $B$ cost one each. Their pairwise unions are triples or four-sets, each accounting for at most three pairs of pairs. Thus the union scores contribute at least $\binom q2/3$. If $r\ge5$, the top of $B$ also contributes at least five, giving total at least three since $\binom q2/3-q\ge-2$ for integer $q$. If $r=4$, the full four-set contributes three. For $q\le2$ the score is at least one. For $q=3,4,5,6$ at least $1,2,3,4$ triples respectively occur. In fact each triple of vertices containing at least two edges occurs, and the four triples of vertices contain $2q$ edge incidences in total, at most $4+2a$ if $a$ of them contain at least two edges. Thus the score is again at least one.
* **$p=3$.** Only singleton sets $T$ have negative score. If $r<3$, (1) and the minimum support size force $P$ to be a transversal, so these losses were removed. For $r\ge3$ the top contributes at least three. If there are $q$ singleton sets they generate all $\binom q2$ pairs, giving at least $3+\binom q2-q\ge2$.
* **$p=4$.** Only $T=\varnothing$ can have negative score. If it occurs and was not removed, a disjoint nonempty support supplies a term of size at least four in $B$, by (1). In particular the score is nonnegative and is at least two if $r\ge3$.
* **$p\ge5$.** All terms are positive.

## 2. How many classes suffice at a given support?

Fix $S$ with $d_S>0$. Consider classes with $P\subseteq S$, $2\le p\le4$, having **a row with at least three full blocks outside $S$**. Count distinct classes, giving each weight one if $p=2$ and four if $p=3$ or $4$. Write $W_S$ for the sum of these weights. We claim
$$
 W_S\ge12d_S. \tag{2}
$$
Before proving this, check that the remaining class scores suffice to count $W_S/12$ for every such $S$ simultaneously.

For $p=2$ and $r\ge5$ a class is counted for at most $\binom72=21$ supports, and has score at least three. When $r=4$, put $C=\bigcup B$. There is a nonempty support avoiding $P$, and it must equal $C$ by (1) and the minimum support size. Hence $S$ meets $C$. The three exterior full blocks imply $|S\cap C|=1$. Thus there are at most $4\cdot3=12$ choices of $S$ containing $P$, and this class has score at least one. For $p=3,4$ there are at most six choices and the score is at least two, sufficient for weight four per choice divided by twelve.

Consequently (2) compensates all removed losses. The strict positivity of the $p=0$ class then contradicts the total score bound.

## 3. Concentration on one or two singleton traces

Keep $S$ fixed. Write $D=D_S$, $d=d_S$. Let $A$ consist of the rows of $D$ with any subset of their partial blocks filled, including the original rows. They have support exactly $S$. Within $A$ each block of $S$ is full or carries a partial value. Write
$$
 B_i=|\pi_{S\setminus\{i\}}A|,\qquad c_{ij}=|\pi_{\{i,j\}}A|
$$
for projection counts on the indicated blocks.

For any row its **trace support** means its support intersected with $S$. For $i\in S$, let $h_i$ count distinct partial contents of block $i$ among rows of trace support $\{i\}$. If any such row exists, **every** row of $D$ is partial at $i$, since its partial set is a transversal. Call such $i$ active.

Group all rows by their exact exterior $L$ outside $S$. In this group let $u_J(L)$ count rows with trace support $J\subseteq S$ and put $Z(L)=u_S(L)$. Abbreviate subscripts on $u$ by listing the elements of $J$. Write $Z=\sum_L Z(L)$, and omit $L$ on $u$ for totals as well. Adjoining $A$ to a single row with trace support $J$ produces at least $|\pi_{S\setminus J}A|$ rows counted by $Z(L)$, since the projected contents survive. In particular
$$
 u_i(L)>0\ \Longrightarrow\ Z(L)\ge B_i .
$$
For distinct $i,j,k$,
$$
 u_{ijk}(L)\ge u_i(L)u_j(L)u_k(L)
$$
by taking unions within the same exterior.

Since $S$ is a transversal, summing its four degree caps gives
$$
 \sum_i u_i\ge 2Z+\sum_{|J|=3}u_J.
$$
Indeed the empty row contributes nothing to the incidence count and nonempty rows have trace support of size at least one. At the empty exterior the inequality is strictly reversed, since the minimum support size is four and $D$ is nonempty. There is therefore an exterior $L$ with
$$
 \sum_i u_i(L)>2Z(L)+\sum_{|J|=3}u_J(L). \tag{3}
$$
Exactly one or two singleton counts there are positive. With three or more, the sum of the singleton counts minus the sum of their triple products is at most two. This follows by starting the positive counts at one and observing that increasing any of them cannot increase the difference. Also $Z(L)\ge1$.

If there is just one, (3) gives $h_i\ge2B_i$. If there are two, say at $i,j$, let $k,l$ complete the four indices. Fill the singleton block in each of these two rows and adjoin $A$. The resulting two collections at this exterior have sizes $B_i,B_j$, with intersection of size $c_{kl}$, since $A$ permits filling. Thus
$$
 h_i+h_j\ge2(B_i+B_j-c_{kl})-1.
$$
Both indices are active, so $B_i,B_j\ge2c_{kl}$. For example, every joint value on $k,l$ in $A$ can be realized with $j$ still partial and also with it filled. It follows that either

1. some active $i$ has $h_i\ge2B_i$, or
2. two active indices $i,j$ have $h_i\ge B_i$ and $h_j\ge B_j$.

Indeed in the second calculation if $h_j\le2B_j-1$ then $h_i\ge2B_i-2c_{kl}\ge B_i$, and interchange $i,j$.

A second consequence of the frequency caps will be useful in both cases. For any pair $j,k$ with complement $i,l$ in $S$ there is an exterior $L$ with
$$
 u_j(L)+u_k(L)+u_{jk}(L)>Z(L). \tag{4}
$$
The rows missing $i,l$ are the empty row and the three indicated types. Their number exceeds the number meeting $i,l$. The latter include the $Z$ rows and a row with co-singleton support missing $j$. At an exterior as in (4), $Z(L)\ge c_{il}$ by adjoining $A$.

Throughout the next two sections a singleton choice at $i$ means a representative row for one of the $h_i$ partial contents with trace support $\{i\}$. Fill its occupied exterior blocks. There are at least three of these, by minimum support size. Uniting such a choice with rows whose trace supports avoid $i$, also filling their exteriors, preserves the chosen value at $i$. We count the resulting **partial patterns** on $S$, specifying just the partial positions and their values. Distinct patterns with at least two partial blocks give distinct classes in $W_S$.

## 4. Two active indices with $h_i\ge B_i,\ h_j\ge B_j$

We first prove $B_i B_j\ge4d$. For each joint value $y$ on $k,l$ in $A$, let $p_y$ be its fraction among the $B_i$ projected rows and $q_y$ its fraction among the $B_j$ projected rows. The value $0$ designates both blocks full. Filling gives $p_y\le p_0$ and $q_y\le q_0$. No row of $D$ has $y=0$, since at least three blocks are partial. At fixed $y$ the two projections together determine the row. Hence
$$
 \frac{d}{B_i B_j}\le\sum_{y\ne0}p_y q_y\le\frac14.
$$
For the last step use Cauchy-Schwarz and $\sum_{y\ne0}p_y^2\le p_0(1-p_0)\le1/4$, and the same for $q$.

Now $c_{ij}\ge4$ by activity of $i,j$. By (4) with singleton and pair types on $k,l$, there must be a row with trace support nonempty and contained in $\{k,l\}$ with a partial value there. Otherwise the three counts sum to at most three at each exterior. Unite any such row with each pair of singleton choices on $i,j$, filling exterior blocks. This gives at least $h_i h_j$ classes with three or four partial blocks. Hence $W_S\ge4h_i h_j\ge16d$, as needed.

## 5. One active index with $h_i\ge2B_i$

Put $J=S\setminus\{i\}$. In rows missing $i$, look at the partial patterns on $J$, ignoring the difference between full and empty blocks. Let $H_j$ count patterns with just $j$ partial. Let $Q$ count patterns with at least two partial blocks, of which $r_{jk}$ have exactly $j,k$ partial. Unite representatives with the singleton choices at $i$, filling all occupied exterior blocks. This gives
$$
 W_S\ge h_i\Big(\sum_{j\in J}H_j+4Q\Big).
$$
We will show
$$
 2\Big(\sum_{j\in J}H_j+4Q\Big)\ \ge\ \sum_{l\in J}c_{il}-5,\qquad
 B_i\Big(\sum_{l\in J}c_{il}-5\Big)\ \ge\ 12d. \tag{5}
$$
This proves (2).

### Counting the patterns

For distinct $j,k,l$ in $J$, take an exterior in (4). There $u_{jk}(L)\le1+H_j+H_k+r_{jk}$, since a row of this trace support has both $j,k$ occupied. Also $u_j(L)\le 1+h_j$ and similarly for $k$. As $Z(L)\ge c_{il}$,
$$
 H_j+H_k+r_{jk}\ge c_{il}-2-h_j-h_k. \tag{6}
$$

Let $h=\max_{j\in J}h_j$. If $h>0$, choose an attaining $j$. Both $i,j$ are active, so $c_{ij}\ge4$. As in Section 4 there is a row with nonempty trace support contained in $\{k,l\}$ and with a partial value there. Uniting it with each singleton choice at $j$ gives $Q\ge h$. Sum (6) over the three pairs and use $\sum r_{jk}\le Q$ to obtain
$$
 2\sum H_j+8Q\ge\sum c_{il}-6-6h+7Q\ge\sum c_{il}-5 .
$$

If $h=0$, improve the loss of two in (6) to one. Indeed if $u_j(L)+u_k(L)\le1$ this is immediate. Otherwise both counts are one and both $j,k$ are active, so $Z(L)\ge B_j\ge2c_{il}\ge c_{il}+1$. This gives the same improvement, proving the first half of (5).

### Counting projections of the removed rows

Fix a partial value $v$ of block $i$ occurring in $A$. For each $l\in J$ let $x_l$ be the number of possible contents of block $l$ in $A$ with $i$ set to $v$, including the full value. Abbreviate these three positive integers by $a,b,c$.

Consider the $B_i$ projected rows on $J$, restricting each coordinate to its allowed values just counted. This restriction still permits filling any coordinate. Among these restricted rows the fraction with at least two partial blocks is at most
$$
 1-\frac{a+b+c-2}{abc}.
$$
Indeed take independent uniform values in the three alphabets. The event of at least two partial blocks is increasing in the three partial indicators. Conditional on these indicators the probability of belonging to the restricted rows is decreasing in the indicators, since filling preserves membership. Increasing and decreasing functions of independent bits have nonpositive covariance. This follows by induction, conditioning on one bit, since the conditional means retain monotonicity. Thus conditioning on membership cannot increase the probability of the event. In the full product just $1+(a-1)+(b-1)+(c-1)$ choices have fewer than two partial blocks.

For positive integers $a,b,c$,
$$
 12\left(1-\frac{a+b+c-2}{abc}\right)\le a+b+c.
$$
For $s=a+b+c\ge12$ this is immediate. Otherwise maximize $abc$ by balancing the three integers, as moving one unit from a larger to a smaller entry increases the product if their difference is at least two. For $s=3,\ldots,11$ the resulting values of $12(s-2)-(12-s)abc$ are respectively
$$
 3,\ 8,\ 8,\ 0,\ 0,\ 0,\ 3,\ 24,\ 60.
$$

Every row of $D$ has $i$ partial, and at least two other partial blocks. At the fixed $v$ such rows project injectively into the restriction just considered. Their number is at most $B_i(a+b+c)/12$. Sum over $v$. For each $l$ the sum of the $x_l$ counts exactly the joint values on $i,l$ with $i$ partial. Across the three projections there are at least five additional joint values with $i$ full. There is the fully filled value in each projection, and any one row of $D$ supplies at least two other partial coordinates which can be retained when filling $i$. This gives the second inequality of (5), finishing the proof.

## 6. Scope

The [integer checks](check_nine.py) test the class bounds, projection estimates and counting rules. Among the tests are 16,734 downsets on three alphabets and 8,733 collections of four-coordinate rows. Three union-closed examples with the four designated blocks deficient exercise both alternatives in Section 3. Each uses exact multiplicities for interchangeable partial values. Filling a block when two different values unite is allowed by construction. The remaining blocks can be abundant. [Recorded output](nine_checks.txt). They supplement the proof, which does not depend on enumeration. Run `python3 -IB check_nine.py | diff -u nine_checks.txt -` with Python 3.10 or later.

This argument on its own leaves the case with a three-block support. Such rows have score $-3$, and a singleton choice can then have just two exterior blocks. Both changes affect the class count. The [triple multiplicity theorem](triple-multiplicity.md) gives additional information for this case. This research draft and software were prepared with AI assistance and need independent review.
