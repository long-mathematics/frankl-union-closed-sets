# Balanced separators in the inclusion order

[Common weighting](README.md) · [Descent](../) · [Checks](check.py) · [Output](checked.txt)

**Research draft for independent review, 13 December 2026.** Let $F$ be a finite union-closed family of $m$ rows with nonempty union and maximum point frequency at most $b$. Form its comparability graph by joining two distinct rows when either contains the other. A balanced separator here is a set of $z$ rows whose removal leaves two nonempty **equal** groups, with no edge between groups. This concerns all inclusions, even those with intermediate rows.

Let $d$ be any positive universal frequency bound. Then
$$
           \boxed{\quad z=\Omega_{b,d}(m^{3-2b/d}).\quad}             \tag{1}
$$
Using the [ordered certificate](../../../../research/frequency/resampling/mixture/ordered/) with $d=0.40168055558$, subject to its independent verification, gives the exponents below.

| Hypothesis | Exponent rounded down |
| --- | ---: |
| $b\le 1/2$ | 0.5104595 |
| $b\le 0.425$ | 0.8838905 |

At the actual infimum $c$, a sequence with $b(F)\to c$ must have $\ln z/\ln m\to 1$ whenever the sizes go to infinity and balanced separators exist. A version for more groups follows in §3.

## 1. An exact finite test

If $U,V$ are two nonempty upper subsets of $F$, put $r=|U\cap V|\ge1$, $L=(\ln|U|+\ln|V|)/2>0$. Then
$$
 \max_i\frac{p_i(U)+p_i(V)}{2}
         \ge \frac{d}{2}\left(3-\frac{\ln r}{L}\right).             \tag{2}
$$
Indeed choose $U$ or $V$ with equal probabilities. The product of any two upper sets is exactly their intersection. The expected log size of the pair product is $(L+\ln r)/2$ and every further factor can only decrease the intersection. Use [the two-sided comparison (1)](README.md#1-a-comparison-for-independent-labels).

For the separator, write $a=(m-z)/2$ and take the two groups $A,B$ of size $a$. Let $U,V$ be their upward closures inside $F$. Then $U\cap V$ consists of removed rows, so both sizes are at least $a+r$ and $1\le r\le z$. Each point has at most $\lfloor bm\rfloor+r$ occurrences when we count both upper sets with multiplicity. Consequently
$$
 \boxed{\qquad
  \frac{\lfloor bm\rfloor+r}{2(a+r)}
       \ \ge\ \frac d2\left(3-\frac{\ln r}{\ln(a+r)}\right).
 \qquad}                                                          \tag{3}
$$
If $F$ contains the empty row, it too must be removed and lies in neither upward closure. Hence $1\le r\le z-1$ in this case.

For example, assuming the empty member, (3) and integrality give the following necessary bounds using the certified value above.

| Rows | Degree cap | Lower bound on $z$ |
| ---: | ---: | ---: |
| 401 | 200 | 13 |
| 501 | 250 | 15 |
| 1,001 | 500 | 21 |

The [exact checks](checked.txt) also test smaller degree caps to illustrate how (3) changes. These smaller caps can already be excluded in these sizes by [finite frequency estimates](../../../../research/finite203/companions/Frankl-shifted-frequency.md). Surviving (3) does not establish existence. The [checker](check.py) uses rational log bounds, tests every admissible $r$ at each smaller $z$ and exhibits a numerical $r$ that passes the test at the first surviving size.

## 2. Asymptotics

It suffices to consider $\alpha=3-2b/d>0$. Since $b\ge d$ we have $\alpha\le1$. If $z\ge m/2$ the conclusion holds. Otherwise $a>m/4$ and (3) implies
$$
 \ln z\ge \alpha\ln(m/4)-C_{b,d}\frac{z}{m}\ln m
$$
for $m\ge4$. Indeed the left side of (3) is at most $(bm+z)/(m-z)\le b+2(1+b)z/m$, and $a+r\le m$. For $\alpha<1$ we may assume $z\le m^\alpha$, so the error tends to zero, giving (1).

At $\alpha=1$ the displayed inequality alone gives $\ln z/\ln m\to1$, which is enough for the limiting assertion. A linear bound at this endpoint needs an additional argument. By [strict descent](../#2-one-deficient-point), $b(F)=d$ implies $d=c=1/2$. By [the equality classification](../#4-what-equality-at-half-would-mean) this makes $F$ a cube after repeated columns are identified. On the uniform cube increasing events are nonnegatively correlated, by conditioning on one bit and inducting since both conditional means increase with that bit. Apply this to $U,V$ to get $rm\ge |U||V|\ge(a+r)^2$. Hence $a\le\sqrt{rm}-r\le m/4$ and **$z\ge m/2$**. Equality occurs in a cube of dimension at least two by deleting the rows agreeing on two specified bits and grouping the rest by their value on the first bit.

For a sequence with $b(F)\to c$, take $d=c$ directly in (3). Either $z$ is at least a fixed fraction of $m$ along a subsequence or $z/m\to0$ along a subsequence. In the latter case (3) gives $\ln z/\ln m\to1$ as well. This proves the stated limit.

## 3. Several groups

If deleting $z$ rows leaves $k\ge2$ equal nonempty groups of size $a=(m-z)/k$ with no comparable rows across different groups, take their $k$ upward closures $U_i$ and draw one uniformly. Put $L=k^{-1}\sum_i \ln|U_i|$. Each mixed intersection has size at most $z$. In the sum of the $k$ degrees of a given point each removed row is counted at most $k$ times and each surviving row exactly once if it contains that point. Thus
$$
 \frac{bm+(k-1)z}{m-z}
  \ \ge\ \max_j\frac1k\sum_i p_j(U_i)
  \ \ge\ d\left[1+\left(1-\frac1k\right)
                    \left(1-\frac{\ln z}{L}\right)\right]
$$
when $z<a$. The second inequality follows by using the bound $L/k+(1-1/k)\ln z$ on the mean log intersection. For fixed $k$ and $b>d$ this gives
$$
               z=\Omega_{k,b,d}
    \left(m^{\,1-\frac{k}{k-1}(b/d-1)}\right)
$$
by the same estimates. One can use corresponding unequal probabilities for groups of different sizes.
