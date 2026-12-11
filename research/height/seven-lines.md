# Seven nonempty levels when all pairs generate short lines

Research draft for independent review · 11 December 2026 · [Earlier height results](README.md) · [Ongoing research](../ongoing.md)

**Theorem.** Suppose a finite union-closed family of nonempty sets has at most seven members in a longest strict chain. Identify equal incidence columns and take complements in the reduced ground. Suppose every pair having a closure in the complementary family generates a closed set of rank two with at most four points. Then some point belongs to strictly more than half the original members.

We use the [fourteen-point result](../../entropy/finite/fourteen/README.md) only for a ground-size lower bound in Section 6. Adjoining or removing the empty member converts this strict formulation to the ordinary at-least-half assertion by integrality.

This is a different sufficient condition from [Theorem 1 of the seven-level manuscript](frankl-height-seven.tex). A point may lie on arbitrarily many three- and four-point lines. The previous theorem allows some pairs to generate rank-three sets. The unrestricted height-seven problem remains open.

## 1. Positions and available surplus

Suppose the claim fails. Let $\mathcal G$ be the complementary intersection-closed family on $U$, with $m$ members and $n=|U|\ge15$. It contains the bottom $\varnothing$ and omits $U$. Each point occurs at least $m/2$ times. Every member misses at least three points, by the usual singleton and pair injections in the original family. Rank counts strict steps from the bottom and is at most six. A join is the closure of a union and exists when that union lies in some member.

For an actual pair $P=\{x,y\}$ let $b(P)$ count members avoiding both points and $q(P)$ count members containing both. Then $q(P)-b(P)=q_x+q_y-m\ge0$ and $b(P)\ge1$. Thus all pairs have closures. A singleton closure is strictly below a pair closure by adjoining any point outside it. It has rank one and consists of just that point by separation. Call rank-two sets lines. Any two distinct points in a line generate it, so different lines meet in at most one point.

For each position $(P,X)$ with $P\subseteq X\in\mathcal G$, count the lifts $Z\in\mathcal G$ disjoint from $P$ with $P\vee Z=X$. Write $\ell(P,X)$ for their number. Write $u(P)$ for the number of members disjoint from $P$ for which that join is undefined. Counting every actual pair, even when several pairs generate the same line, gives

$$
\sum_P \left[u(P)+\sum_{X\supseteq P}(\ell(P,X)-1)\right]
=\sum_P(b(P)-q(P))\le0 .
$$

A missing position has no lift and costs one. A position with lifts can supply one unit per lift after reserving one. Every undefined join counted above supplies one unit.

For nonempty closed $W$ let $K(W)$ be the intersection of its lower covers, the maximal proper closed subsets. Let $d(W)$ be its minimum number of point generators. A subset of $W$ generates $W$ exactly when it does so after adjoining $K(W)$, since every proper closed subset lies in some lower cover. A minimum generating list over a given base gives strict steps in every order. Thus

$$
\operatorname{rk}K(W)+d(W)\le\operatorname{rk}W.
$$

At a missing position let $h$ be the minimum number of points needed over $P$ to generate $X$. Then $3\le h\le4$. Zero or one would lift. If two points were needed, their line would either lift or meet $P$, in which case one of the points would suffice. The upper bound follows from rank.

## 2. A transfer using all replacements of a third point

First consider a missing position with $h=3$ and a minimum triple $T$ whose closure $Q$ is proper in $X$. It meets $P$ in exactly one point $x$, since otherwise it lifts or equals $X$. Write $P=\{x,y\}$. Every lower cover of $Q$ contains $x$, since a cover omitting it would lift at $(P,X)$. Thus $x\in K(Q)$ and $d(Q)=3$. Its rank is four or five. The set $K(Q)$ is a singleton or a line.

For this source take **all** such triples and all representations $T=R\cup\{c\}$ with $R$ an actual pair. Each gives a destination $(R,S)$ at upper member $X$, where $S=y\vee c$ is a line. Count distinct destinations once and split the unit equally among them. The set $P\vee c$ avoids $R$ by minimality, since meeting either point of $R$ would allow that point to be dropped. It lifts at $(R,X)$, as does $S$, because $R\vee c=Q$ contains $x$. The first lift has rank at least three and can serve as a common reserve at that position. Only line lifts will be charged here.

Fix a destination $(R,S)$ and $X$. Put

$$
B=\{s\in S:R\vee s\subsetneq X\},\qquad b=|B|.
$$

