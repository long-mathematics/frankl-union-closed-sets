# Sharp local frequencies for a prescribed core

[Union matching](README.md) · [Local counts](../../research/frequency/local-counts/) · [Decision trees](../decision-trees/) · [Exact checks](checked.txt)

**Research draft, 12 December 2026.** Let $C$ be a nonempty set of $c$ points. Prescribe any nonempty list of sets $C\cup H_e$, where $H_e\subseteq S$ and $S$ is disjoint from $C$. A uniformly random subset of $S$ contains at least one $H_e$ with probability
$$
 s=2^{-|S|}|\{Y\subseteq S:H_e\subseteq Y\text{ for some }e\}|.
$$
The remainders may overlap arbitrarily. The empty remainder is allowed.

**Theorem.** In any finite union-closed family $F$ containing these sets, write $p_i$ for the frequency of point $i$. Then
$$
 \boxed{\displaystyle
 \frac1c\sum_{i\in C}p_i\ \ge\
 b_c(s):=\min_{0\le j<c}
       \frac{2^j j/(2c)+s}{2^j+s}.}
 \tag{1}
$$
This bound on the average is attained on $C\cup S$. It is also the sharp **infimum of the maximum** over the $c$ designated points if extra points are permitted. The same lower bound applies separately at each fixed occupied trace outside $C\cup S$.

