# A restriction on a possible fifteen-element counterexample

**Proposition.** Let a union-closed family have union of size 15. Suppose every nonempty member has at least six elements. Make a graph whose vertices are the six-element members, joining two when they meet in five elements. If all edges have a common endpoint, or the graph has no edges, Frankl’s conclusion holds.

The argument for minimum size seven is elementary. At minimum size six the only enumeration takes place on six points. This proposition leaves open the cases with minimum size three, four, or five, and size six when the graph has edges with no common endpoint.

Choose a nonempty minimum member $A$. We can adjoin the empty set if necessary. For $R\subseteq U\setminus A$ let
```math
H_R=\{B\subseteq A:B\cup R\in\mathcal F\},\qquad r=|R|.
```
Every nonempty fiber $H_R$ is union-closed and contains $A$, since we may adjoin $A$ by union. For any $B\in H_R,C\in H_S$ we have $B\cup C\in H_{R\cup S}$. Write $f_j$ for the number of $j$-sets in the fiber at hand.

For positive weights on the elements, give each member a score equal to its weight minus half the total ground-set weight. In a counterexample the sum of scores is at most minus half the ground-set weight, since each frequency is at most $(|\mathcal F|-1)/2$.

## Minimum size at least seven

If the minimum nonempty size is at least eight, counting total incidences proves the claim since there are at least two members. Now suppose $|A|=7$. Give weight 10 to points of $A$ and 8 to the remaining points. The score in a fiber is $10j+8r-67$ at rank $j$. The empty trace costs 64 in total, and the full trace earns at least 64 from its top and at most one negative member. We show all other fibers have nonnegative score.

* At $r=1$ every member has $j\ge6$. At $r=2$ the score is $19+9f_6-f_5$. If $f_5\ge20$, two of their missing pairs meet, forcing $f_6\ge1$. Otherwise the score is already nonnegative.
* At $r=3$, put $x=f_4$. Counting pairs of four-sets by their union gives $\binom{x}{2}\le10f_5+45f_6+2x$. For union size seven each four-set has at most four partners. Thus the score is at least
```math
27-3x+\frac{17}{45}\left(\binom{x}{2}-2x\right)>0.
```
* At $r=4$, put $x=f_3$. The pair bound is $\binom{x}{2}\le6f_4+15f_5+10f_6$. The score is at least $35-5x+(5/6)\binom{x}{2}>0$.
* At $r=5$, put $x=f_2$. Here $\binom{x}{2}\le3f_3+3f_4$, so the score is at least $43-7x+\binom{x}{2}>0$.
* At $r=6$, put $x=f_1\le7$. The score is at least $51-9x+\binom{x}{2}>0$. At $r=7$ it is at least $59-11-7>0$.

This settles the case.

## Minimum size six and a common endpoint

Take $A$ to be the common endpoint, or any six-set if there are no edges. Every two distinct six-sets other than $A$ now intersect in at most four elements. Give weight 3 to points of $A$ and 2 to the remaining nine points. The score at rank $j$ in a trace of size $r$ is $3j+2r-18$. The empty trace scores $-18$, offset by the full trace which scores at least 18. In every nonempty proper trace, two distinct members of rank $6-r$ intersect in at most $4-r$ points, because the corresponding six-sets share the trace.

The following facts concern nonempty fibers.

