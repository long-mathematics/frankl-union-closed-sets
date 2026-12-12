# Frankl's conjecture with at most nine maximal incidence columns

Research draft for independent review · 11 December 2026 · [Ongoing research](../../ongoing.md) · [Exact checks](nine_general_checks.txt)

**Theorem.** Partition the union of a finite union-closed family with nonempty union into at most nine nonempty blocks. Some block meets at least half the members.

**Consequently Frankl holds with at most nine distinct maximal incidence columns**, with no bound on the number of subordinate columns or the size of the family. A column is the set of rows containing a point. Assign each point to a maximal column containing its column, keeping a representative of each maximal column in its own block. The rows meeting the block are exactly those containing its representative.

**Inputs.** We use the [eight-block theorem](eight-blocks.md), the projection counts in the [minimum-support-four proof](nine-blocks.md), the [triple count](triple-multiplicity.md) and the [fourteen-point theorem](../../../entropy/finite/fourteen/README.md). The last input rules out fewer than six partial values in the normal form below. The new counting argument does not require a solver. Its checks do not reverify the fourteen-point theorem.

## 1. Counting by partial blocks

Suppose all blocks meet strictly fewer than half the rows. We can assume there are nine by the eight-block theorem. Include the empty member, adding it if needed, and call the number of rows $m$. Write $I$ for the nine indices. A support is the set of blocks met by a row. Let $G$ be the family of distinct supports.

