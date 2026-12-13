# Entropy and the distribution of small members

[Sharp rank bounds](../ranks/) · [Omission witnesses](../) · [Projection capacities](../../../research/full-conjecture/union-products/rate-equivalence.md) · [Exact checks](check.py) · [Output](checked.txt)

**Research draft for independent review, 13 December 2026.** A weighted version of [Reimer's average size theorem](https://doi.org/10.1017/S0963548302005230) holds at every $0<z<1$. For every nonempty finite union-closed family $F$ with $m$ rows,

$$
 \boxed{\displaystyle \sum_{A\in F}z^{|A|}\le m^{\log_2(1+z)}.}          \tag{1}
$$

Equality at any such $z$ holds only for the full cube on the used points. The [rank theorem](../ranks/) gives exact maxima for every integer $m$. Here the emphasis is on **arbitrary laws and projections**. We divide the entropy between the points so that the same division works for rows and their omission witnesses. This yields a version of (1) with different weights on different points and an inequality for the entropy cost of a projection.

## 1. A short proof and an integer refinement

Use base-two logs. For every $A\in F$ choose its [canonical omission witness](../ranks/#2-a-joint-bound-for-rows-and-their-omission-witnesses) $R_A$, using any one order of the points $V$. The largest row avoiding $R_A$ is $A$, and $K=\{R_A:A\in F\}$ is a downset of size $m$. The intervals $[A,V\setminus R_A]$ are disjoint since each set in such an interval has $A$ as its largest contained row.

Write $q=z/(1+z)$ and $u=\log z/\log q\in(0,1)$. The total probability of those disjoint intervals for independent bits of probability $q$ is at most one. Hölder's inequality now gives
$$
\begin{aligned}
 \sum_A z^{|A|}
 &=\sum_A\big(q^{|A|}(1-q)^{|R_A|}\big)^u
               \big(z^{-|R_A|}\big)^{1-u}\\
 &\le \left(\sum_{R\in K}z^{-|R|}\right)^{1-u}
 \le \left(\sum_{j=0}^{m-1}z^{-\nu(j)}\right)^{1-u},
 \qquad 1-u=\frac{\log(1+z)}{\log(1+1/z)} .                         \tag{2}
\end{aligned}
$$
The last step uses the [downset comparison](../ranks/#3-a-comparison-for-downsets), with $\nu(j)$ the number of ones in $j$.

For a downset $K$ and $v>1$, put $\lambda=\log(1+v)$. Then
$$
 \sum_{R\in K}v^{|R|}\le |K|^\lambda .
$$
Split at a used point, with section sizes $a\ge b>0$. By induction it suffices to show $1+v x^\lambda\le(1+x)^\lambda$ at $x=b/a$. This follows since $((1+x)^\lambda-1)/x^\lambda$ decreases strictly to $v$ on $(0,1]$. The base is $\{\varnothing\}$. Equality requires identical sections at every split, giving a full cube. Apply this bound to $K$ at $v=1/z$ to obtain (1).

If $K$ is the full cube on $T$, the row corresponding to $R\subseteq T$ meets $T$ in precisely $T\setminus R$. Otherwise adding a further missing point of $T$ to $R$ would leave the same largest avoiding row, contradicting canonicity. Thus the projection on $T$ is a full cube with one row per pattern. Any point occurring outside $T$ strictly reduces the sum in (1). This proves the equality assertion, including the case of a single row.

For a uniform row, taking the derivative from the left at $z=1$ gives Reimer's bound. At $z=1/\varphi$ for $\varphi=(1+\sqrt5)/2$ the exponent $1-u$ in (2) is $1/2$. The squared comparison uses only arithmetic in $\mathbb Z[\varphi]$.

## 2. A simultaneous entropy allocation

Let $X$ now have **any** law on $F$, including laws giving zero mass to some rows. Put $R=R_X$, $p_i=\Pr(i\in X)$, $b_i=\Pr(i\in R)$. Write $X_S=X\cap S$ and $R_S=R\cap S$, and let $\pi_S F$ denote the projection of the whole family. Define

$$
 C_X^+(S)=\inf_v\mathbb E[-\log v(X_S)],\qquad
 C_R^-(S)=\inf_w\mathbb E[-\log w(R_S)] ,
$$
where $v$ ranges over positive increasing probability vectors on $\pi_S F$ and $w$ over positive decreasing ones on $\pi_S K$. Increasing and decreasing allow ties under inclusion. These are the [isotonic cross entropy costs](../../../research/full-conjecture/union-products/rate-equivalence.md#3-computing-a-one-input-capacity), with the order reversed for witnesses. The infimum convention covers boundary cases. Put
$$
 h(x)=-x\log x-(1-x)\log(1-x),\qquad
 f(x,y)=(x+y)h\left(\frac{x}{x+y}\right),
$$
using $0\log0=0$ and $f(0,0)=0$. Use $s(S)=\sum_{i\in S}s_i$ for a vector of point weights.

**Theorem.** There are two nonnegative vectors $s,r$ satisfying, simultaneously for all $S\subseteq V$ and $i\in V$,
$$
\begin{aligned}
 s(V)&=H(X)=H(R),& s(S)&\le\min\{H(X_S),H(R_S)\},\\
 r(S)&\le C_R^-(S)\le C_X^+(S),&
 s_i&\le f(p_i,b_i),\qquad b_i\le r_i\le p_i+b_i,\\
 s_i&\le r_i h\big(\min(p_i/r_i,1/2)\big),&
 s_i&\le r_i h\big(\max(b_i/r_i,1/2)\big).
\end{aligned}                                                          \tag{3}
$$
A right side with $r_i=0$ in the last line means zero. In particular $s_i\le r_i$. The vector $s$ is an allocation of the entropy of either random set. The vector $r$ measures how much capacity this allocation uses.

For increasing row probabilities on $F$, $C_X^+(V)=H(X)$. Hence $r=s$ and for each point
$$
               2b_i\le s_i\le f(p_i,b_i)\le p_i+b_i\le2p_i .          \tag{4}
$$
In particular the same $s$ respects all projection constraints on the rows and on the witnesses. We have not proved that it can be chosen with $\sum_i p_i s_i\ge H(X)/2$, which would imply Frankl for uniform rows.

### 2.1 Reading rows on one part and witnesses on another

For any partition $U,T,J$ of $V$, we claim
$$
 H(X)\le H(X_U,R_T)+\sum_{i\in J} f(p_i,b_i).                          \tag{5}
$$
Condition on the two observed patterns. The intervals on the remaining coordinates $J$ are disjoint. Indeed the full intervals have a common allowed pattern on $U$ (the given row bits), and a common allowed pattern on $T$ (the complement of the given marks). On $J$ give the bits arbitrary independent probabilities $q_i\in(0,1)$. The resulting interval probabilities are products with factors $q_i$ on row points and $1-q_i$ on marks. They sum to at most one in each conditioning class. Conditional entropy is at most the expected negative log of those probabilities by normalization and nonnegativity of relative entropy. Average, then optimize at $q_i=p_i/(p_i+b_i)$ with limits when necessary. This proves (5).

Here is a finite argument allocating the costs in (5). Write $P(S)=H(X_S)$, $Q(S)=H(R_S)$, $c_i=f(p_i,b_i)$ and
$$
 P'(S)=\min_{U\subseteq S}\{P(U)+c(S\setminus U)\}.
$$
All three functions vanish at the empty set, are nondecreasing and submodular. For $P'$ take intersections and unions of minimizing subsets and use submodularity of $P$, with the $c$ terms balancing exactly. Monotonicity follows by intersecting a minimizer with the smaller set. Using (5) with $T=V\setminus S$ and subadditivity gives
$$
 P'(S)+Q(V\setminus S)\ge H(X),\qquad P'(V)=Q(V)=H(X).
$$

For either function $P',Q$ read the points in any order and assign to each point the increment in the function when that point is inserted. These nonnegative vectors have total $H(X)$, and the sum on any subset is bounded by the function there, by diminishing increments. The convex hulls for the two functions meet. Indeed for a linear price list $a_1\le\cdots\le a_n$ in sorted order let $S_j$ be its first $j$ points. The price of the forward vector for $P'$ is
$$
 a_n H(X)-\sum_{j<n}(a_{j+1}-a_j)P'(S_j).
$$
This is at most the price of the reverse vector for $Q$, which equals
$$
 a_1 H(X)+\sum_{j<n}(a_{j+1}-a_j)Q(V\setminus S_j).
$$
Thus no linear functional strictly separates the two compact convex hulls. Take $s$ in their intersection. This proves the first line of (3) and $s_i\le c_i$. The case of no points is immediate throughout.

### 2.2 Replacing binary entropy by a one-sided cost

Write $s$ as an average of the increment vectors for $Q$. In one such order let $t_i$ be the conditional probability that $i\in R$ given the earlier bits. Then $s_i$ is the average of $h(t_i)$ over orders and histories. Put
$$
 g(t)=h(\min(t,1/2)),\qquad r_i'=\mathbb E g(t_i).
$$
For every $S$, $r'(S)\le C_R^-(S)$. To see this, restrict each order to $S$. Removing earlier observations can only increase the expected $g$ by concavity. Under a positive decreasing reference law on $\pi_S K$ every conditional probability of a one in this shorter order is at most half. This follows by deleting the point, since the support is a downset and reference mass cannot fall on deletion. The cross entropy of a bit of probability $t$ against any such forecast is at least $g(t)$. Sum by the chain rule and take the infimum.

We also have $C_R^-(S)\le C_X^+(S)$. Send a projected mark $B\in\pi_S K$ to $M(B)\cap S$, where $M(B)$ is the largest row avoiding $B$. The map is order reversing and injective. Indeed $B\in K$ by downward closure, and the projected maximum determines which rows avoid $B$ by comparing their projections to that maximum. Distinct canonical marks have distinct such classes. Also $M(R_S)\cap S\supseteq X_S$. Pulling an increasing reference law back along this map gives decreasing weights with sum at most one. Normalizing them only reduces the cross entropy, and the displayed inclusion gives the comparison.

Finally $g(t)\ge t$ and
$$
 h(t)\le g(t)\,h\big(\max(t/g(t),1/2)\big).
$$
For $t\le1/2$ use $h(t)\ge2t$, and above half use $g(t)=1$. The right side is a concave perspective in the pair $(g(t),t)$, with value zero at the origin. Averaging gives $r_i'\ge b_i$ and $s_i\le r_i' h(\max(b_i/r_i',1/2))$.

Shrink $r_i'$ to the smallest $r_i\ge b_i$ still satisfying this last inequality. If $2b_i\le s_i$, then $r_i=s_i$ and $p_i\ge s_i-b_i\ge r_i/2$ by $s_i\le f(p_i,b_i)\le p_i+b_i$. Otherwise $b_i\le r_i<2b_i$ and $s_i=f(r_i-b_i,b_i)$ by continuity and monotonicity. Since $s_i\le f(p_i,b_i)$, we get $p_i\ge r_i-b_i$. Thus $r_i\le p_i+b_i$ and $s_i\le r_i h(\min(p_i/r_i,1/2))$ also in the second case. This proves (3).

## 3. Two consequences

**Different weights at different points.** Let $0<z_i\le1$ and $a_i=\log(1+z_i)$. Reorder the points so that $a_1\ge\cdots\ge a_n$, put $a_{n+1}=0$ and write $S_j$ for the first $j$ points. Then
$$
\begin{aligned}
 \log\sum_{A\in F}\prod_{i\in A}z_i
 &\le \max_{\substack{r\ge0\\r(S)\le \log|\pi_S K|\ \forall S}}
                      \sum_i a_i r_i\\
 &\le\sum_{j=1}^n(a_j-a_{j+1})\log|\pi_{S_j}K|.                      \tag{6}
\end{aligned}
$$
Indeed take $X$ with mass proportional to the monomials. The left side is $H(X)+\sum_i p_i\log z_i$. By (3), $s_i+p_i\log z_i\le a_i r_i$, using $h(x)+x\log z_i\le\log(1+z_i)$ and the nonpositive sign of $\log z_i$. A uniform reference on the projected marks gives $r(S)\le\log|\pi_S K|$. Summation by parts finishes the proof. In particular (1) follows again when all weights are equal.

For example, take a family with a duplicate of one point, and use an order preferring the original point in the witnesses. No canonical witness uses the duplicate. Its coordinate gets zero capacity in (6) even if its weight is one. More generally the same happens for a point whose incidence column is a Boolean OR of columns with smaller indices.

**A cost for changing the row law.** Let $C=C_X^+(V)$ and $a=\mathbb E|X|$. Then
$$
 H(X)\le C\, h\big(\min(a/C,1/2)\big).                                \tag{7}
$$
Use concavity in the last line of (3) and add an extra weight $C-r(V)$ with zero mean. For $C=0$ the right side is zero. In particular the divergence in bits to any positive increasing law on $F$ is at least
$$
 C\left(1-h\big(\min(a/C,1/2)\big)\right).
$$
This applies to the law induced by projecting a uniform row onto any set of coordinates, using the projected family in place of $F$. For example, if the projection is the full cube on $d$ points and its law can be transported upwards to uniform, $C=d$. Indeed every increasing reference has at least as large cross entropy on the original law as on uniform. With mean size at most $0.425d$, the divergence to every increasing law is at least $(1-h(0.425))d$ bits. Without the transport hypothesis a projection onto a full cube need not have $C=d$.

## 4. Verification

Run from this directory with Python 3.10 or later.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [checker](check.py) compares (2) at $z=1/\varphi$ by exact arithmetic on all 2,771,103 nonempty union-closed families on five labelled points. It checks the 32 equality cases. On four labelled points it uses every nonempty union-closed family with both uniform mass and mass proportional to $2^{-|A|}$. It verifies (5) on all 803,358 partitions of those laws. For each of the 158,688 projections it maximizes the sum of the conditional $g$ costs over all orders by dynamic programming and compares it with the two ordered capacities. It reuses the [rational transport checker](../../../research/full-conjecture/union-products/check_rates.py), reversing the order for marks. The convex separation and the passage to real weights in (3) are analytic.
