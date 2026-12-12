# Frankl's conjecture with at most eight maximal incidence columns

Research draft for independent review · 11 December 2026 · [Counting checks](eight_checks.txt) · [Ongoing research](../../ongoing.md)

**Theorem.** Let $F$ be a finite union-closed family with nonempty union. Partition its union into at most eight nonempty blocks. Then some block meets at least half the members.

**In particular**, if there are at most eight distinct inclusion-maximal incidence columns, some point occurs in at least half the members. There is no bound on the number of other columns or the number of members. Here the column of $x$ is the set of members containing $x$. Assign each point to a maximal column containing its column, keeping one representative of each maximal column in its own block. A row meets the block exactly when it contains its representative.

Conversely the maximal-column statement implies the block statement. Adjoin a marker per block recording whether a row meets it. This preserves unions and row counts. Each original column is contained in a marker column, so there are at most eight maximal columns. See also the [rank bound for arbitrary numbers of blocks](support-rank.md).

**Context.** [Asaka-Astronage's seven-parent result](https://github.com/Asaka-Astronage/frankl-union-closed/blob/main/MINIMAL-PARENTS-7.md) reports a Lean proof for at most seven inclusion-minimal parents. In a counterexample the parent of a point is the union of the members omitting it. Ordering these parents by inclusion reverses the inclusion order of the distinct incidence columns, since the members omitting a point are exactly those contained in its parent. We give a self-contained counting proof through eight, without using that verification or a lower bound on counterexample size.

## 1. A normal form preserving the support counts

Suppose every block is met by strictly fewer than half the members. Include the empty row, adding it if necessary. Write $m$ for the resulting number of members. The **support** of a row is the set of blocks it meets. The supports form a union-closed family.

We can merge any block whose incidence column is contained in that of another block into that other block. The merged block has the latter column and still meets strictly fewer than half the members. After all such merges write $b\le8$ for the block count and $I$ for the index set. For every $i\in I$ the union of the rows missing $i$ has support $I\setminus\{i\}$, since every other block occurs in some such row. The full support also occurs.

Let $D_i$ count rows meeting $i$. For distinct $i,j$, let $N_{00},N_{11}$ count rows missing both and meeting both respectively. Then
$$
 N_{00}-N_{11}=m-D_i-D_j\ge1. \tag{1}
$$
No support of size two occurs, since adjoining a fixed row on those two blocks injects the rows missing both into rows meeting both. The analogous injection excludes a singleton support. In both cases the exterior recovers the input.

If $b\le6$ there are at least $3(m-1)$ incidences on the nonempty rows, whereas $\sum_i D_i\le b(m-1)/2$. For $b=6$ the full row makes the lower bound strict. Hence assume $b=7$ or $8$.

We now arrange that **every occupied block of a row can be filled completely**, keeping all its other blocks unchanged. Here and below this means that the resulting row also belongs to the family. Use the following version of [column compression](../../../entropy/finite/rank-entropy/rank.tex). Keep the extra block markers described above. For a point $x$ of an occupied block, promote a row $X$ missing $x$ to $X\cup\{x\}$ if this latter row was absent. Perform the step for one point simultaneously on all eligible rows.

This is injective and preserves every support. To verify closure, let $W$ be the union of two original rows. If $x\in W$ the union is unchanged and stays present. Otherwise if either row is promoted, the new union is $W\cup\{x\}$, present after the step since $W$ meets the block. If neither is promoted, $W$ cannot be promoted either. Indeed if it meets the block, one of the two rows met it and already had its upper partner. Joining that partner with the other row gives $W\cup\{x\}$ in the original family. Iterate until stable, which terminates since every change increases the total number of point incidences on a finite ground. At stability, adding any missing point of an occupied block gives a row already in the family. Repeat such additions to fill the block.

A block is **partial** in a row if it is occupied and not full. Partition the rows according to the set $P$ of partial blocks and their exact contents $v$ there. Write
$$
 B(P,v)=\{T\subseteq I\setminus P:
  \text{a row has those partial blocks and contents, and full blocks exactly }T\}.
$$
Use only nonempty classes. Each $T$ represents exactly one row in its class. Put $G=B(\varnothing,\varnothing)$. By filling, $G$ is the whole family of supports, with each support counted once.

Each $B=B(P,v)$ is union-closed, since the partial contents agree within a class. Moreover
$$
 T\in B,\quad R\in G,\quad R\cap P=\varnothing
 \quad\Longrightarrow\quad T\cup R\in B. \tag{2}
$$
This follows by adjoining the row with full blocks $R$. In particular $\bigcup B$ contains every such $R$.

**Optional simplification for any number of blocks.** All partial contents within a block may be represented by sets missing a single point. Take a new block with a marker and one point for each distinct partial value. Represent an empty or full block as such, and each partial value by the full new block minus its own point. The map on rows is injective. The union of two represented rows is the representation of their original union after completely filling any block where the two partial contents differed. These fillings are allowed. Thus the new family is union-closed and still has the same support counts. In particular any counterexample with $b$ maximal incidence columns would yield one with the same support counts after normalization and nonempty height at most $2b-2$. Along a strict chain the sum of the block ranks $0,1,2$ for empty, partial, full increases strictly from at least three to at most $2b$. This change of representation is optional for the proof below.

## 2. Extra rows forced by a transversal triple

Call a three-element support $S$ a **transversal** if it meets every nonempty support. Write $m_S$ for the number of rows of support exactly $S$.

**Lemma.** For each transversal triple $S$, at least $m_S^2$ rows have partial blocks exactly $S$ and at least two full blocks outside $S$. The conclusion holds for any number of blocks under the same normal form, minimum nonempty support size three, co-singleton supports and strict frequency bounds.

Fix $i\in S$ and write $\{j,k\}=S\setminus\{i\}$. Let $A_i$ be the rows whose support meets $S$ exactly in $i$, and let $Z$ count rows meeting all three. The rows missing $j,k$ are exactly the empty row and $A_i$. Those meeting both include the $Z$ rows and at least one more, by the support $I\setminus\{i\}$. By (1),
$$
 |A_i|\ge Z+1.
$$
Let $e_i$ count the distinct traces of $A_i$ outside the blocks of $S$, let $a_i$ count the distinct **partial** contents in block $i$ among $A_i$, and let $b_{jk}$ count the distinct joint traces on blocks $j,k$ among the $m_S$ rows. Then
$$
 (1+a_i)e_i\ \ge\ |A_i|\ >\ Z\ \ge\ b_{jk} e_i.
$$
For the last inequality join a representative of each exterior trace to a representative of each joint trace. Both traces are recovered in the union. Thus $a_i\ge b_{jk}$ by integrality.

Choose a row of $A_i$ for each of its partial contents in block $i$, filling all its occupied exterior blocks. Each choice has at least two such blocks by the minimum support size. Unite one choice for each of the three indices. All three partial contents survive and the exterior has only full or empty blocks. This gives at least
$$
 \prod_{i\in S}a_i\ \ge\ b_{12}b_{13}b_{23}\ \ge\ m_S^2 \tag{3}
$$
distinct rows, numbering the triple locally. The last inequality is the three-projection count. For a uniform row of support $S$, the sum of the three pair entropies is at least twice its entropy by the chain rule and conditioning on fewer preceding blocks. Each pair entropy is at most the log of its projection size.

The rows supplied by (3) for different $S$ are disjoint collections because the partial blocks identify $S$. This is why it matters to fill the exterior.

**Extension.** The [multiplicity theorem](triple-multiplicity.md) proves the same square count for **every repeated triple support**, even with disjoint rows, for any number of blocks.

## 3. Counting the surplus

Give each nonempty row of support $R$ score $|R|-b/2$. The total must be nonpositive, since $\sum_i D_i\le b(m-1)/2$. We prove it is positive. Only the rows on triples have negative score, of magnitude at most one.

For each transversal triple $S$, set aside **all** rows of support $S$ together with the rows supplied by (3). The latter have score at least one, so each group has nonnegative total. This sets aside negative scores in various classes, but removes positive scores only in classes with partial set $P=S$ a transversal triple. In these classes the only possible negative scores have already been set aside.

We check the remaining classes. Put $p=|P|$. The original class score, excluding the empty row, sums $|T|-(b/2-p)$ over $T\in B(P,v)$.

### No partial block

On seven blocks the full support and the seven co-singletons contribute $7/2+7(5/2)=21$, more than the loss of at most $\binom73/2$ on triples.

On eight blocks the full support and eight co-singletons contribute $4+8\cdot3=28$. Let $q$ count triples in $G$ and $u$ count five-sets in $G$. An absent five-set contains at most four of these triples. Indeed their complements within it must be pairwise intersecting pairs, or two triples would unite to the missing set. An intersecting family of pairs is contained in a star or a triangle. Counting incidences of triples with five-sets gives
$$
 10q\le4(56-u)+10u .
$$
Thus $28-q+u>0$, using $q<28$ directly and the displayed inequality otherwise. This proves **strict** positivity of the class before setting aside any negative scores.

### One partial block

Here $P=\{i\}$. The family $B$ contains the whole $(b-1)$-set by (2) and the co-singleton support missing $i$. It has minimum set size at least two. Regard its $q$ pairs as edges of a simple graph. Only these pairs can contribute negatively.

For $b=7$ the score is $|T|-5/2$. The full six-set pays for seven pairs. If $q\ge8$, a vertex of degree at least four forces at least four distinct four-sets by taking unions of three incident edges. At maximum degree at most three, at most $2q$ pairs of edges intersect, since
$\sum_x\binom{\deg(x)}2\le\sum_x\deg(x)=2q$.
Each four-set is the union of at most three disjoint edge pairs. Hence at least $q(q-5)/6\ge4$ four-sets occur in this case too. The full set and four four-sets pay for all $q\le15$ pairs.

For $b=8$ the score is $|T|-3$. We show that a negative class can occur only when the edges form a complete graph on four vertices $K$, and the only sets of size at least four are $K$ and the full seven-set.

* A vertex of degree at least five forces at least ten four-sets, five five-sets and one six-set by taking unions of edges at it. These alone contribute $10+10+3>21$.
* At maximum degree four a star with four leaves forces four four-sets and one five-set. Together with the full set these pay for ten pairs. For $q\ge11$ there are at most $3q$ intersecting edge pairs, so at least $q(q-7)/6\ge q-4$ distinct four-sets. The full seven-set pays the other four.
* At maximum degree at most three suppose at least five vertices are incident with edges. Taking successive unions of edges until reaching at least five vertices gives a five- or six-set. This and the full set pay for six pairs. For $q\ge7$ we also have at least $q(q-5)/6\ge q-6$ four-sets by the disjoint edge count.
* With at most four incident vertices, $q\le6$. If $q\ge5$ the union of the edges is a four-set. This and the full set pay for five pairs. A negative score therefore requires all six pairs on these four vertices and no further set of size at least four.

In the exceptional case, take any nonempty support $R$ missing $i$. It has size at least three. If it is not contained in $K$, adjoining it to each edge in $K$ by (2) forces the following. Size three is impossible since some edge adds at least one point and would give a four- or five-set different from $K$. For size at least four, every such union must be the full seven-set. The intersection of the edges is empty, so $R$ must already be the full seven-set. Thus every $R$ meets every pair in $K$, since even a three-subset of $K$ does. Each negative row in the class has support $\{i\}$ plus such a pair, a transversal triple. All have been set aside.

### Two partial blocks

The minimum size in $B$ is one. Let $q$ count its singletons and $r=|\bigcup B|$. For $b=8$ the score is $|T|-2$. If $r\ge4$ there is no deficit. For $q\le2$ the union pays for the singletons. For $q=3$ its contribution is supplemented by that of the distinct three-set formed from the singletons. For $q\ge4$ all $\binom q3\ge q$ three-sets on their vertices occur.

For $b=7$ the score is $|T|-3/2$. Already $r\ge3$ suffices. For $q\le2$ use the union, and for $q\ge3$ use the $\binom q2\ge q$ pairs formed by the singletons.

Thus a negative class requires $r\le3$. By (2) every nonempty support avoiding $P$ is contained in $\bigcup B$ and has size at least three. If one exists it equals $\bigcup B$. Consequently $P$ together with any singleton in $B$ is a transversal triple. Again every negative row of a negative class has been set aside.

### Three or more partial blocks

With three partial blocks, the only possible negative term is $T=\varnothing$. If $P$ is a transversal triple the negative row has been set aside. Otherwise, when that row exists, a disjoint nonempty support of size at least three supplies a term by (2) that more than compensates. With four or more partial blocks all scores are nonnegative.

This completes the count. The class with no partial blocks contributes strictly positively, every remaining class has nonnegative total and all groups set aside have nonnegative total. The strict frequency bounds are impossible, proving the theorem.

## 4. Scope and replay

The [exact tests](check_eight.py) independently enumerate the graph cases and check the other local bounds. They also exercise the support-preserving compression, class partition and transversal count on finite inputs. Run `python3 -IB check_eight.py | diff -u eight_checks.txt -` with Python 3.10 or later. [Recorded output](eight_checks.txt). The graph checks run over 32,768 and 2,097,152 labelled graphs. Exactly 35 cases in the latter run have negative minimum score, one for each choice of the four vertices of the complete graph. In the transversal examples the three designated blocks are deficient, and other blocks can be abundant. The mathematical proof uses no enumeration.

The [initial nine-block extension](nine-blocks.md) forced a row meeting exactly three maximal columns. The [subsequent proof](nine-general.md) covers all nine-block families using the fourteen-point theorem.

The argument does not establish the unrestricted conjecture. At nine blocks four-element supports can also contribute negatively. For instance, in a class with four partial blocks the term $T=\varnothing$ now has negative score, and (1) alone need not isolate a single remaining block in a four-element transversal. This draft and the software were prepared with AI assistance and require independent review.
