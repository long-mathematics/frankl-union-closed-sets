# Seven nonempty levels with lines of up to five points

Research draft for independent review · 11 December 2026 · [Height overview](README.md) · [Earlier four-point line proof](seven-lines.md)

**Theorem.** Suppose a finite union-closed family of nonempty sets has a longest strict inclusion chain of at most seven members. Identify equal incidence columns, then take complements on the resulting ground. If every pair having a closure there generates a set of rank two and size at most **five**, some point occurs in strictly more than half the original members. As usual this gives the ordinary Frankl conclusion with the empty set included.

We extend [the four-point proof](seven-lines.md), retaining its notation and its use of the [fourteen-point theorem](../../entropy/finite/fourteen/README.md) to give $n\ge15$. There is no bound on the number of long lines through a point. Pair closures of larger rank and longer lines remain open in general.

Three refinements are needed. When a rank-five set makes many demands at the same upper member, its generating pairs also force alternative third points for competing demands. Secondly, a rank-three core in the upper member can be bounded by counting lines that meet both the core and its exterior. Finally, transfers from rank-three sets can use the surplus over **all** pairs within each such set.

## Setup

Suppose strict majority fails. Use [Section 1 of the four-point proof](seven-lines.md#1-positions-and-available-surplus). In the complementary intersection family $\mathcal G$ on $U$ every point occurs at least half the time, every row misses at least three points and ranks run from zero to at most six. Every singleton is closed. Any pair generates its line, a rank-two set, and distinct lines meet in at most one point. Write $\vee$ for closure of union when defined. A position $(P,X)$ consists of an actual two-point subset $P$ of a closed $X$. Its lifts are the closed $Z$ disjoint from $P$ such that $P\vee Z=X$. We need one unit for each position without lifts. At each other position reserve one lift and use any further lifts as units. Every undefined join of $P$ with a closed set disjoint from $P$ also supplies a unit. By the pair count, paying all costs with any positive surplus left over gives a contradiction.

Write $K(H)$ for the intersection of the lower covers of $H$ and $d(H)$ for its minimum number of generators. Recall that adjoining the core $K(H)$ does not change whether a subset generates $H$, and $\operatorname{rk}K(H)+d(H)\le\operatorname{rk}H$. At a missing position let $h$ be the minimum number of exterior points required to generate $X$ over $P$. As before $h=3$ or $4$.

## 1. Proper triples and competing replacements

Use the destinations of [Section 2](seven-lines.md#2-a-transfer-using-all-replacements-of-a-third-point). For a missing position with $h=3$ consider **all** minimum triples generating a proper subset $H$ of $X$. For each representation $R\cup\{c\}$ of such a triple, write $P=\{x,y\}$ with $x\in K(H)$ and $y\notin H$. We have $d(H)=3$. The line $S=y\vee c$ lifts at $(R,X)$, with $P\vee c$ a higher-rank reserve. Split the source unit equally over its distinct destinations $(R,S)$ at $X$.

At a fixed destination put $B=\{z\in S:R\vee z\subsetneq X\}$ and $b=|B|$, so $2\le b\le5$. Every incoming source has a label $y\in B$. For each label choose one $c\in B\setminus\{y\}$ independently of the source. This is legitimate since any such $c$ gives $y\vee c=S$ and $H=R\vee c$ proper with $H\vee y=X$. Thus $R\cup\{c\}$ is a minimum triple for all sources with that label and $x\in K(H)$. There are at most $k=|K(H)|$ of them. The other two choices of receiving pair for each possible $c$ give at least $2(b-1)$ other destinations per source.

For fixed $H,X$ call a label $y$ active if some missing position $(\{x,y\},X)$ has $h=3$, $x\in K(H)$, $H\vee y=X$ and $H\subsetneq X$ with $d(H)=3$. Write $r=r(H,X)$ for their number. Set
$$
\beta(k,r)=
\begin{cases}
2 & k=5,\quad 9\le r\le13,\\
25/12 & k=5,\quad r\ge14,\\
3/2 & \text{otherwise}.
\end{cases}
$$
Pay the fraction $\min(1,\beta(k,r)/k)$ of each share from the line lift $S$, and charge the rest to $(H,y)$. When this second charge is positive, $K(H)$ is a line and $H$ has rank five. The total charge to $(H,y)$ across all destinations is at most $k-\beta(k,r)$ since $H\vee y$ determines $X$ and each of the at most $k$ sources splits just one unit.

Here is the additional count justifying the larger rates. If every label has rate $3/2$, the lift receives at most $3b/(2(2b-1))\le1$. Otherwise pick a label with largest rate $\beta$, and take the corresponding $c,H,r$ above. For **each** active $y'$ for this $H,X$, $R\vee y'$ is proper in $X$ by $h=3$ for that active source. Also $R\vee c\vee y'=X$. Therefore any competing source at the destination with label **$c$** can use $R\cup\{y'\}$ as a minimum triple with proper closure. The two other receiving pairs for each $y'$ give at least $2r$ further destinations. All these pairs differ, since $y'$ lies outside $H$ and $R$ lies inside. Hence the total charged to the lift is at most
$$
\beta\left(\frac{b-1}{2b-1}+\frac{1}{2r+1}\right)\le1 .
$$
This holds even if no label $c$ contributes. The worst $b$ is five. For $\beta=2$ use $r\ge9$ and for $\beta=25/12$ use $r\ge14$.

## 2. Core costs with three generators

The treatment in [Section 3](seven-lines.md#3-undefined-joins-and-the-other-exterior-endpoints) of remaining positions with an endpoint outside $K(X)$ is unchanged. They cost at most one per account $(H,y)$ with $H$ of rank five and $d(H)\ge4$. The undefined joins there supply at least $3/2$ per label by sharing between endpoints. The same sharing resolves the accounts in Section 1 for $k\le3$. For $k=4$ the original proof combines undefined joins with nine units at upper member $H$. We justify the nine units again below. The charges for $k=5$ are treated in Section 3.

The remaining missing pairs lie inside $K=K(X)$ and require $h=d(X)$ generators. First take $d(X)=3$, and put $t=|K|$. As in [Section 4](seven-lines.md#4-missing-pairs-in-the-core), for each generating triple and each of its pairs $R$, the third point $c$ supplies the singleton lift and the $t$ distinct line lifts $c\vee z$ for $z\in K$ at $(R,X)$. Reserve $K\vee c$, which has higher rank. In fact none of these lines was charged in Section 1, even when $X$ has rank six and $K$ is a line. For any $s\in(c\vee z)\setminus\{z\}$ we have $K\vee s=K\vee c$. Thus $K\vee R\vee s=X$, giving $R\vee s=X$ by the defining property of the core. At most one point on the line can lie in $B$, whereas Section 1 requires at least two.

Consequently there are $t+1$ units per distinct receiving pair, keeping one representation per pair. For a core line this gives at least $3(t+1)-\binom t2$ net units after paying for all its pairs. This is nine at $t=4$ and eight at $t=5$. A rank-three core is treated separately in Section 4.

## 3. Paying the accounts for a five-point core

Fix a rank-five $H$ with $d(H)=3$ and five-point core $C$. Suppose at least one account is active. Put $v=|U\setminus H|\ge4$. The strict supersets $X$ of $H$ have disjoint increments $X\setminus H$, so these increments together with unused singleton classes partition its exterior. Write $i_j$ for their sizes. Each $i_j\le v-3$. Pairs from different classes have undefined join with $H$, supplying $\binom v2-\sum_j\binom{i_j}2$ units. The demand on a class with $r$ active points is at most
$$
f(r)=
\begin{cases}
7r/2 & r\le8,\\
3r & 9\le r\le13,\\
35r/12 & r\ge14 .
\end{cases}
$$

In addition to the eight units of Section 2, we can obtain at least $\min(12,90/(v+1))$ units as follows.

* If $|H|\ge9$, fix a generating triple $T$ of $H$ and take $u\in H\setminus(C\cup T)$. Then $C\vee u$ has rank three, since otherwise reaching $H$ would take at most one further point, contradicting $d(H)=3$. Extend $u$ to a generating triple by adjoining points until $H$ is reached and dropping $C$. The two new pairs through $u$ give twelve units by Section 2.
* If $|H|=8$, write $H=C\cup T$ with $T$ a generating triple. For each $\{a,b\}\subset T$ the set $D=C\vee a\vee b=C\cup\{a,b\}$ has rank four by the three strict steps from $C$ to $H$. For each $x\in C$ we have $x\vee a=\{x,a\}$ and $x\vee b=\{x,b\}$. Neither line can meet $C$ twice. Nor can either contain both $a,b$, since then two points would suffice over $C$ for $H$. At $(\{x,a\},D)$ the four pairs $\{z,b\}$, $z\in C\setminus\{x\}$, are distinct lifts. Reserve one and interchange $a,b$ as well. This gives thirty units at $D$, never used elsewhere since all earlier receiving positions have upper rank at least five. The line $C$ is unique in $D$ by size, and at most $n-7=v+1$ eight-point sets $H$ extend $D$. Sharing these units and using all three choices gives $90/(v+1)$.

For $4\le v\le32$ the [arithmetic check](check_five.py) verifies all partitions under the cap, using $\max_{0\le r\le i_j} f(r)$ for each class. For $v\ge33$, if every class has size at most $v-4$, pairs across classes number at least $4(v-4)$ by maximizing the within-class count. Adding eight exceeds $7v/2$. If a class has size $v-3$, the demand is at most $35(v-3)/12+21/2$ even allowing all possible active counts. The supply is at least $3(v-3)+8$, sufficient since $(v-3)/12\ge5/2$.

## 4. A rank-three core

Suppose $K=K(X)$ has rank three and $d(X)=3$, so $X$ has rank six. Use the notation of [Section 5](seven-lines.md#5-bounding-a-rank-three-core-by-counting-all-lines). Write $g=n-t$, $l=|X\setminus K|\ge3$, $g-l\ge3$. Let $a$ count rows containing $K$, $b$ the others and $\delta=(b-a)/2$. Remove the $N=1+n+p+q+r$ rows of ranks zero through two from the latter group, leaving $B'$. Here $p,q,r$ count lines inside $K$, meeting $K$ once and disjoint from $K$, respectively. The deleted incidence on $K$ is at most $t+5p+q$. The same omission count as in that section gives at most $\delta-p-q$ rows in $B'$ omitting any fixed exterior point. In detail, if $q_i',r_i'$ count the last two kinds of line through $i\notin K$, at most $g+r-r_i'$ rows contain both $K$ and $i$. Over $K\vee i$ at most two additional generators are needed, and a minimum pair must span a line disjoint from $K\cup\{i\}$. The deleted rows omit $i$ at least $N-1-q_i'-r_i'$ times and $q_i'\le t$. Subtraction gives the bound.

Every row of $B'$ misses a point of a fixed generating triple of $X$, and its trace on $K$ has at most five points. Thus
$$
t\delta-t-5p-q\le5|B'|\le15(\delta-p-q),\qquad
(15-t)\delta\ge10p+14q-t .
$$
Here $\delta\ge p+q$, $p\ge\lceil\binom t2/10\rceil$ and $q\ge\lceil tg/4\rceil$, so $t\le14$. Each line meeting $K$ once with $s$ exterior points saves $s-1$ from the count $tg$ and consumes $\binom s2\ge s-1$ pairs outside $K$. Thus $q\ge tg-\binom g2$. When $l=3$ the generating triple comprises all three exterior points of $X$. No such saving uses one of them, since any line connecting one of them to $K$ lies in $X$ and cannot contain a second point of the triple. Then $q\ge tg-\binom{g-3}2$.

Since $|B'|=a+2\delta-N$, we obtain
$$
a-1-g-r\ge\frac{4(t+q)}5+\left(\frac t5-2\right)\delta,\qquad
a-1-g-r\le\binom g3 .
$$
For the upper bound, count generators over $K$. A minimum pair must lie on a line disjoint from $K$ whose identity suffices in place of the pair.

For $t=9$ replace the lower bound by $t-2+3q/4$. Indeed, at most two five-point lines lie in $K$, and if there are two, they meet. Give weight zero to one point hitting all such lines, and $1/4$ to each other point. Every proper trace has weight at most one. The removed rows contribute at most $2+p+q/4$ to the total weighted incidence, giving $|B'|\ge2\delta-2-p-q/4$ as needed.

At least $2l-3$ distinct pairs occur in generating triples. Each point in $X\setminus K$ has join of rank four with $K$, since otherwise two points would suffice over $K$. Consider the graph of **all** pairs in generating triples. Any two points $u,v$ outside $K$ with $v\notin K\vee u$ extend to a generating triple, since their join over $K$ has rank at least five and one further point suffices. The classes of points with the same closure over $K$ therefore give a complete multipartite graph with at least three parts, the points of the original triple being in distinct classes. Its number of edges is at least $2l-3$, by maximizing the within-class pair count.

By Section 2 and the unused undefined joins at maximal $X$ the supply is at least
$$
 (2l-3)(t+1)+\binom{g-l}2 .
$$
This covers $\binom t2$ directly when $t\le8$ or $l\ge5$. For $9\le t\le14$ and $l=3,4$, only 33 triples $(t,l,g)$ have insufficient numerical supply. For all of them the lower bound for $a-1-g-r$ exceeds its upper bound after substitution of the stated bounds on $p,q,\delta$. [Exact arithmetic](check_five.py)

## 5. Four generators over a line

It remains to pay for $d(X)=4$ with a core line $C$ of size $s$. Then $X$ is maximal of rank six. Write $u=|U\setminus X|\ge3$. The undefined joins at maximal $X$ cover all the costs except when $(s,u)$ equals $(4,3),(5,3)$ or $(5,4)$, leaving respectively $3,7,4$ units.

For each $a\in X\setminus C$, the plane $B=C\vee a$ has rank three, or else fewer than four generators would suffice. Distribute the unpaid cost equally over these $n-u-s$ points. Fix $C,a$ and hence $B$. For each eligible $X$ let $A=U\setminus X$. The union closure of these $A$ has height at most four since the corresponding intersections contain $B$. No $A$ contains another by maximality of the $X$. The [set-pairs argument](seven-lines.md#6-four-generators-over-a-line) therefore gives
$$
\sum_A\binom{|A|+3}{3}^{-1}\le1 .
$$
Indeed each $A$ admits at most three points outside it meeting all other $A'$ by successive deletion of the sets containing each chosen point. Each deletion reduces the height of the union closure by at least one. In a random ordering the event that $A$ precedes its chosen points is disjoint from the corresponding events for other sets. This works for the two sizes together. Thus the total cost at fixed $C,a$ is at most $60/(n-7)$ for $s=4$ and
$$
\max\left(\frac{140}{n-8},\frac{140}{n-9}\right)=\frac{140}{n-9}
$$
for $s=5$.

Pay from each plane $B$ separately. For an active plane of size $b$ we have $n\ge\max(15,b+6)$, since there are at least three more strict steps to $X$ and three points beyond it. Write $c_j$ for the number of $j$-point lines in $B$. Every $a\in B\setminus C$ generates $B$ over its line $C$ by rank. The resulting upper bound on total demand from this plane is
$$
 \frac{60(b-4)c_4}{\max(8,b-1)}+
 \frac{140(b-5)c_5}{\max(6,b-3)} .
$$

The exact surplus available from **all** positions $(R,B)$ at this plane is
$$
 \sum_{j=2}^5 c_j\left[\binom j2(b-j-1)+\binom{b-j}2\right].
$$
Indeed the singletons outside the line of $R$ all lift, and one is reserved. Each line with $j$ points also lifts for every pair disjoint from that line inside $B$, by rank. No other positions have claimed this surplus.

If $c_5=0$, the [earlier four-point plane count](seven-lines.md#6-four-generators-over-a-line) gives at least $8(b-4)$ per four-point line, using only the positions with pairs inside it. For $b\ge14$, the terms with $j=4,5$ suffice directly. For $j=4$ the bracket is at least 60. For $j=5$ it is at least 140 when $b\ge16$, and the two cases $b=14,15$ follow by substitution.

For $6\le b\le13$ and $c_5>0$, the [checker](check_five.py) verifies all 707 integer profiles remaining under these necessary conditions.

* $\sum_j\binom j2c_j=\binom b2$, and $5c_5\le b\lfloor(b-1)/4\rfloor$ by counting lines through each point.
* The union of any $h$ lines has size at least the sum of their sizes minus $\binom h2$, since two meet at most once. Apply this to the lines of size at least $j$ for $j=3,4,5$.
* If $b=9$ and $c_5=2$, the two five-point lines cover the plane, so every other line has size at most two.

This covers the remaining costs. Strictness follows as in [Section 7 of the earlier proof](seven-lines.md#7-strictness-and-scope). In particular a five-point line has untouched rank-two surplus. In the absence of a five-point line the earlier theorem already suffices.

## Checks and scope

Run `python3 -IB check_five.py` in this directory. The [recorded output](checks_five.txt) covers the arithmetic in this extension. It does not verify the mathematical transfers or enumerate counterexamples. This research was prepared with AI assistance.
