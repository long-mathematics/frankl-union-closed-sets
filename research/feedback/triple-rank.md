# A size bound at height seven when a triple is present

Research draft for independent review · 12 December 2026 · [Triple support](triple-support.md) · [Height overview](../height/README.md) · [Exact checks](triple_rank_checks.txt)

**Update.** A [second count using lines](triple-lines.md) reduces the following bounds to 20,737 members and 303 distinct nonzero columns.

**Theorem.** Suppose a strict counterexample to Frankl's conjecture has nonempty height at most seven and contains a three-element member. It has at most **129,457 members** and at most **1,882 distinct nonzero incidence columns**. In particular its size is below $2^{17}$.

The [general height-seven argument](../full-conjecture/entropy-cubes/collision.md) gives fewer than $2^{80}$ nonempty members. Here a triple lets us work with intersections of rank at most three. We use the degree bounds both on the whole exterior of the triple and inside a largest row of this intersection family. The resulting finite range is still large. The proof does not exclude triples at height seven.

## 1. Reduction to a family of rank at most three

Identify equal columns, discard unused points and include the empty member. These operations preserve strict failure and cannot increase nonempty height. A triple stays a triple since a singleton or pair would give abundance. Write $m$ for the resulting family size, $S$ for the triple and $e$ for the number of exterior points. We use the following results from the repository.