As in the [eight-block proof](eight-blocks.md#1-a-normal-form-preserving-the-support-counts), all nonempty supports have size at least three. The number of rows missing two specified blocks exceeds the number meeting both by at least one. Every eight-set occurs as a support. Indeed otherwise the union of rows missing some block misses another as well, so we can merge two blocks while keeping all deficient. The full support occurs too.

Use the support-preserving compression of that proof. Any occupied block may now be filled without changing any other block. Call a block **partial** when occupied but not full. A class fixes the set $P$ of partial blocks and the precise partial values there. Its rows are indexed by the set $T$ of full blocks. Write $B$ for the family of such $T$ in this class, $p=|P|$, $C=\bigcup B$ and $r=|C|$. Then $B$ is union-closed and $C\in B$. Moreover
$$
 R\in G,\ R\cap P=\varnothing\quad\Longrightarrow\quad R\subseteq C. \tag{1}
$$
Indeed the row full exactly on $R$ and empty elsewhere may be adjoined to any row of the class.

Let $a$ be the sum, over blocks, of the number of distinct partial values in each block. There are exactly $a$ classes with $p=1$, since the other partial blocks may be filled. We have
$$
 a\ge6.
$$
Otherwise the [single missing point representation](eight-blocks.md#1-a-normal-form-preserving-the-support-counts) gives a counterexample on $9+a\le14$ points, contrary to the fourteen-point theorem. Explicitly, use one marker per block and one other point for each of its partial values. A partial block is represented by its whole block minus the point for its value. Empty and full blocks are represented as such. Uniting different partial values fills their block, an allowed operation. The map preserves the number of rows and all block supports, so every point is deficient.

Give a nonempty row score $2|P|+2|T|-9$. The total is nonpositive because each block occurs at most $(m-1)/2$ times. We will prove strict positivity. Negative scores are $-3$ on triples and $-1$ on four-sets, referring here to **supports**.

We temporarily leave two groups out of the score. All rows remain available for unions.

* On each triple support $X$ of multiplicity $t_X$ leave out its $t_X-1$ rows with at least one partial block.
* A transversal is a set of indices meeting every nonempty support. On each four-set $S$ leave out the rows with support $S$ for which $p\ge3$ and $P$ is a transversal. Call these rows $D_S$ and put $d_S=|D_S|$. If $d_S>0$, $S$ itself is a transversal.

Only negative scores were left out. We will restore them all.

## 2. How much score is available?

The **remaining score** of a class below excludes the two groups just specified.

* **$p=0$.** There is exactly one row per support. The [nine-index estimate](nine-support-score.md) gives remaining score at least $-31$.
* **$p=1$.** The top of $B$ is the whole eight-set by (1). Terms with $|T|=2$ were left out. If $q$ triples occur in $B$, the [triple-pair count](nine-blocks.md#1-classes-and-their-contributions) gives remaining score at least $9-q+\binom q2/6\ge 11/2$. The score is integral, hence at least six. Together these first two cases give at least $-31+6a\ge5$.
* **$p=2$.** A nonempty support misses $P$, since more rows miss the pair than meet both its blocks. Thus $r\ge3$. Singleton terms of $B$ were left out. As in the [pair count](nine-blocks.md#1-classes-and-their-contributions), the remaining score is at least three for $r\ge5$ and at least one for $r=4$. For $r=3$ it is at least $-2$, since the top contributes one and there are at most three pairs.
* **$p=3$.** The term $T=\varnothing$, if present, was left out. If $P$ is a transversal then every singleton term was also left out, so the remaining score is nonnegative and includes the top contribution $2r-3$ when $r\ge2$. Otherwise $r\ge3$ by (1). The $q$ singletons force all pairs on them, so the remaining score is at least $2r-3-q+\binom q2\ge2r-4$.
* **$p=4$.** The only possible loss is $T=\varnothing$. If present and still counted, $P$ is not a transversal and $r\ge3$ by (1). Hence the remaining score is nonnegative, and at least two whenever $r\ge3$.
* **$p\ge5$.** All scores are positive.

The exceptional losses at $p=2,r=3$ can be bounded in terms of triple multiplicities. All nonempty supports missing $P$ must be the same triple $X=C$, by (1). Exactly $1+t_X$ rows miss $P$, so at most $t_X$ meet both its blocks. The full and seven eight-element supports containing $P$ already account for eight such rows with no partial blocks. Thus there are at most $(t_X-8)_+$ exceptional classes for this pair, where $x_+=\max(x,0)$. At most $\binom62=15$ choices of $P$ avoid a fixed $X$. The total loss of this kind associated to $X$ is at most
$$
 30(t_X-8)_+. \tag{2}
$$

## 3. Simultaneous allocations to four-sets and triples

For each $S$ with $d_S>0$ use the weight $W_S$ from the [four-set argument](nine-blocks.md#2-how-many-classes-suffice-at-a-given-support). Count classes with $P\subseteq S$, $2\le p\le4$ and at least one row having **three or more full blocks outside $S$**. Count each such class once, with weight one if $p=2$ and four otherwise.

For each repeated triple $X$ use the number $H_X$ in the [larger product estimate](nine-triples.md). It counts distinct classes with partial blocks exactly $X$, each having a row with at least two full exterior blocks, obtained by combining one choice from each of three singleton traces.

The remaining class scores can provide **both**
$$
 \sum_{S:d_S>0} W_S/12\qquad\text{and}\qquad
 \sum_{X:t_X\ge2} H_X, \tag{3}
$$
while leaving intact the contributions from $p=0,1$ and the possible losses (2). To verify this, consider one class at a time.

* With $p=2$, a class counted in $W_S$ has $r\ge4$. Indeed a nonempty support avoiding $P$ is contained in $C$ and meets the transversal $S$, so $C$ meets $S$ in addition to containing at least three exterior blocks. If $r=4$, then $|S\cap C|=1$, giving at most $4\cdot3=12$ such $S$. If $r\ge5$, there are at most $\binom72=21$. The required scores are thus at most one and $21/12$, respectively.
* With $p=3$ there are at most six choices of $S$, so at most two units are needed for the four-sets. If $P$ is a transversal and $r\ge3$, the top gives at least three, leaving one unit for the triple. If $P$ is a transversal and $r=2$, no four-set uses the class and the top gives one. If $P$ is not a transversal and $r=3$, a nonempty support avoiding $P$ lies inside $C$ and must meet $S$, so again no four-set uses the class. For $r\ge4$ the score is at least four. No class with $r<2$ is needed for either purpose. The partial set identifies the only possible $X$ and the $H_X$ classes are distinct.
* With $p=4$ only $S=P$ is possible, and a counted class has $r\ge3$, more than sufficient.

## 4. Which four-sets still need a contribution?

Fix $S$ with $d_S>0$. Group rows by their exact exterior $L$ outside $S$. Let $u_J(L)$ be the number with support meeting $S$ in exactly $J$, using $u_i(L)$ for a singleton and $Z(L)$ for $u_S(L)$. Define
$$
 E(L)=\sum_{i\in S}u_i(L)-\sum_{J\subset S,\ |J|=3}u_J(L)-2Z(L).
$$
Since $S$ is a transversal, summing the four degree caps gives $\sum_L E(L)\ge0$. At the empty exterior $E(\varnothing)\le-2d_S$, since singleton supports cannot occur. Call an exterior long if it meets at least three blocks.

**If some long exterior has $E(L)>0$, then $W_S\ge12d_S$.** Here are the details of the reduction to [Sections 3–5 of the four-set argument](nine-blocks.md#3-concentration-on-one-or-two-singleton-traces). They matter because the present family can contain triples.

Take $A$ to consist of $D_S$ and all rows obtained from these by filling partial blocks. Write $B_i$ for its projection count on $S\setminus\{i\}$ and $c_{ij}$ for that on $i,j$. Call $i$ active if some row meets $S$ exactly in $i$. Every row of $D_S$ is then partial at $i$, by transversality of its partial set.

At the specified exterior exactly one or two singleton counts are positive. Indeed three positive counts force at least their product in the corresponding triple count at the same exterior. With at least three positive singleton counts, their sum minus all triple products is at most two, whereas $Z(L)\ge1$. Write $g_i$ for the number of distinct partial contents at $i$ among singleton rows at **this exterior only**.

* If just one singleton count is positive, $Z(L)\ge B_i$ by adjoining $A$, so $g_i\ge2B_i$.
* With two at $i,j$, filling their singleton blocks before adjoining $A$ gives $Z(L)\ge B_i+B_j-c_{kl}$, where $k,l$ complete $S$. Both projection counts are at least $2c_{kl}$ by activity. Hence $g_i+g_j\ge2(B_i+B_j-c_{kl})-1$. Either one satisfies $g_i\ge2B_i$ after relabelling, or both satisfy $g_i\ge B_i,\ g_j\ge B_j$.

The second alternative gives at least $4g_i g_j\ge16d_S$ weight by [the two-index count](nine-blocks.md). In the first alternative, the [one-index count](nine-blocks.md) gives
$$
 W_S\ge g_i\Big(\sum H_j+4Q\Big)\ge12d_S .
$$
Here $H_j$ and $Q$ are counts of partial patterns on $S\setminus\{i\}$ among **all** rows missing $i$, with one or at least two partial positions respectively. In both alternatives the initial singleton choices come from the long exterior, so every product used has at least three exterior blocks that can be filled. All auxiliary rows in the pattern counts may come from arbitrary exteriors. The auxiliary pair inequality (4) of that proof uses just the degree caps, transversality of $S$ and the co-singletons. The projection estimates use only $D_S$ and filling. Thus the requirement of four occupied blocks in the earlier proof is replaced here by the long exterior for the initial choices.

**If there is no such long exterior**, we use the repeated triples. A positive $E(L)$ requires at least one singleton count, so $L$ meets at least two exterior blocks by minimum support size. It therefore meets exactly two, say the pair $K$. Each singleton row there has a triple support $K\cup\{i\}$.

Every active $i$ has $B_i\ge4$, since a row of $D_S$ has at least two partial blocks besides $i$, both independently fillable. With just one positive singleton count, $2Z(L)\ge8$. With two, the same projection bound as above gives
$$
 2Z(L)\ge 2(B_i+B_j-c_{kl})\ge \tfrac32(B_i+B_j)\ge12.
$$
Thus at either type of positive exterior
$$
 E(L)\le\sum_{i\in S}(u_i(L)-6)_+.
$$
Sum over exteriors on a fixed pair $K$. The singleton counts for $i$ sum to $t_{K\cup\{i\}}$, using zero for an absent support. The sum of their positive parts after subtracting six is at most $(t_{K\cup\{i\}}-6)_+$. Since the empty exterior contributes at most $-2d_S$,
$$
 2d_S\le\sum_{X:\ |X|=3,\ |X\cap S|=1}(t_X-6)_+ .
$$
There are at most $3\binom63=60$ four-sets meeting any given triple in just one index. Over all the four-sets in this second case the required contribution is therefore at most
$$
 \sum_{X:t_X\ge2}30(t_X-6)_+. \tag{4}
$$

## 5. Finishing the proof

The four-sets with a positive long exterior have their losses covered by the first sum in (3). For each repeated triple $X$, the second sum in (3) provides at least
$$
 H_X\ \ge\ 3(t_X-1)+30(t_X-6)_++30(t_X-8)_+
$$
by the [larger product estimate](nine-triples.md). The three terms restore the omitted rows on that triple, cover (4), and cover (2), respectively. This leaves the strictly positive score from the first two classes of Section 2, contradicting the degree caps. The theorem follows.

## 6. Verification and scope

The [integer checks](check_nine_general.py) test the support bounds, the local inequalities for repeated triples, the two exterior cases and class allocations. [Recorded output](nine_general_checks.txt). The short-exterior examples use exact multiplicities for interchangeable partial values, as in the [minimum-support-four checks](nine-blocks.md#6-scope). They have four designated deficient blocks and other abundant blocks. The tests supplement the proofs. The [minimum-support-four checks](check_nine.py) test the projection and pattern arguments reused in Section 4. Run the following from this directory.

~~~sh
python3 -IB check_eight.py | diff -u eight_checks.txt -
python3 -IB check_multiplicity.py | diff -u multiplicity_checks.txt -
python3 -IB check_nine.py | diff -u nine_checks.txt -
python3 -IB check_nine_general.py | diff -u nine_general_checks.txt -
~~~

The proof places no bound on the number of subordinate columns. It does not settle ten maximal columns or the unrestricted conjecture. At ten, a row of support five has zero score and several of the class estimates change. These drafts and the software were prepared with AI assistance and require independent review.
