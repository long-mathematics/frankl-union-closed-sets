# Reading the vertices in random order

[Restriction results](../../../../restrictions/README.md) · [Previous argument](../README.md) · [Rational checker](check.py) · [Certificates](bases.txt) · [Output](checked.txt)

Research draft for independent review · 12 December 2026

**Update.** [Grouping the comparable generators](../pendants/) also settles the degree-one case.

**Theorem.** Let a finite union-closed family include the empty set and have nonempty union. Restrict to all rows contained in a fixed set of points, retaining at least half the rows. Suppose each point of the restriction belongs to at most two generators, and every generator without a private point meets at least **two** other generators. Then some point occurs in at least half the whole family.

In particular this holds whenever the restriction has generator degree at most two and its nonempty union-irreducible generators form an antichain. Indeed, without a private point a generator with just one neighbor is contained in it. The result covers cycles of arbitrary length. It removes the density condition in the [strict half theorem](../../../../restrictions/degree-two/README.md) in the antichain case.

## 1. The local inequalities

Use the notation and reduction of [Sections 1 and 2 of the previous argument](../README.md#1-what-to-prove-for-one-component), including equations (1)–(6). Those steps require only that each generator have a private point or at least two neighbors. For clarity, vertices are generators, edges mean nonempty intersection, and marked vertices have private points. A strict counterexample gives a connected component of at least two vertices. A uniform union in this component is equivalent to a uniform set $S$ of vertices in which each unmarked vertex has a neighbor in $S$. The vertices in $S$ index the generators **not** contained in the row. Write $l$ for the number of possible states $S$.

Write $s_v=\Pr(v\in S)$, $b_v$ for the probability that removing a present $v$ is impossible, and $D_v$ for the probability that inserting an absent $v$ is impossible. The leaf event at $v$ means that $v$ is present, unmarked and has exactly one present neighbor. Write $\ell_v$ for its probability. A blocked vertex, counted by $b_v$, sends one unit shared equally among the leaves pointing to it. Write $a_v$ for the mean amount received at $v$. In particular $a_v\le\ell_v$.

At an edge $vw$ put $s=s_v,\ u=s_w,\ q=\Pr(v,w\in S)$, and let $r,t$ be the minimum omission probabilities for the parts of $G_v,G_w$ outside the intersection. Both parts are nonempty. Recall

$$
 q\le s\le2q,\quad s/2\le r\le s,\quad b_v=2s-1+D_v\ge\max(0,2q-u).
$$

There are positive conditional entropies $H_v$ satisfying the following inequalities for $x+y=1$, $x,y\ge0$, $\phi(x)=-x\log_2 x$, $\phi(0)=0$.

$$
 \begin{aligned}
 H_v&>-\log_2\min(q,r),\qquad H_w>-\log_2\min(q,t),\\
 xH_v+yH_w&>-\log_2 q+(1-t)\phi(x)+(1-r)\phi(y),\\
 \sum_v\gamma_vH_v&\le\log_2 l
 \quad\text{for all }\gamma_v\ge0,\ \gamma_v+\gamma_w\le1\quad(vw\text{ an edge}).
 \end{aligned} \tag{1}
$$

## 2. Forced bits

Put $d_v=\deg(v)$, $k=3/2$, and define

$$
 F_v=1+k(a_v-b_v)-\frac{D_v+a_v}{d_v+1}.
$$

We claim $\sum_v F_v\ge\log_2 l$. Read the bits of $S$ in an independent uniformly random order. Each bit in the chain rule costs at most one bit of entropy, and costs zero whenever its predecessors determine it.

* In a state counted by $D_v$, vertex $v$ is unmarked and none of its neighbors are present. When all of them have already been read, $v$ must be absent. This saves $D_v/(d_v+1)$ in expectation.
* If a leaf $v$ points to $w$, and $v$ and all its neighbors other than $w$ have already been read, $w$ must be present. The order event has probability $1/(d_v+1)$. For each blocked $w$ count this saving for each of its leaves with the share sent by $w$ in that state. If several witnesses work, their shares sum to at most one. The savings over the leaves have mean $\sum_v a_v/(d_v+1)$.

No bit is forced both present and absent. By the chain rule $H(S)=\log_2 l$ is at most the number of vertices minus these savings. The claim follows since the transfers sum to zero.

## 3. Two kinds of vertex

**Type 2.** Suppose $v$ is unmarked and of degree two. Its neighbors are $w,j$. Four constraints and the resulting upper bound are

$$
 \begin{gathered}
 2r\ge 2s-q,\qquad r\ge 2(s-q),\qquad D_v\le s-q,\qquad D_v\le s-r,\\
 F_v\le1+k(1-2s-D_v)+(k-1/3)((2s-q-r)/2+D_v)-D_v/3. \tag{2}
 \end{gathered}
$$

Indeed $r=\Pr(v,j\in S)$. With $v$ present, the traces $\{w\},\{j\},\{w,j\}$ on its neighbors have probabilities $s-r,s-q,q+r-s$ respectively, without conditioning. Either singleton count is at most the last count by insertion of the missing neighbor. Each is at least $D_v$ by inserting $v$ and that neighbor simultaneously into a state counted by $D_v$. Also $\ell_v=2s-q-r$. Use $a_v\le\ell_v/2+D_v$ by the [single leaf count](../README.md#2-counting-on-the-graph).

**Type 3.** This includes all marked vertices and all other unmarked vertices. Then

$$
 F_v\le 1+\min\left\{
 k(1-2s)+\tfrac38(2s-q-r),\
 -k\max(0,2q-u)+\tfrac58(2s-q-r)\right\}. \tag{3}
$$

This follows at once for a marked vertex since $a_v=0$. Otherwise write $d=d_v\ge3$. Use $a_v\le(\ell_v+dD_v)/2$ in $F_v$. The resulting coefficient of $D_v$ is $(k-1/(d+1))d/2-k-1/(d+1)\ge0$. So substituting $D_v\le\ell_v/d$ yields

$$
 F_v\le1+k(1-2s)+(k-(k+1)/d)\ell_v .
$$

Alternatively use $a_v\le\ell_v$ and $b_v\ge\max(0,2q-u)$, with leaf coefficient $k-1/(d+1)$. The [leaf injections](../README.md#2-counting-on-the-graph) give $\ell_v\le c_d(2s-q-r)$ where $c_3=1/2$ and $c_d=(d-1)/(2^{d-1}-1)$ for $d\ge4$. Multiplying by $c_d$ gives at most $3/8$ and $5/8$ respectively. For $d\ge6$ use $c_d\le5/31$ and both coefficients at most $3/2$.

## 4. Allocating entropy

Put $\gamma_v=\max(0,F_v)/H_v$. For $m=\min(q,r)$ we have $F_v\le-\log_2 m$. Type 3 follows from [the previous single bound](../README.md#3-assigning-entropy-to-the-vertices) since (3) is stronger than using (8) there with the initial entropy set to one. For type 2, (2) gives
$$
 F_v\le \tfrac52-\tfrac{11}6s-\tfrac7{12}(q+r)-\tfrac23D_v .
$$
Using $D_v\ge0$ gives $F_v\le1+3(1/2-m)$. Using $D_v\ge1-2s$ instead gives $F_v\le1+\tfrac53(1/2-m)$. Their minimum lies below or on the tangent to $-\log_2 m$ at $1/2$. Thus $\gamma_v<1$.

For an edge with $F_v,F_w>0$ it suffices to prove
$$
 \left(\sqrt{x F_v}+\sqrt{y F_w}\right)^2<xH_v+yH_w
 \qquad (x,y\ge0,\quad x+y=1).
 \tag{4}
$$
Indeed set $x:y=F_v/H_v^2:F_w/H_w^2$. Then $(\gamma_v+\gamma_w)^2<\gamma_v+\gamma_w$. This gives strict feasibility on every edge. Scaling the weights up slightly now contradicts (1), since $\sum_v\gamma_v H_v\ge\sum_v F_v\ge\log_2 l>0$.

## 5. Rational proof of (4)

By exchange of vertices use $x\in[1/2,1]$, testing all four ordered pairs of types. On each interval in [bases.txt](bases.txt) use its parameter $\tau>0$. Young's inequality gives the affine upper bound $x(1+\tau)F_v+y(1+1/\tau)F_w$. It suffices to compare it with $J=xH_v+yH_w$ at both endpoints of the interval.

All comparisons use nonnegative linear combinations. In [check.py](check.py), the local rows are the elementary bounds of Section 1, nonnegativity of $F_v,F_w$ in this case, and (2) or (3) at each vertex. Then come the equality $J=xH_v+yH_w$ used in one direction and lower bounds from (1), using tangents to $-\log_2 z$ at multiples of $1/20$ from $1/4$ to $3/4$. Natural logs on $[1,2]$ use ten terms of the series for $2\operatorname{arctanh}((z-1)/(z+1))$ and a geometric upper bound for the tail. The directions of rounding weaken all rows.

A certificate line gives the two types, the two endpoints and $\tau$ in hundredths, and two lists of zero-based row numbers. For each endpoint the checker uses rational elimination to express the difference between $J$ and the affine upper bound as a nonnegative combination of the listed forms plus a strictly positive constant. It checks the identity again by subtraction. The smallest constant exceeds 0.0037. Only Python 3.10 or later and its standard library are needed for replay.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The unmarked vertices of degree one are outside the argument. They can occur when the generators are comparable.