Both $c$ and $y$ belong to $B$, the latter by minimality over $P$. For every $c'\in B$ different from $y$, we have $y\vee c'=S$. Thus $R\cup\{c'\}$ is again a minimum triple over $P$ with proper closure, and its closure cannot contain $y$ since it would then generate $X$. This also shows that $x$ belongs to the core of every such closure. The other two choices of a receiving pair in each replacement triple give $2(b-1)$ different pairs besides $R$, since $R$ and $S$ are disjoint. Each arriving share is therefore at most $1/(2b-1)$.

For each possible label $y\in B$, fix one $c'\in B$ different from $y$ independently of the source. Set $H=R\vee c'$ and $k=|K(H)|$. There are at most $k$ sources with that label, one for each possible $x$. Charge the fraction $\min(1,3/(2k))$ of each share to the lift $S$ and the rest to the account $(H,y)$ in Section 3. The total charge to $S$ is at most

$$
\frac{3b}{2(2b-1)}\le1 \qquad (b\ge2).
$$

Whenever the second account is used, $K(H)$ is a line, $d(H)=3$ and $H$ has rank five. For fixed $H,y$, the upper member is $X=H\vee y$. The same $k$ possible sources account for all its incoming shares across all destinations. Each source distributes a total of one. The account therefore needs at most $k-3/2$ units.

## 3. Undefined joins and the other exterior endpoints

Consider the remaining missing positions, meaning $h=4$ or $h=3$ with every minimum triple generating $X$ outright. If $s\in P$ lies outside $K(X)$, take a lower cover $H$ of $X$ omitting $s$. The other endpoint $z$ must lie in $H$, since otherwise $H$ lifts. Every lower cover of $H$ must contain $z$, by the same lift test. Also $d(H)\ge4$, since at most three generators of $H$ would provide a smaller witness or a proper triple closure. Hence $H$ has rank five, $X$ rank six and $K(H)=\{z\}$. For fixed $H,s$ this determines at most one source. Choose just one such account per source.

For fixed rank-five $H$ and $s$ with $X=H\vee s$ strictly above $H$, each $t\notin X$ gives an undefined join of $H$ with $\{s,t\}$. Half a unit per such pair is available for each choice of the distinguished endpoint. This supplies at least $3/2$ for $(H,s)$ and covers the preceding unit cost. Those accounts require $d(H)\ge4$, so do not compete with Section 2. They also cover the Section 2 costs when $k\le3$.

For $k=4$ pool all the undefined joins at that $H$. If any account is active put $v=|U\setminus H|\ge4$. The differences above $H$ of its strict supersets are disjoint by rank. They partition the exterior together with the uncovered singletons, with every class of size at most $v-3$. Pairs in different classes have undefined join with $H$. There are at least $3(v-3)$ such pairs. For $v\ge6$ maximize the within-class count by filling classes of sizes $v-3$ and 3. For $v=4,5$ the lower bounds are 6 and 8. The additional nine units at upper member $H$ proved in Section 4 give at least $3v$, enough for the demand of at most $5v/2$.

For a maximal member $X$ we also have $\binom{|U\setminus X|}{2}$ undefined joins with lower member $X$. We keep these separate since the previous accounts all use a nonmaximal lower member.

## 4. Missing pairs in the core

Only $P\subseteq K=K(X)$ remains. Here $h=d(X)$ and $\operatorname{rk}K$ is two or three. Write $t=|K|$.

For $d(X)=3$ choose a generating triple $T$ outside $K$. For each $c\in T$ put $R=T\setminus\{c\}$. The singleton $c$ and the $t$ lines $c\vee z$, $z\in K$, are distinct lifts at $(R,X)$. Each line meets $K$ exactly at $z$. All are contained in $K\vee c$, which avoids $R$ by minimality and provides a higher-rank reserve.

If $\operatorname{rk}K=3$ or $\operatorname{rk}X=5$ with $\operatorname{rk}K=2$, every pair outside $K$ needs at most two points over it. Indeed adjoining the pair to $K$ increases rank and leaves at most two steps. The core can then be dropped. Pairs in $K$ require a generating triple of $X$ itself. Consequently no Section 2 assignments occur anywhere at these upper members. The $3(t+1)$ units cover $\binom t2$ when $K$ is a line and leave nine when $t=4$ at rank five, as needed in Section 3.

In the remaining case $\operatorname{rk}X=6$, $\operatorname{rk}K=2$ and $d(X)=3$, we need at most six units. Use the three singleton lifts just exhibited and the at least three undefined joins at maximal $X$. Section 2 used only lines with a higher-rank reserve, so all three singleton lifts are available. The rank-three core case is completed next.

## 5. Bounding a rank-three core by counting all lines

Now $\operatorname{rk}K=3$, $\operatorname{rk}X=6$ and $d(X)=3$. Put $g=n-t\ge6$. Split the rows into the $a$ containing $K$ and the $b$ others. Write $\delta=(b-a)/2$. From the latter part remove all rows of ranks zero, one and two, leaving $B'$. Let $p$ count lines inside $K$, $q$ lines meeting it in one point and $r$ lines disjoint from it. The number removed is $N=1+n+p+q+r$, and their total incidence on $K$ is $D\le t+4p+q$. Counting point pairs gives

$$
p\ge\binom t2/6,\qquad q\ge tg/3.
$$

For $i$ outside $K$ write $q_i',r_i'$ for the numbers of the last two kinds of lines through $i$. At most $g+r-r_i'$ rows contain $K$ and $i$. Indeed over $K\vee i$ at most two additional points suffice. There is one choice with none, at most $g-1$ with one, and a minimal pair must generate a line disjoint from $K\cup\{i\}$ since otherwise a single extra point suffices. Its line determines the resulting row.

Of the removed rows, $N-1-q_i'-r_i'$ omit $i$. Using the marginal bound, the number in $B'$ omitting $i$ is at most
$$
\delta+g+r-r_i'-(N-1-q_i'-r_i')
=\delta-t-p-q+q_i'\le\delta-p-q,
$$
since $q_i'\le t$. Every row of $B'$ misses at least one point of the generating triple. Its intersection with $K$ has at most four points by rank. Summing over the triple and then over $K$ yields
$$
t\delta-D\le4|B'|\le12(\delta-p-q),\qquad
a\ge N-D/4+(t/4-2)\delta .
$$
The second inequality uses $|B'|=a+2\delta-N$. Thus $\delta\ge p+q$ and
$$
(12-t)\delta\ge8p+11q-t.
$$
This rules out $t\ge12$. In addition, $t=9,10,11$ require $g\ge7,9,10$ respectively. To verify this small calculation, for each smaller $g\ge6$ substitute $p_0=\lceil\binom t2/6\rceil$, $q_0=\lceil tg/3\rceil$ into
$$
1+3t/4+g+3q_0/4+(t/4-2)\frac{8p_0+11q_0-t}{12-t}
\le a\le\sum_{j=0}^3\binom gj .
$$
The lower bound exceeds the upper in every case. The upper bound counts generators over $K$.

If $t\le8$, the $3(t+1)$ available units and three undefined joins cover all $\binom t2$ deficits. For $9\le t\le11$ and $|X\setminus K|=3$, the additional $\binom{g-3}2$ undefined joins at $X$ give the result. If there is a fourth exterior point $u$ in $X$, then $K\vee u$ has rank four. Higher rank would allow two generators after dropping $K$. Extend $u$ to a generating triple. At least two of its actual pairs are new, each giving $t+1$ units as in Section 4. Thus $5(t+1)>\binom t2$ suffices.

## 6. Four generators over a line

If $d(X)=4$ and the core contains a pair, $X$ has rank six and $C=K(X)$ is a line. Undefined joins at $X$ pay for all pairs inside $C$ except possibly when $|C|=4$ and $|U\setminus X|=3$, when three more units suffice.

Each $a\in X\setminus C$ gives $B=C\vee a$ of rank three, since higher rank would permit fewer generators. Distribute the three units over all $n-7\ge8$ choices of $a$. For fixed $C,a$ there are at most twenty such $X$. Here is the [set-pairs argument from Section 9 of the earlier manuscript](frankl-height-seven.tex). Their complementary triples have union closure of nonempty height at most four since all complementary intersections contain $B$. For each triple $A$, successively choose a point outside $A$ in a surviving different triple and delete all triples containing it. Each step decreases the height of the union closure by at least one, since any remaining chain extends by adjoining a deleted triple to its largest member. We obtain at most three points $D_A$ disjoint from $A$ meeting every other triple. In a random order the events that $A$ precedes $D_A$ are pairwise disjoint by the two cross intersections, and each has probability at least $1/20$.

At fixed $C,B$ put $l=|B\setminus C|$. For each of the six pairs $R\subset C$ we have $l$ singleton lifts at $(R,B)$, and the lines $a\vee z$ for $a\in B\setminus C$ and $z\in C\setminus R$. They meet $C$ only at $z$ and each repeats at most $\min(l,3)$ times. Reserving one lift per pair gives at least
$$
6\left(l-1+\frac{2l}{\min(l,3)}\right)\ge8l .
$$
This exceeds the demand $20(3/8)l$. Different lines $C$ use disjoint pairs $R$, and no earlier transfer uses rank-three upper members.

## 7. Strictness and scope

If there is a line with more than two points, a pair in it has both the empty and a singleton lift at that line. This rank-two surplus is untouched. Otherwise a maximal member has unused undefined joins. In fact the same estimate of Section 5 with two points per proper trace gives $t\delta-D\le6(\delta-p-q)$ with $D\le t+2p+q$, so a rank-three core needing a generating triple has $t<6$. The three singleton lifts in Section 4 suffice for any two-point core with $d(X)=3$. At most one undefined join is needed for a two-point core with $d(X)=4$. Thus the total balance is strictly positive, a contradiction.

The proof leaves the cases of a pair generating rank three or four, or a line with at least five points. The [earlier manuscript](frankl-height-seven.tex) handles some of the former independently. This argument and [its arithmetic checks](check_transfer.py) were prepared with AI assistance.