* The [fourteen-point exclusion](../../entropy/finite/fourteen/README.md) gives $e\ge12$.
* Let $H$ be the **nonempty** members disjoint from $S$, and $N=|H|$. By the [chain argument](triple-support.md#returning-to-height-seven), $H$ has height four and covers the entire exterior.
* Let $u$ be the minimum over exterior points of the number of members of $H$ omitting the point. The [affine omission bound](../../entropy/finite/fifteen/avoidance/README.md#omission-bounds-in-larger-dimensions) and the [proportional bound](triple-support.md#a-proportional-omission-bound) give
$$
                23u\ge22e+30,\qquad N+1\le13u-19 . \tag{1}
$$

Take complements of $H$ on the exterior and identify equal columns **locally**, keeping one representative per class. Write $V$ for the $r$ representatives and $\mathcal G$ for the resulting $N$ rows. No column is constant by (1) and coverage. We have $r\le e$, and $\mathcal G$ is intersection-closed with empty bottom and maximum rank three, counting strict steps from the bottom. Write $q_x$ for the number of rows containing $x$. Then $\min_{x\in V}q_x=u$. We keep all original exterior coordinates when forming unions in the original family.

A rank-one row has size one since equal columns were identified. Distinct rank-two rows (called lines) meet in at most one point. A line of size $l$ has at most $1+r-l$ supersets including itself, since strict supersets have disjoint increments.

## 2. Costs of traces on the triple

For each occupied exterior base $K$ let $L_K$ consist of the traces on $S$ occurring over it. Put
$$
 w=|L_K|,\qquad W=\sum_{A\in L_K}(2|A|-3).
$$
Every trace family contains $S$ and is union-closed. It is called pure if it includes the empty trace. The pure bases are the $N$ members of $H$ and the empty base. For a nonempty subset of representatives write $z$ for the fraction of them omitted by $K$. On a pure nonempty base this is the relative size of the intersection with the corresponding row of $\mathcal G$. On the empty base $z=1$, $w=2$, $W=0$.

Summed over **all** occupied bases, $W$ has sum at most $-3$ by the three degree bounds on $S$. Likewise $w(1-2z)$ has sum at most $-1$ by averaging the other selected degree bounds. We use two costs
$$
                P=7W+3w(1-2z),\qquad Q=2W+w(1-2z).
$$
Their sums are at most $-24$ and $-7$ respectively. The following local inequalities are [checked](check_triple_rank.py) on the 90 possible trace families by linearity between endpoints.

| Base | $P$ | $Q$ |
|---|---:|---:|
| Pure, $0\le z\le1/2$ | $\ge2-18z$ | $\ge1-6z$ |
| Pure, any $z$ | $\ge-24$ | $\ge-8$ |
| Impure, any $z$ | $\ge0$ | $\ge0$ except as below |

The **exception** for $Q$ requires all seven nonempty traces and $z>13/14$, when $Q=13-14z$. Thus one cannot simply use $Q$ everywhere. At a pure base having all eight traces the excess of $P$ over $2-18z$ is $22-30z$.

We will also use
$$
                         m\le72u-71 . \tag{2}
$$
Choose a single representative with $q_x=u$. The cost $21W+8w(1-2z)-w$ is nonnegative on impure bases and on pure bases containing $x$. It is at least $-72$ on the $u$ nonempty pure bases omitting $x$. The empty base contributes $-18$, offset by $+56$ from the pure base consisting of the entire exterior, where all eight traces occur by the [full cube above the disjoint members](triple-support.md#pure-and-impure-bases). The total is at most $-71-m$, proving (2).

We prove $u<1800$. Then (1) and (2) give the stated bounds. Suppose henceforth that $u\ge1800$, and put
$$
             b=u-1,\qquad x=r/b,\qquad b_0=1799 .
$$
Then $b\ge b_0$, $N\le13b$ and $x\le e/b<23/22$.

## 3. Counts of generating triples

A nonempty subset inside a row generates the intersection of all rows containing it. Each row of size $s\ge3$ is generated by at least $\binom{s-1}2$ triples. To see this, let $l$ be the largest size of a proper subrow. Distinct maximal proper subrows meet in at most one point by rank. Hence the number of triples not generating the row is at most $\binom s2(\max(l,2)-2)/3$, by counting pairs inside maximal proper subrows. This gives at least
$$
                     s(s-1)(s-\max(l,2))/6 \tag{3}
$$
generating triples. It suffices if $s-\max(l,2)\ge3$ or $l\le2$. For $l\ge3$ and $s-l\le2$, take two points of a largest proper subrow and one outside it. There are $(s-l)\binom l2\ge\binom{s-1}2$ choices, each generating the row.

We have $r\ge358$. Indeed over a singleton closure every containing row needs at most two further generators by rank, giving $u\le1+\binom r2$, excluding $r\le60$. Put $S_1=\sum_{Y\in\mathcal G}|Y|\ge ru$. Summing the triple count, each generating triple counts at most once. Thus
$$
  S_1\le 2N+\sqrt{2N\binom r3}
        \le26u+\sqrt{13ur^3/3}
$$
by Cauchy applied to $(|Y|-2)_+$. For $61\le r\le357$, the [arithmetic check](check_triple_rank.py) gives $13r^3<3\cdot1800(r-26)^2$, a contradiction.

Here is an additional restriction when $x<1$. For a line of size $l$ at most $r$ rows contain it and every other row meets it in at most one point. Thus $l(u-r)\le N$, so $l\le L=13/(1-x)$. All proper subrows have size at most $L$, because they have rank at most two. Sum (3) using the convex function $s(s-1)(s-L)_+$ on $s\ge0$. If $r/13>L$, the mean size is at least $ru/N\ge r/13$. Jensen gives
$$
 r^3\ge N(ru/N)^3(1-13/r)(1-13L/r).
$$
Consequently, whether or not $r/13>L$,
$$
                (1-13/r)(1-13L/r)\le169/u . \tag{4}
$$

## 4. Forcing full traces at singleton rows

For $i\in V$ let $J_i$ be the intersection of the rows containing $i$. These $r$ singleton closures are distinct, and have rank at most two since $q_i>1$. At most 26 have rank two. If 27 did, any two of them would have at most one common superset, giving at least $27u-\binom{27}2>13u$ rows by the first two terms of inclusion-exclusion. In particular $\sum_i |J_i|\le27r$.

Call a singleton row $\{i\}$ of $\mathcal G$ full if the corresponding base in $H$ has all eight traces. An impure base with all seven nonempty traces that omits $i$ forces such a full row whenever $J_i=\{i\}$ and $i$ has no local twin. Indeed, in that case the corresponding pure base consists of the whole exterior except $i$. Join it with the seven members over the impure base. These unions retain all seven traces at the pure base. At most $e-r$ representatives have local twins.

Let $A$ be a largest row of $\mathcal G$, of size $t$. We first average the costs over the entire representative set. If $t/r\le1/2$, either of the following bounds applies according to whether there is an impure exception for $Q$.

* Without an exception, summing $Q$ gives $S_1\ge Nr/6$. Indeed the empty base costs $-2$ and the total is at most $-7$.
* With an exception, more than $13r/14$ representatives are omitted there. Thus the number $F$ of full singleton rows satisfies
$$
       F/b\ge R(x):=\max(0,27x/14-23/22-26/b_0).
$$
  Use $P$ instead. Each full singleton adds $22-30/r\ge18$ above the affine lower bound. The empty base costs $-6$, and the total is at most $-24$. Thus $S_1\ge r(N/9+F)$.

On the other hand $S_1\le(N-r)t+27r$ by removing the singleton closures. Since $r>27\cdot9$, the resulting lower bounds on $t/r$ decrease with $N$ for fixed $F$ and $r$. Use $N\le13b$ and $27/b\le27/b_0$. We conclude
$$
 \frac tr\ge T(x):=\max\left(\frac19,\min\left\{
 \frac{13/6-27/b_0}{13-x},
 \frac{13/9+R(x)-27/b_0}{13-x}
                         \right\}\right). \tag{5}
$$
The separate bound $t/r\ge1/9$ follows already from $P$. The right side of (5) is less than $1/2$, so (5) holds also when $t/r>1/2$.

## 5. Intersections with a largest row

Write $D=r-t+1$. We use the checked numerical consequence of (4) and (5)
$$
                         t(1-D/b)>26 . \tag{6}
$$
The interval calculation for this and the last step is given in Section 6.

Every intersection of $A$ with a different row has size at most $t/2$. Otherwise that intersection is a line $M$ since $t>30$. Apart from $A$, at most $D$ rows contain $M$. Indeed, besides $M$ itself, the other such rows have disjoint nonempty increments outside $A$. All other rows meet $M$ in at most one point. Count incidences on $M$ excluding $A$ to get $|M|(b-D)\le N-1\le13b$, impossible by (6).

For each $i\in A$, $J_i$ is a singleton. A rank-two $J_i$ would have at most $D$ supersets besides $A$ by the same argument, contradicting (6). Here $J_i=A$ itself is impossible since $A$ is maximal. Put
$$
                  B=N-1,\qquad a=\frac1t\sum_{i\in A}(q_i-1)\ge b .
$$
Average the trace costs using just the points in $A$. The $B$ rows other than $A$ have $z\le1/2$ and their $z$ sum to $a$. The bottom row among them has all eight traces and $z=0$, contributing an excess of $7$ for $Q$ or $22$ for $P$ over the respective affine lower bounds.

If there is no impure exception for this average, the sum of $Q$ is at least $B-6a+7-8-2$, where $-8$ allows for $A$ and $-2$ for the empty base. Hence $B\le6a$. If there is an exception, it forces at least $13t/14-(e-r)$ full singleton rows in $A$. Each gives excess $22-30/t>20$ for $P$. Writing $F_A$ for their number, the sum of $P$ is at least $2B-18a+22+20F_A-24-6$. Thus
$$
 B\le ca-10bR_A,\qquad
 (c,R_A)=
 \begin{cases}
 (6,0)&\text{without an exception},\\
 (9,\max(0,13T(x)x/14+x-23/22))&\text{with an exception}.
 \end{cases} \tag{7}
$$

Remove all $r$ singleton closures from the $B$ rows. Each meets $A$ in at most one point. This follows from the singleton conclusion inside $A$, and outside $A$ the intersection is proper in a row of rank at most two. Write $a'$ for the new average occurrence count on $A$. Then $a'\ge a-r/t\ge a-9$.

Each remaining row gives a trace on $A$. Two different traces meet in at most one point. Any trace of size at least two occurs at most $D$ times by the argument for $M$. Count ordered pairs of rows with a distinguished point of $A$ common to both. The different traces cost at most $(B-r)^2$ in total. Equal traces of size at most one are covered by the same bound, allowing one per ordered pair. On equal larger traces the total count is at most $Dta'$ since there are at most $D$ choices for the second row at each incidence of the first. Cauchy's inequality gives
$$
                      t(a')^2\le (B-r)^2+Dta' .
$$
By (6), $b-D>26b/t>9$, using $t/b\le x<23/22$. Thus the left side after subtracting $Dta'$ increases for $a'\ge a-9$. With $p=b/a\in(0,1]$, (7) implies
$$
 t(1-9/b_0)\big(1-p(x(1-T(x))+10/b_0)\big)
                  \le (c-p(x+10R_A))^2 . \tag{8}
$$
Indeed the second factor bounds $(a-9-D)/a$ from below, and $(B-r)/a$ lies between zero and the unsquared right side.

## 6. Closing the inequalities

Split $0\le x<23/22$ into the 1,046 covering intervals $[y,Y]=[j/1000,(j+1)/1000]$. Put $r_0=\max(358,b_0 y)$. Discard an interval if $Y<1$ and
$$
             (1-13/r_0)(1-169/((1-Y)r_0))>169/1800.
$$
Both factors are then positive and (4) fails throughout. In each remaining interval set $T_0=T(y)$ and $t_0=r_0 T_0$. The functions $T,R_A$ in each case are nondecreasing. The [rational checker](check_triple_rank.py) verifies
$$
                  t_0(1-Y(1-T_0)-1/b_0)>26 ,
$$
which proves (6). Finally in (8) use $t_0$ for $t$, $Y(1-T_0)$ for $x(1-T(x))$, and $y+10R_A(y)$ in the right side. The right side before squaring is positive even at $p=1$. At **both** $p=0,1$ the weakened left side exceeds the enlarged right side, with positive left factors. Their difference is concave in $p$, proving the strict inequality throughout. Thus (8) is impossible. This proves $u<1800$ and the theorem.

## Verification and scope

Run `python3 -IB check_triple_rank.py | diff -u triple_rank_checks.txt -` here. The [output](triple_rank_checks.txt) records the 90 trace families, 1,046 interval tests and checks of the generating triple and intersection counts on 2,306 small reduced systems with bottom and rank at most three. The argument also depends on the cited earlier results, in particular the affine omission bound on the original exterior before local identification. The script does not verify those dependencies or enumerate all remaining cases.

The proof actually needs only that the nonempty members disjoint from the triple cover its exterior and have height at most four, in addition to strict failure. Height seven implies these conditions. The general case without a triple and the smaller sizes with a triple remain open. The draft and checker were prepared with AI assistance and need independent review.
