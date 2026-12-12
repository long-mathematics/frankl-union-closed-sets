# Charging cube edges in the sign determinant

[Marked omissions](../README.md) · [Canonical witnesses](../../../research/full-conjecture/normal-forms/) · [Integer check](check.py) · [Output](checked.txt)

Research draft for independent review · 12 December 2026

**Result.** In a normalized minimum on fifteen points with 245 rows, the sum of the **largest** minimal omission witness sizes is at most **964**, improving [971](../README.md#a-finite-consequence-on-fifteen-points). The loss comes from correlations between columns of the sign matrix. The [bound of 900](../../../research/full-conjecture/normal-forms/README.md#5-canonical-omissions-on-fifteen-points) applies to witnesses selected by one common order. Here every row may optimize independently. Neither result excludes 245 rows.

## 1. Forest rank in a cube

Write $\nu(j)$ for the number of ones in the binary expansion of $j$. Define
$$
 \alpha(r)=\sum_{j=0}^{r-1}\frac1{1+\nu(j)} .
$$
In any family of distinct binary vectors let $r_i$ count the unordered pairs differing only at $i$. Retain only the edges in a chosen set $I$ of directions. Then the maximum number of edges in a forest is at least
$$
                         \sum_{i\in I}\alpha(r_i). \tag{1}
$$
In particular $\alpha(1)=1$, $\alpha(5)=17/6$, $\alpha(8)=15/4$. The bound is exact on a full cube.

Here is a proof. For $0\le t\le1$ write $P(m)=\sum_{j<m}t^{\nu(j)}$ starting at zero, with $t^0=1$. For integers $a\ge b\ge0$,
$$
                      P(a+b)\le P(a)+tP(b). \tag{2}
$$
Induct on the sum, with $b=0$ immediate. Use $P(2u)=(1+t)P(u)$ and $P(2u+1)=P(u+1)+tP(u)$.

* If both arguments are even, divide both by two. If one is odd, apply induction first to the two halves with the odd one rounded up, then with it rounded down and multiplier $t$. The order of the halves is preserved.
* If $a=2u+1$, $b=2v+1$, equality holds when $u=v$. For $u>v$ apply induction to $(u+1,v)$ with weight $t$ and $(u,v+1)$ with weight one. This bounds $(1+t)P(u+v+1)$ by $tP(u+1)+P(u)+tP(v+1)+t^2P(v)$. It is at most the desired bound since $(1-t)(P(u+1)-P(u))\ge0$.

It follows by splitting a downset $\mathcal L$ into the sections of a used letter that
$$
 \sum_{S\in\mathcal L}t^{|S|}\ge P(|\mathcal L|).
$$
Indeed the upper section with the letter erased lies inside the lower, so the two sizes are ordered as in (2). Start with the empty family or the family consisting of the empty set. Integrating from zero to one gives
$$
 \sum_{S\in\mathcal L}\frac1{|S|+1}\ge\alpha(|\mathcal L|).
$$
Also (2) gives subadditivity of $\alpha$ by integration.

Take a connected component of the retained graph with $v$ vertices. All coordinates outside $I$ are constant there, so erase them. Shift the vertices down to a downset $\mathcal D$ by repeatedly deleting one coordinate wherever its deletion gives an unoccupied vertex. Perform all possible moves in a chosen coordinate at once. Each effective step reduces the total number of ones. The number of edges in the shifted direction is unchanged. For any other direction, a pair of adjacent fibres of the shifted coordinate now has as many common levels as the smaller fibre's size, at least as many as before.

For $i\in I$, the upper section $\mathcal L_i$ of $\mathcal D$ with $i$ erased is a downset. Its size is the number of edges in direction $i$ after shifting. Thus
$$
 v-1=\sum_{i\in I}\ \sum_{S\in\mathcal L_i}\frac1{|S|+1}
       \ge\sum_{i\in I}\alpha(|\mathcal L_i|).
$$
Each nonempty member contributes exactly one to the double sum. The original component has a spanning tree of size $v-1$. Sum over components and use monotonicity and subadditivity of $\alpha$ to get (1).

For any nonnegative direction weights $c_i$, some forest has total weight at least $\sum_i c_i\alpha(r_i)$. Process edges in decreasing weight, retaining an edge whenever it creates no cycle. After each weight level the retained edges span all components of the graph processed so far. Apply (1) at every positive threshold and integrate.

## 2. A determinant inequality

Take any $m$ column labels $A$ and $m$ row labels $S$ in the same binary cube. Let $r_i$ count the column pairs differing only at $i$, and $p_i$ be the fraction of row labels containing $i$. For the matrix $H_{S,A}=(-1)^{|S\cap A|}$,
$$
 \boxed{\quad
 |\det H|^2\le m^m\prod_{i:r_i>0}\big(4p_i(1-p_i)\big)^{\alpha(r_i)} .
 \quad} \tag{3}
$$
It suffices to consider a nonsingular matrix. Normalize each column to length one. Two columns differing only at $i$ have inner product $1-2p_i$. In particular $0<p_i<1$ for every used edge direction.

Order the vertices of a forest with parents before children, choosing an arbitrary root in each component. In Gram–Schmidt the squared residual of a nonroot column is at most its squared distance from the line through its parent. This is $1-(1-2p_i)^2=4p_i(1-p_i)$ on an edge in direction $i$. Root residuals have squared norm at most one. Use the weighted forest bound with $c_i=-\log(4p_i(1-p_i))$ in the used directions. The product of squared residuals is the squared determinant after normalization. Restoring the column lengths gives (3).

## 3. Independently optimized omission witnesses

Return to a union-closed family on $n$ points with $m$ rows. For each row $A$ take an inclusion-minimal set $S_A$ for which $A$ is the largest row avoiding $S_A$. Choose each to have maximum possible size. Write $B=\sum_A|S_A|$. Use the $S_A$ as row labels and the family members as column labels. The [marked determinant identity](../README.md#minimal-sets-of-omissions) gives $|\det H|=2^B$. Indeed expanding each row in avoidance indicators gives the coefficient $(-2)^{|S_A|}$ at the indicator of containment in $A$ and all other terms are indexed by strict supersets of $A$ in the family.

Suppose each direction has $r_i\ge r>0$ complete edges. Since $\sum_i p_i=B/m$, (3) and concavity of $\log(4x(1-x))$ give
$$
 \boxed{\qquad 4^B\le m^m
 \left(\frac{4B(nm-B)}{(nm)^2}\right)^{n\alpha(r)}.\qquad} \tag{4}
$$
The same inequality holds for any choices of minimal witnesses.

In the [normalized fifteen-point problem](../../../research/finite203/companions/Frankl-normalized-upper.md) at $m=245$, every direction has at least five edges by the [projection argument](../../../research/full-conjecture/projection/five-edges.md#assumptions-and-notation). Its projection hypotheses hold under minimization within the ground bound. Thus $n\alpha(r)=85/2$ at $r=5$. Squaring (4) and clearing denominators gives an integer comparison. Among the integers $B$ satisfying $4^B\le245^{245}$ the largest still passing (4) is 964. A strict counterexample therefore needs
$$
 \sum_{A}\big(15-|A|-|S_A|\big)\ \ge\ 15\cdot123-964=881.
$$

The checker verifies the integer cutoffs and separately tests (1) on all 65,536 subsets of the four-dimensional cube. Any subset of coordinate directions can be treated by splitting into fibres with the other coordinates fixed. The general proof above is independent of enumeration.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~
