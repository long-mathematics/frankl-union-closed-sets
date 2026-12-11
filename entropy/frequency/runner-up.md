# What the second-highest frequency says about sparsity

Let a finite union-closed family have $m$ different sets and $n\ge2$ distinct nonzero incidence columns. Identify elements with identical columns before ordering the relative frequencies $p_1\ge p_2\ge\cdots$. Fix a most frequent point $x$, with ties broken arbitrarily. The proportion of the Boolean cube occupied is $m/2^n$.

## A bound on the fraction of the cube occupied

Let $h_2$ denote binary entropy in bits. Then
$$
\log_2 m \ \le\ h_2(p_1)+2\sum_{j=2}^n p_j
       \ \le\ 1+2(n-1)p_2 .
$$
Consequently, if $p_2<q\le1/2$, then $m/2^n<2^{-(1-2q)(n-1)}$, even if the most frequent point occurs in more than half the family. At $q=0.45$ this upper bound is $2^{-(n-1)/10}$, and at $q=0.40$ it is $2^{-(n-1)/5}$.

**Proof.** Split the family by the presence of $x$ and erase $x$ from the members in the second class. Each nonempty class of size $s$ is a union-closed family of $s$ distinct sets on the remaining coordinates. By Reimer’s theorem its members have average size at least $\tfrac12\log_2 s$. Weight the two estimates by their respective class sizes divided by $m$. Their left sides sum to $\sum_{j=2}^n p_j$. Their right sides sum to $(\log_2 m-h_2(p_1))/2$. Empty classes have weight zero. [Reimer, *An Average Set Size Theorem*](https://doi.org/10.1017/S0963548302005230)

The same proof works for **any** set $I$ of coordinates. Write $Z$ for the pattern of a uniform member on $I$. Conditioning on each pattern yields $\log_2 m\le H_2(Z)+2\sum_{j\notin I}p_j$. In particular $\log_2 m\le r+2(n-r)p_{r+1}$ after reserving the $r$ most frequent points. If the pattern sizes $m_z$ are available, the equivalent integer test is $\prod_{z:m_z>0}m_z^{m_z}\le 2^{2\sum_{j\notin I}d_j}$, where $d_j=mp_j$. [Exact small-ground checks](check_runner_up.py)

## Sets per distinct point

Separation also gives $mp_2\ge n-1$. Order the points by increasing degree. For each of the first $n-2$ points $i$, every later point $j$ has a row containing $j$ and missing $i$. Otherwise its column would be contained in that of $i$, contradicting the degree ordering and distinctness. The union $M_i$ of all rows missing $i$ therefore contains every later point. These $n-2$ rows are mutually distinct, and each differs from the top. All of them and the top contain the second-most frequent point. Thus $p_2<q$ gives $m>(n-1)/q$. This uses separation after identifying repeated columns. The stronger sparse-family results for a hypothetical Frankl counterexample use further hypotheses. [Sparse counterexample bounds](../../sparse/README.md)

The three distinct sets $\varnothing,\{a\},\{a,b\}$ give $p_1=2/3$ and $p_2=1/3$. A low runner-up by itself is compatible with a very small family. Das and Wu prove $p_2\ge1/3$ and characterize equality. Putting *both* highest frequencies below $q$ imposes $p_1<q$, to which the finite maximum-frequency certificates apply. [Das and Wu, Theorem 1.4](https://arxiv.org/html/2412.03862v3) · [Maximum-frequency table](../README.md#strict-frequency-guarantees)

## Turning a maximum-frequency bound into a runner-up bound

Let $a=mp_1$ and $b=mp_2$. Delete $a-b$ members containing the leading point $x$, choosing an inclusion-minimal one among the remaining members containing $x$ at each step. All its proper member subsets omit $x$, so their union cannot equal the deleted member. The remaining family has $M=m-a+b$ distinct sets and all degrees are at most $b$. It still has a nonempty union since $x$ occurs $b\ge1$ times. At any target size from 2 to $M$ we can then delete inclusion-minimal members, retaining union closure, a nonempty union and the same upper degree cap.

A strict maximum-frequency guarantee $p_*>\rho$ for all families up to $K$ now supplies a solver inequality whenever $2\le M\le K$. Namely $b>\rho M$, or $\rho a+(1-\rho)b>\rho m$. Through $m\le\lfloor e^{18}\rfloor$, the $4/9$ result gives the integer inequality $4a+5b\ge4m+1$. Here $a$ and $b$ are the actual two highest degrees. This inequality applies to ordinary families too.

* **The [159-set draft](../../research/finite159/README.md) gives at least three distinct columns of degree at least 79 in any counterexample.** Apply the deletion bound below at the third-largest degree $c=d_3$. Only the first two degrees can exceed $c$. Since $d_1+d_2<m$, at least $m-(d_1-c)-(d_2-c)\ge2c+1$ members survive with maximum degree at most $c$. Trimming to $2c+1$ produces a counterexample, so $2c+1\ge159$. In particular, $p_3<0.45$ forces **at least 176 sets**. [Earlier 151-set bound and degree corollary](../finite/universal-frontier/universal151/README.md#three-distinct-columns-of-degree-at-least-75)
* **A counterexample with $p_2<0.40$ needs at least 72,955,523 sets and 33 distinct points.** Even with $p_1$ arbitrarily close to one-half, its trimmed family has maximum relative frequency at most $b/M=p_2/(1-p_1+p_2)<4/9$. The strict $4/9$ certificate applies through $K=\lfloor e^{18}\rfloor=65,659,969$, so $M>K$. Trim further to exactly $K$. Some point must then have degree greater than $4K/9$, whence $b\ge29,182,209$. As $b<2m/5$, this yields the stated member bound. The cube-density inequality above with $p_2<2/5$ excludes all $n\le32$ at that size. [Exact frequency and rounding checks](strict_cutoffs.md)
* **The deletion works at any chosen integer cap $c\ge1$.** While a point has degree above $c$, delete a member minimal among those containing it. Each deletion reduces the sum of excesses $\sum_i(d_i-c)_+$ by at least one. At least $m-\sum_i(d_i-c)_+$ rows survive, all with degrees at most $c$. For $1\le c\le78$, retaining $2c+1$ rows would contradict the universal size bound. Thus $\sum_i(d_i-c)_+\ge m-2c$ for every family at these caps. At $m=159$, $c=78$ and all degrees at most 79, this forces at least three distinct points of degree 79. Norton and Sarvate proved the three-maxima assertion at the smallest counterexample size. [Norton and Sarvate](https://doi.org/10.1017/S1446788700034133) · [Exact small-ground deletion checks](check_runner_up.py)

An earlier calculation showed that any failure at 149 or 150 members would need at least five distinct columns of degree 74. Both sizes have since been excluded. The five-column argument records how to transfer constraints on maximal columns back from a stabilized family. [Models and proof of transfer](../finite/universal-frontier/universal147/higher/runner-up/README.md)

## Directional edges in a smallest counterexample

Write $d_2=mp_2$ and let $r_x$ count sets $A$ for which both $A$ and $A\cup\{x\}$ belong to the family and $x\notin A$. Projecting away $x$ leaves $m-r_x$ distinct sets. The degree of each remaining point $j$ is $d_j-b_j$, where $b_j$ counts the lower endpoints containing $j$. In a counterexample minimizing first $m$ and then $n$, this projection satisfies Frankl. Hence some $j$ has $2(d_j-b_j)\ge m-r_x$, giving $r_x\ge m-2d_2$.

The directional argument in the rank paper proves that a projected maximum can be chosen with $b_j\ge2$. It also identifies at least $r_x-b_j-1$ edges in direction $x$ surviving after deletion of the marks and empty set in the stabilized minimum. Consequently $r_x\ge m-2d_2+4$ and at least $m-2d_2+1$ of the edges survive. The other directions retain at least two each. At $m=149$, the caps $p_2<0.45$ and $p_2<0.40$ give respectively $d_2\le67$ and $d_2\le59$, forcing at least 19 and 35 full-family edges in the most frequent direction. These deductions use the smaller-projection property of a minimum. Compression can raise a column’s frequency, so a cap imposed after compression describes the stabilized representative. [Projection and surviving-edge proof](../finite/rank-entropy/rank.tex)
