# Distributive restrictions and conditional omission probabilities

Research draft for independent review · 11 December 2026 · [Overlap theorem](overlap.md) · [Local comparison](transfer.md)

**Theorem.** Let $\mathcal F$ be finite and union-closed with nonempty union. Include the empty member, adjoining it if necessary. Restrict to all members contained in a fixed set of points. If the restriction retains at least half the members and is a distributive lattice under inclusion, then $\mathcal F$ has an abundant point.

Only the restriction must be distributive. The meet used here is the largest member contained in the intersection. The intersection itself may be absent. For background on the classical whole-lattice case see the [Frankl formalization overview](https://samuelschlesinger.github.io/open-conjecture-formalizations/combinatorics/frankl/). The argument below is self-contained.

In particular, in a strict counterexample avoid **any** point. In the [same component](overlap.md) with at least six generators on at least seven points there must be generators $S,T_1,\ldots,T_k$ such that
$$
 S\subseteq T_1\cup\cdots\cup T_k,\qquad
 S\nsubseteq T_j\quad (1\le j\le k).
 \tag{1}
$$
One may take the cover irredundant, so $k\ge2$. A generator merely contained in another generator need not satisfy (1). We also obtain a [conditional probability obstruction](#2-what-failure-requires) for **every** ordering of the generators in this component.

## 1. Assigning a weight to each generator

Let $H$ be the family of all unions of the nonempty union-irreducible generators in a component, including the empty union. Write $P$ for these generators and $l=|H|$. Draw $X$ uniformly from $H$. For $S\in P$ let $B_S$ be the event $S\nsubseteq X$. For $D\subseteq P$ let
$$
 B_D^*=\bigcap_{S\in D} B_S,\qquad Q(D)=\Pr(B_D^*).
$$
All these probabilities are positive because $X$ may be empty. For each point $i$ put $P_i=\{S\in P:i\in S\}$. Its omission probability is $q_i=Q(P_i)$ because every row is a union of generators.

Suppose there are nonnegative numbers $w_S$ such that
$$
 \sum_{S\in P}w_S=\log l,\qquad
 \sum_{S\in P_i}w_S\le\log(1/q_i)\quad\text{for all }i.
 \tag{2}
$$
All logarithms may be taken in any one base greater than one. Then $H$ passes the [single-generator packing test](transfer.md#2-a-fractional-packing-test). Indeed put
$$
 b_S=\max_{i\in S}\log(1/q_i),\qquad \gamma_S=w_S/b_S .
$$
At point $i$, the sum of $\gamma_S$ over $S\in P_i$ is at most one by (2). The test value $\sum_S\gamma_S b_S$ is exactly $\log l$. For completeness, in a random stable family satisfying the frequency hypothesis of the local comparison, the conditional entropy on $S$ given that family and the exterior is strictly greater than $b_S$. This follows by counting the one full trace over each exterior and applying Jensen. The weighted sum of these conditional entropies is at most the mean log family size, so the mean log family size exceeds $\log l$.

For the packing argument one only needs to verify the inequalities in (2) on the inclusion-maximal masks. The load of a smaller mask is at most that of a maximal mask containing it.

## 2. What failure requires

Choose an arbitrary order on $P$. Let $D_S$ be the set of generators preceding $S$. Assign
$$
 w_S=-\log\Pr(B_S\mid B_{D_S}^*).
 \tag{3}
$$
The sum is $\log l$, since only the empty row omits all generators. For the sum on $P_i$ we have a second telescoping identity
$$
 \log(1/q_i)=\sum_{S\in P_i}-\log\Pr(B_S\mid B_{D_S\cap P_i}^*).
$$
Hence (2) holds if, at each step for each $i\in S$, additionally requiring omission of the earlier generators outside $P_i$ cannot decrease the conditional probability of $B_S$.

It follows that in any component failing the local comparison, for **each order** there is a point $i$ of maximal mask, a generator $S\in P_i$, and an earlier generator $T\notin P_i$ with
$$
 \Pr(B_S\cap B_T\mid B_D^*)<
 \Pr(B_S\mid B_D^*)\Pr(B_T\mid B_D^*),
 \qquad D_S\cap P_i\subseteq D\subseteq D_S\setminus\{T\}.
 \tag{4}
$$
Indeed at a violated maximal mask at least one summand in (3) exceeds its counterpart. Add the extra omissions one at a time until a strict decrease occurs. The event added at that step gives $T$. These two generators must be incomparable, since nested events cannot be negatively correlated. The intermediate conditioning is on omissions of whole generators. It need not give a union-closed subfamily.

An equivalent counting test for the strict inequality is
$$
 Q(D\cup\{S,T\})Q(D)<Q(D\cup\{S\})Q(D\cup\{T\}).
$$
This identifies concrete probability comparisons to examine before applying any overlap bounds.

## 3. Why distributivity rules out the obstruction

Order $P$ by inclusion. An order ideal contains every generator below each of its members. For $X\in H$ let $I_X=\{S\in P:S\subseteq X\}$. This is an order ideal, and its union is $X$. Each of the following conditions is equivalent.

* $H$ is a distributive lattice under inclusion.
* No generator admits a cover (1).
* The map $X\mapsto I_X$ is a bijection onto the order ideals of $P$.

Indeed, distributivity and $S\subseteq\bigcup_j T_j$ give $S=\bigvee_j(S\wedge T_j)$. Since $S$ is join-irreducible some term equals $S$. In the absence of (1), taking the union of an ideal recovers exactly that ideal as the contained generators. Finally the bijection respects order in both directions, and the lattice of ideals has union and intersection as its operations.

There is also a pointwise formulation. A generator $S$ fails to have a cover (1) precisely when it has some point $i$ with $P_i=\{T\in P:S\subseteq T\}$. Take a point outside the union of all generators that do not contain $S$. This point may occur in arbitrarily many larger generators.

For a uniform ideal, conditioning on avoiding all the generators of $D$ leaves a uniform ideal of the induced poset after deleting $D$ and everything above it. On any finite poset the events of omitting two specified elements $S,T$ in a uniform ideal are positively correlated, in the weak sense. Here is a direct proof.

Take an ordered pair of ideals $(A,B)$ with $S\notin A$ and $T\notin B$. In the symmetric difference form the graph joining comparable elements. Each connected component belongs entirely to $A\setminus B$ or entirely to $B\setminus A$, because elements on opposite sides are incomparable. Swap the membership of the component containing $S$, if present. Both resulting sets are ideals. Indeed a lower element of a moved element either lies in both sets or moves with it, and a lower element of an unmoved element cannot be moved away from it. The second ideal now omits both $S$ and $T$, since $T$ could not be in the component of $S$. The operation reverses itself from the output pair. Thus
$$
 \#\{A:S\notin A\}\ \#\{B:T\notin B\}
 \le \#\{\text{all ideals}\}\ \#\{B:S,T\notin B\}.
$$
If an element was already deleted the corresponding event is certain. This proves the desired conditional inequality for every $D$, excluding (4).

The component reduction now proves the theorem. A restriction with the distributive property has it on each component, since a cover inside a component would also be a cover in the restriction. Yet a strict counterexample requires a component failing the comparison. This argument also proves the assertion about the same component as in the overlap theorem.

**Consequence for hitting sets.** Form all unions $T_1\cup\cdots\cup T_k$ arising in (1) for the generators of the entire family. In a strict counterexample any set of points meeting every such union must meet strictly more than half of all members. Indeed avoiding that set leaves no cover (1) in the restriction, whose generators are exactly the original generators avoiding the selected points. In particular the cover unions cannot have a common point.

## 4. Examples and scope

For two chains of lengths $r,s\ge3$ use generators
$$
 A_j=\{a_1,\ldots,a_j\}\cup Z_j,\qquad
 B_k=\{b_1,\ldots,b_k\}\cup Z_k,\qquad
 Z_1=\varnothing,\quad Z_j=\{z\}\ (j\ge2).
$$
All $a$ and $b$ points are distinct and different from $z$. Each union is specified by the largest index selected in each chain, with zero for no selection. The component is connected, its $(r+1)(s+1)$ rows form a product of chains, and $A_2\cap B_2=\{z\}$ is absent. For $r=s=3$ there are 16 unions of 64 selections, so the quarter repetition bound alone cannot exclude it. Replacing each point by an arbitrary nonempty block preserves the argument.

For a limitation, take the empty set, the three pairs on three points and the full set. Condition on the omission of one generator. The remaining rows are the empty set and the other two pairs. The omission events for those two generators each have conditional probability $2/3$ and joint conditional probability $1/3$. Thus the positive correlation property can fail. This is no counterexample to Frankl. The negative correlations alone are necessary conditions.

The [small exact check](check_ideals.py) tests the ordering criterion on all the connected patterns without a common point from the [four-generator calculation](transfer.md#5-components-with-at-most-four-generators). It also checks (4) for every failed order and positive correlation for every pair and conditioning set in the distributive cases. Of 875 patterns on four generators, 157 are distributive and another 200 have a successful order. The other 518 are covered by the separate [overlap argument](overlap.md). The proof above does not require finite enumeration.

Run `python3 -IB check_ideals.py | diff -u ideal_checks.txt -` with Python 3.10 or later. [Output](ideal_checks.txt). The proof and calculations were prepared with AI assistance for independent review.