In particular for $c=1$ and $c=2$ the answer is $s/(1+s)$. For $c=3$ it is the smaller of $s/(1+s)$ and $(1/3+s)/(2+s)$. For a one-point core the lower bound follows also from the earlier [cardinality estimate](../../research/full-conjecture/union-products/splits.md#1-an-expansion-estimate-for-arbitrary-set-families). The [coefficient estimates](README.md#4-inequalities-on-traces-of-a-union-closed-family) retain the individual exterior intervals.

## 1. An inequality on one fibre

For $0\le p\le b_c(1)$ define
$$
 g_c(p)=\min_{0\le j<c}2^j(j/(2c)-p).
$$
We claim that every nonempty union-closed family $D$ on $C$ satisfies
$$
 \sum_{A\in D}(|A|/c-p)\ \ge\
          g_c(p)+(1-p)\mathbf1_{C\in D}.                            \tag{2}
$$
Here $b_c(1)\le1/2$ by taking $j=0$.

First recall a piecewise linear lower bound on the total size of a union-closed family of $m$ members on any ground. For $2^k\le m\le2^{k+1}$ it is
$$
             \sum_{A\in D}|A|\ \ge\ (k+2)m/2-2^k.                     \tag{3}
$$
For completeness take the [disjoint intervals from a decision tree](../decision-trees/README.md#2-matching-omissions-to-larger-rows). Their lengths in bits are $l_A=|A|+|S_A|$, with $S_A$ the marked omissions. Disjointness gives $\sum_A2^{-l_A}\le1$, and matching marks upwards gives $\sum_A |S_A|\le\sum_A |A|$. For integer $l$ the inequality $l\ge k+2-2^{k+1-l}$ follows by comparing the two sides at consecutive integers, with equality at $k,k+1$. Summing gives (3).

The right side of (3) interpolates the values $j2^{j-1}$ at powers of two. Subtracting $pm$ after dividing by $c$ therefore gives a bound of $g_c(p)$, since the additional endpoint $j=c$ has nonnegative score. This proves (2) without the top.

If $C\in D$ and $m\le2^{c-1}$, use [Balla, Bollobás and Eccles, Theorem 12](https://www.igorballa.com/nov-30-UC.pdf). The total size is at least $c+f(m-1)$, where $f(u)$ is the smallest total size of a union-closed family of $u$ members. The previous bound applies to this minimum on $m-1$ members, giving (2). For $m=1$ use $g_c(p)\le0$ directly. Deleting the top of $D$ need not preserve closure. The extremal theorem justifies the numerical comparison.

For $c\ge5$ and $m>2^{c-1}$, taking $j=2$ gives $cp\le(c+4)/5$. By (3), the mean size is at least $(c-1)/2$, and
$$
 2^{c-1}\big((c-1)/2-cp\big)\ \ge\ c(1-p).
$$
Indeed it suffices to take $cp=(c+4)/5$, when the inequality becomes $2^{c-1}(3c-13)\ge8c-8$. It holds at $c=5$ and persists by doubling the left side or more. This proves (2) since $g_c(p)\le0$.

For $1\le c\le4$ the [integer checker](check.py) verifies (2) even for $0\le p\le1/2$. The lower envelope defining $g_c$ changes slope only at the intersections of consecutive lines, at $p=(j+2)/(2c)$ for indices $j,j+1$. Indeed the consecutive differences change sign there in order. Checking all $p=l/(2c)$ for integers $0\le l\le c$ suffices. The small cases of the theorem are independent of the external extremal result.

## 2. Counting fibres containing the core

Fix an occupied trace outside $C\cup S$. Let $W$ consist of the distinct projections onto $S$, and for $y\in W$ let $D_y$ be the family of possible subsets of $C$ there. Every $D_y$ is nonempty and union-closed. The number with $C\in D_y$ is at least $s|W|$ by the [trace inequality](README.md#4-inequalities-on-traces-of-a-union-closed-family).

Set $p=b_c(s)$. Each fraction defining $b_c$ is increasing in $s$, so $p\le b_c(1)$. The choice of $p$ gives $g_c(p)+s(1-p)=0$. Summing (2) over $y$ now gives nonnegative total score. This proves (1) on the trace, and adding the scores proves it on $F$.

## 3. Sharpness

Choose a minimizing $j$ in (1) and a fixed $j$-subset $J$ of $C$. On every subset $Y$ of $S$ allow all core patterns in $2^J$. Also allow the full core when $Y$ contains at least one $H_e$. This family is union-closed because the last condition persists upwards. It contains all prescribed rows. There are $2^j+s$ rows per exterior subset on average, and their total core size per exterior subset averages $2^jj/2+cs$. Thus equality holds in (1).

For the infimum of the maximum, use equally many copies of this construction for each cyclic relabelling of $C$, with labels on $S$ unchanged. Use a separate tag for each copy. Put each copy on the trace containing all tags but its own. On the empty tag trace put the union-closed family generated by the prescribed rows and the empty set. On the full tag trace put the whole cube on $C\cup S$. With at least two tags this is union-closed, since the bottom layer is contained in every copy and distinct intermediate traces unite to the full trace. Increasing the number of copies makes every core frequency tend to (1). Exterior points can be abundant.

## 4. A bound on the number of small sets through a point

Let $a_c=b_c(1)$, the least possible mean point frequency when the full $c$-set is present, by (1) and §3. If every point of $C$ has frequency at most $p<a_c$, then
$$
 s\ \le\ \theta_c(p)=
 \frac{\max_{0\le j<c}2^j(p-j/(2c))}{1-p}<1 .                       \tag{4}
$$
For instance, at $p=17/40$, $\theta_1=\theta_2=17/23$ and $\theta_3=62/69$. If $t$ of the remainders are disjoint and all have size $l\ge1$, then $1-(1-2^{-l})^t\le s$. Thus $t$ is bounded in terms of $p,c,l$.

**Degree theorem.** Suppose $a_d<p<a_{d-1}$, and fix $k\ge d$. On $n$ designated points of frequency at most $p$, the largest possible number of $k$-sets through a single designated point, using only designated points, is of order
$$
                  n^{\lfloor k/d\rfloor-1}.
$$
In particular for $p=0.425$ there is a bound independent of $n$ for each $4\le k\le7$.

Start at the given point and grow a set $C$ one point at a time. As long as $1\le c<d$, the remainders of the $k$-sets containing $C$ have bounded matching number by (4) and monotonicity of $a_c$. A maximal disjoint list therefore has a bounded union meeting every remainder. Branch by adding one point from this union to $C$. After $d-1$ steps we have a bounded list of $d$-sets, one contained in every $k$-set under consideration. For each such $d$-set, (7) of the [local counting theorem](../../research/frequency/local-counts/README.md#4-counting-by-removing-groups-of-s1-points) applies with this fixed background, $s$ there equal to $d-1$, entropy gap zero, and remaining size $k-d$. This gives the upper bound. For the lower bound, in the [product construction](../../research/frequency/local-counts/README.md#5-a-matching-construction) choose the first block to contain the designated point and vary one block in each of the other groups.

This result is local. In a family whose every point has frequency below $0.425$ it would apply on the entire ground, but we have not ruled out such families.