* At $r=1$ there is at most one rank-five member, as two such members would give an edge avoiding $A$. The score is therefore at least $2-1=1$.
* At $r=2$ rank-four members have pairwise disjoint missing pairs. The score is $4-2f_4+f_5$. A negative score is at worst $-2$, and requires three four-sets whose missing pairs partition $A$.
* At $r=3$ the triples meet in at most one point. Two disjoint triples exclude any third. If there are at least three, every two meet in exactly one point and their pairwise unions are distinct five-sets, since three such triples cannot fit on five points. Thus $6-3f_3+3f_5\ge0$. If the fiber contains all six five-sets it scores at least 12, as $f_3\le4$ by counting triple incidences at each point.
* At $r=4$ the pairs are disjoint. The fiber scores at least $-2$. If negative, it contains two disjoint pairs and their four-set union, with all its proper members inside that four-set. It scores at least 1 if it contains a five-set or at least three four-sets.
* At $r=5$ there is at most one singleton. The fiber scores at least zero, and at least 4 if it contains a five-set or contains no singleton.
* At $r=6$ the score excluding all ranks four and five is at least $12-6-3f_1+3\binom{f_1}{3}\ge0$, since three singletons force their union. Each four-set adds 6 and each five-set adds 9.
* At $r=7$ the score is at least $14-4-f_1+2\binom{f_1}{2}\ge9$. At $r=8$ it is at least $16-2=14$.

The statements at $r=4,5$ are checked by `fibers15.py`. Retain only the top, the negative members, and all their unions. The discarded members contribute positively. At $r=4$ each contributes at least 2. At $r=4$ we specify the disjoint pairs up to permutation, then enumerate the $2^{20}$ possible collections of triples. At $r=5$ we specify whether a singleton occurs, then enumerate the $2^{15}$ collections of pairs. If an extra rank condition is imposed, add the minimum score required to fill missing ranks. For instance at $r=4$ the bonus for having a five-set or three four-sets is $\min(5\mathbf1_{f_5=0},2(3-f_4)_+)$. A negative reduced family at $r=4$ remains negative only if no positive member is restored.

## Counting pairs of negative fibers

Call a trace bad if its fiber scores negatively. Exclude the empty and full traces. We have shown each bad trace has size two or four and costs at most 2. A bad two-trace supplies the complements in $A$ of three pairs partitioning $A$. A bad four-trace supplies two disjoint pairs and their four-set union.

For each unordered pair of distinct bad traces, charge $1/8$ to its union trace. We show that every trace receiving charges has nonnegative score covering all its charges.

1. Two bad two-traces force either three four-sets or a five-set in the union fiber. Indeed equal pair partitions give three four-sets. Different partitions have two pairs meeting in one point, whose complements have a five-set union. If the union trace has size three, the two-traces share a point, so their partitions cannot share a pair by the six-set intersection hypothesis. Each of the six points now gives a distinct five-set. At most three pairs charge any trace of size three, and at most three disjoint pairs of two-traces charge a given trace of size four.
2. For a mixed pair of bad traces, take the partition from the two-trace and the two disjoint pairs from the four-trace. A pair outside the partition meets a partition pair in one point, forcing a five-set. If both pairs belong to the partition, taking unions forces all three four-set complements, including the union of the two chosen pairs. Thus the union trace cannot have size four, as that would be the original bad four-trace.
3. For two bad four-traces write $V,W$ for their respective four-sets supplied by the disjoint pairs. Their union fiber contains either a five-set or $V$ itself. Indeed $V$ meets $W$ in at least two points. Adjoining a pair of $W$ meeting $V$ produces either $V$ or a five-set.

For a union trace of size five these observations force a five-set or the four-set supplied by an original bad four-trace. In the latter case a singleton in the union fiber must avoid that four-set, since otherwise its six-set would share five points with an original six-set. It therefore also forces a five-set. The score is at least 4. At most $10+20=30$ pairs charge the trace, counting two four-traces and mixed pairs respectively.

For size six at most 45 pairs of four-traces and 15 mixed pairs charge the same trace. The score is at least 6 when there are only pairs of four-traces, and at least 9 when any mixed pair occurs. For sizes seven and eight at most 70 and 35 pairs charge each trace respectively. Their scores of at least 9 and 14 suffice. These counts follow by choosing two four-subsets covering the prescribed union, or a two-subset and a four-subset covering it.

With $b$ bad traces the total score is consequently at least
```math
-2b+\frac18\binom b2\ge -17
```
for every integer $b\ge0$. A counterexample requires score at most $-18$, a contradiction.
