# Local counting for distinct unions

Let $\mathcal E$ be any finite nonempty family of nonempty generators on $V=\bigcup\mathcal E$. Let $\mathcal F$ consist of all distinct unions, including the empty union, and put $m=|\mathcal F|$. The arguments allow redundant generators. Write $f_v$ for the number of unions containing $v$.

The following conclusions are proved below.

* Suppose each generator has at most $k$ points, $k\ge2$. For each $v$ form the family of exteriors $`e\setminus\{v\}`$ of generators through $v$. If each such family has transversal number at least $(2^{k-1}-1)/(k-1)$, then $\sum_v f_v\ge m|V|/2$. An empty exterior gives transversal number $+\infty$. This result allows arbitrary intersections. A weighted version is given below.
* Suppose distinct generators meet in at most one point, all have size $k$, and every point belongs to exactly $d$ generators. Then $\sum_v f_v\ge m|V|/2$ whenever $k\le8$ or $d\le3$. The proof for $k\le8$ involves 2,923 small integer comparisons. The argument for $d\le3$ works symbolically for every size.

* Suppose distinct generators meet in at most one point and have at most six points each. Then some point belongs to at least half the unions. This allows arbitrary point degrees and unequal generator sizes. See Section 7.

* Suppose distinct generators meet in at most one point and no point lies in more than three generators. Then some point belongs to at least half the unions. There is no bound on the generator sizes. See Section 8.

These are sufficient conditions. No necessity or unrestricted conclusion is asserted.

## 1. Pairing additions and removals

For $A\in\mathcal F$ put

```math
L(A)=\{v\notin A:A+v\notin\mathcal F\},\qquad
 M(A)=\{v\in A:A-v\notin\mathcal F\}.
```

Here $+v$ and $-v$ denote adjoining and deleting $v$. Write $L_v,M_v$ for the numbers of rows with $v\in L(A),M(A)$ respectively, and $L=\sum_v L_v$, $M=\sum_v M_v$. Each allowed single addition pairs with its reverse removal. Thus

$$
 M_v-L_v=2f_v-m.
$$

We need only prove $M\ge L$ to get the mean conclusion. For existence alone, nonzero weights $w_v\ge0$ with $\sum_v w_v M_v\ge\sum_v w_v L_v$ suffice.

A set is in $\mathcal F$ exactly when each of its points is covered by a generator inside it. For $v\in L(A)$, let $\mathcal R_v(A)$ be the distinct inclusion-minimal sets among $e\setminus A$ for $e\ni v$. Every such $E$ has size at least two and $B=A\cup E$ belongs to $\mathcal F$. Every generator in $B$ covering $v$ contains $E$ by minimality.

## 2. Capacity of a target row

For a fixed row $B$ write $D_B(w)$ for the intersection of all generators in $B$ covering $w$. Define $w\preceq u$ when $u\in D_B(w)$. This is a preorder, since any generator in $B$ covering $w$ must also cover all its successors. Identify equivalent points to get a partially ordered set. For a minimal equivalence class $C$, let $U_C$ consist of the points whose unique minimal predecessor class is $C$, counting the class itself. Write $`U_C^*=U_C\setminus C`$ if $`|C|=1`$, and $`U_C^*=U_C`$ otherwise. These sets are pairwise disjoint subsets of $M(B)$, since each of their members is required by a different point of $B$.

For an incoming $(A,v,E)$ as above, $E\subseteq D_B(v)$ and $E$ contains all predecessors of its points. Indeed, a predecessor in $A=B\setminus E$ would lack a supporting generator in $A$. It follows that the class $C$ of $v$ is minimal, and

$$
 C\subseteq E\subseteq U_C\subseteq D_B(v).
$$

Conversely any $E$ with these containments, $|E|\ge2$ and $B\setminus E\in\mathcal F$ gives one incoming triple for every $v\in C$. Every generator covering $v$ in $B$ contains $E$, so it has residual $E$, and a smaller residual would come from a generator also contained in $B$.

Put $s=|U_C|$ and $b=|C|$. For each $v\in C$ the number of possible incoming $E$ is at most $2^{s-1}-1$ for $b=1$ and at most $2^{s-b}$ otherwise. Suppose the maximum generator size is at most $k$. Then $s\le k$. Each incoming triple can be assigned capacity $(k-1)/(2^{k-1}-1)$ from $U_C^*$. For $b=1$ use monotonicity of $(s-1)/(2^{s-1}-1)$ for $s\ge2$, with no incoming triple at $s=1$. For $b\ge2$ use

$$
 \frac{s}{b2^{s-b}}\ge \frac{s}{2^{s-1}}\ge\frac{k-1}{2^{k-1}-1}.
$$

For the last inequality $s/2^{s-1}$ decreases for $s\ge2$ and $2^{k-1}\ge k$. Consequently

$$
 M\ge \frac{k-1}{2^{k-1}-1}\sum_{A\in\mathcal F}\sum_{v\in L(A)} |\mathcal R_v(A)|.
$$

Choosing one point other than $v$ from every minimal residual gives a transversal of the exteriors at $v$, since every incident residual contains a minimal one. This proves the first conclusion. In a linear system the exteriors are disjoint, so for size at least two the transversal number equals the point degree.

## 3. Weighted version

For $w_v\ge0$, write $w(S)=\sum_{v\in S}w_v$ and define for $v\in T$, $|T|\ge2$,

```math
\beta(v,T)=\min_{\varnothing\ne W\subseteq T\setminus\{v\}}\frac{w(W)}{2^{|W|}-1}.
```

Give each incoming triple weight $\beta(v,D_B(v))$. The total for a fixed $C$ is at most $w(U_C^*)$. For $b=1$ this follows by taking $`W=U_C\setminus\{v\}`$. For $b\ge3$ the same choice gives

$$
 2^{s-b}\sum_{v\in C}\beta(v,D_B(v))
 \le \frac{2^{s-b}b}{2^{s-1}-1}w(U_C)\le w(U_C).
$$

For $b=2$ the sum of the two $\beta$ values is at most both $w(C)$ and $(2w(U_C)-w(C))/(2^{s-1}-1)$ by using $`C\setminus\{v\}`$ and $`U_C\setminus\{v\}`$. The smaller bound is at most $w(U_C)/2^{s-2}$.

For each $v$ with no singleton generator, let $H$ range over inclusion-minimal transversals of its exteriors. A sufficient condition for Frankl's conclusion is that a nonzero $w\ge0$ satisfy

```math
w_v\le\min_H\sum_{p\in H}\ \min_{e\ni v,\ e\cap H=\{p\}}\beta(v,e).
```

A point with a singleton generator already satisfies the conjecture. To see the condition, for $v\in L(A)$ choose an inclusion-minimal transversal $H$ disjoint from $A$. For each $p\in H$ there is a generator through $v$ meeting $H$ only at $p$. Its residual contains a minimal residual $E_p$ which must still meet $H$ exactly at $p$. These $E_p$ are distinct. Every generator realizing $E_p$ contains $D_{A\cup E_p}(v)$ and meets $H$ exactly at $p$. Monotonicity of $\beta$ under enlarging $T$ gives the bound. Summing yields $\sum_v w_v M_v\ge\sum_v w_v L_v$.

In a linear system with no singleton generators the test reduces to $w_v\le\sum_{e\ni v}\beta(v,e)$. For example, suppose each edge has three degree-two points and one degree-four point. Weights $1$ and $3/2$ respectively give incident sums $2(2+3/2)/7=1$ and $4\cdot3/7>3/2$, even though the minimum degree is below $7/3$.

## 4. A first refinement for regular linear systems

In Sections 4–6 assume linearity, uniform size $k\ge2$ and regular degree $d\ge2$. Put $b_e(A)=|e\cap L(A)|$. For $B=A\cup e$, a leaf of $e$ means a point of $e$ covered by no other generator inside $B$. For $A\ne B$, every leaf of $e$ is absent from $A$, since a retained leaf would lack support. If $|e\setminus A|\ge2$, then the leaves of $e$ are exactly $e\cap L(A)$. Indeed any other generator covering an omitted point of $e$ in $B$ has all its other points outside $e$ by linearity, making that omission addable.

When $b=b_e(A)>0$, the leaves form the minimal class $C$ of any one of them. Here $D_B(v)=e$ for each leaf $v$. The input rows with $b_e(A)>0$ for this fixed $(B,e)$ number at most $2^{s-1}-1$ if $b=1$, or $2^{s-b}$ if $b\ge2$, using the notation of Section 2. These count rows, with one unit per $(A,e)$ rather than per $(A,v,e)$. The disjoint target capacities therefore give

$$
 M\ge\sum_{A,e} c_k(b_e(A)),\qquad
 c_k(0)=0,\qquad c_k(1)=\frac{k-1}{2^{k-1}-1},\qquad c_k(b)=\frac{k}{2^{k-b}}\quad(2\le b\le k).
$$

For $b\ge2$ use $s/2^{s-b}\ge k/2^{k-b}$. The piecewise linear interpolation is convex. At $1$ this follows from $2c_k(1)\le c_k(2)$, equivalent to $2^{k-1}\ge k$. At $2$ use $c_k(3)=2c_k(2)$ when $k\ge3$. The later differences increase geometrically.

For an optional entropy consequence let $P$ be mean point frequency, $G$ the average fraction of vertices whose single toggle is allowed, and $\ell=L/(m|V|)=1-P-G/2$. Let $s_0$ be the fraction of all row-edge pairs with $b_e(A)>0$. A full edge accounts for at most $k$ occupied points needing support, and a near-full edge (exactly one omission) accounts for just one addable omission. Thus

$$
 s_0\le 1-\frac{P}{d}-\frac{kG}{2d}.
$$

The mean $b_e(A)$ over all pairs is $k\ell$. Conditional Jensen, when $\ell>0$, gives

$$
 \frac M{m|V|}\ge\frac d k s_0 c_k(k\ell/s_0).
$$

The chain rule gives $G\le\log_2(m)/|V|$, since a bit conditioned on all other bits has entropy one precisely on the allowed toggles and zero otherwise. Choose one deterministic generator representation per union. The entropy of its $d$ bits at $v$ is at most $h_2(f_v/m)+(f_v/m)\log_2(2^d-1)$, by revealing first whether they are all zero. Each bit occurs in $k$ such groups. Expanding in a common order and using conditioning gives $k\log_2 m$ at most the sum of their entropies. Therefore

$$
 G\le\frac{h_2(P)+P\log_2(2^d-1)}k.
$$

The next refinement avoids evaluating these entropies.

## 5. An integer criterion using entire edge fibers

Let $a,c$ be positive integers with $a\le c$. Assume $2\le d\le2^k$. For each $1\le b\le k$, $0\le r\le k-b$, and $\mathbf{1}_{b=1}\le h\le r$, suppose

$$
\begin{aligned}
0\le{}&(d-1)\left[(c-a)d\big(r+b\mathbf{1}_{b>1}\big)+ak\mathbf{1}_{b>1}\right]\\
&+\sum_{j=\mathbf{1}_{b=1}}^h\binom rj
\left[(d-1)\big(a(k-b)-cb\big)+2a(k-d)j\right].
\end{aligned}\tag{1}
$$

Then $M\ge L$.

To prove the criterion, for each row $A$ and edge $e$ write $g_e(A)=|e\setminus A|-b_e(A)$ for the number of addable omissions in $e$. Let $N_e(A)$ indicate that $e$ is near-full. Let $t_e(A)$ indicate a full edge with exactly one leaf. For a full edge having at least one leaf, let $u_e(A)$ be the size of $U_C^*$ from Section 2 for its leaf class in $A$. Set $u_e(A)=0$ otherwise. Distinct full edges with leaves have distinct leaf classes, so $\sum_{A,e}u_e(A)\le M$.

Write $Q$ for the number of addable omissions over all rows. Pairing gives $\sum_A|A|=M+Q$. Also

$$
 \sum_{A,e}(N_e(A)+t_e(A))\ge2Q.
$$

Indeed each addable omission belongs to at least one near-full edge. If it belongs to just one, adjoining it gives a full edge with exactly one leaf. The new point is its only leaf because all other points already had support before the addition. This correspondence is injective since the leaf determines the omitted point.

Consider the following score for $(A,e)$,

$$
\begin{aligned}
 S(A,e)={}&(c-a)d(d-1)u_e(A)+a(d-1)|A\cap e|\\
 &+a(2k-d-1)g_e(A)-c(d-1)b_e(A)\\
 &-ad(k-1)(N_e(A)+t_e(A)).
\end{aligned}
$$

Regularity and the two inequalities above give

$$
 \sum_{A,e} S(A,e)\le cd(d-1)(M-L).
$$

The coefficient of $Q$ vanishes. We prove nonnegativity in every fiber with $e$ and $B=A\cup e$ fixed.

The full row $B$ is always in the fiber. Let $C$ be its set of leaves of $e$, $b=|C|$. If $b>0$, then $C$ is a minimal class, $U_C\subseteq e$, and put $r=|U_C\setminus C|$. Every other row in the fiber omits $C$ and possibly a subset $J\subseteq U_C\setminus C$. In fact, if it omits $u\in e\setminus C$, every predecessor of $u$ must also be omitted and so lies on $e$. No nonleaf of $e$ different from $u$ can require $u$, by linearity. Thus $u$ belongs to $U_C$. Every nonleaf of $e$ has support from outside $e$ in the sense that its other supporting generator meets $e$ only at that point. Consequently restoring any subset of $J$ keeps a row valid. The allowed $J$ form a down-set, possibly empty. For $b=0$ the same argument gives a down-set of omissions $J\subseteq e$ containing the empty set, which corresponds to $B$.

If $n_j$ counts allowed $J$ of size $j$ on $r$ available points, then $n_j/\binom rj$ is nonincreasing by counting pairs at consecutive levels. Thus a sum with coefficients $n_j$ is bounded below by the minimum of the corresponding binomial prefix sums, also allowing the empty prefix when necessary. This follows by writing the nonincreasing ratios in $[0,1]$ as a convex combination of prefix indicators.

For $b\ge2$, every nonfull row has $b_e(A)=b$, $g_e(A)=j=|J|$, and neither indicator $N_e,t_e$ is one. Its score equals the summand inside square brackets of (1). The full row contributes the first line of (1), since $u_e(B)=r+b$. This proves the fiber inequality for $b\ge2$.

For $b=1$, the row omitting only the leaf always exists, since all nonleaves have exterior support and no generator supporting a point outside $e$ can require the leaf. Its score plus the full-row score is $(c-a)d(d-1)r$. All other rows have $j\ge1$ and the same bracketed score as in (1). This proves the assertion for $b=1$, including $r=0$.

For $b=0$ the score at level $j$ is

$$
 a\big[k(d-1)+2(k-d)j-d(k-1)\mathbf{1}_{j=1}\big].
$$

The binomial prefix sums ending at levels $0,1,k$ are respectively $ak(d-1)$, $ak(k-1)$ and $ak(k-1)(2^k-d)$, all nonnegative. For $j\ge2$ the bracket is affine in $j$ and starts from a positive value at $j=0$ when its exceptional term is omitted. The minimum prefix from $1$ through $k$ therefore occurs at an endpoint. This finishes the proof of (1).

## 6. Parameter ranges

If $k=1$ or $d=1$, every point occurs in exactly half the unions. For $k\ge2$ and $d\ge\lceil(2^{k-1}-1)/(k-1)\rceil$, Section 2 applies. For $2\le k\le8$ and $2\le d$ below that threshold, take $a=1,c=2$ in (1). The script `check_counts.py` checks all the prefixes in exact integer arithmetic.

| $k$ | First degree covered by Section 2 | Prefixes checked |
|---:|---:|---:|
|2|1|0|
|3|2|0|
|4|3|16|
|5|4|60|
|6|7|250|
|7|11|693|
|8|19|1904|

For $d=2,3$ and $k\ge3$, take $a=c=1$. Divide (1) by $d-1$. For $b=1$ the bracket becomes $k-2+2(k-d)j/(d-1)\ge0$. For $b\ge2$ let $p=k-b$. The initial constant is $k$ and the bracket is $2p-k+2(k-d)j/(d-1)$. At $j=0$ this leaves a total of $2p$. Since $2(k-d)/(d-1)\ge k-3$, every later term is nonnegative for $p\ge2$. For $p=1$ the sole possible extra term is at least $-1$ and for $p=0$ there is none.

The same script also checks the additional degrees in the following table. Where omitted, the already proved degrees $d\le3$ apply.

| $k$ | Additional $d$ from (1) |
|---:|:---|
|9|4 through 7 and 25 through 31|
|10|4 through 6|
|11, 12|4, 5|
|13, 14, 15|4|

At $k=9$ Section 2 covers $d\ge32$. In particular the counting criteria alone leave degrees 8 through 24 undecided at $k=9$. The entropy calculations in Chapters III and VI cover degrees 8 through 11 in this interval. Failure of the displayed tests has no implication that such a system violates Frankl's conjecture.

## 7. Linear systems of rank at most six with arbitrary degrees

**Theorem.** If the system is linear and every generator has at most six points, Frankl's conclusion holds. Both generator sizes and point degrees may vary.

A singleton generator gives an injection by adjoining its point. For a two-point generator, adjoining it injects rows missing both points into rows containing both. The two incidence counts then sum to at least $m$. Hence assume all sizes lie between three and six. Call a point active if its degree is at least two. If there are none, the edges are disjoint and the conclusion follows. In the rest of this section only active points carry weights.

For every edge $e$ put $a_e=1/(|e|-1)$. For each active point $v$ put

$$
 D_v=\sum_{e\ni v}a_e,\qquad
 q_v=\begin{cases}
 D_v/(D_v-1/5)&D_v<4,\\
 0&D_v\ge4.
 \end{cases}
$$

Here $D_v\ge a_e+1/5$ for each incident edge. Sum the following contributions to form a score on $(A,e)$, keeping the fiber notation of Section 5.

* Each active point $v\in e$ contributes $a_e$ when present, $-2a_e$ when in $L(A)$, and $a_e(2q_v/D_v-1)$ when an addable omission.
* When $e$ is near-full with active omitted point $v$, subtract $q_v$. When $e$ is full and has exactly one leaf $v$ which is active, subtract $q_v$.
* For a full $e$ with a nonempty leaf class $C$, add $D_v$ for each active $v\in U_C^*$.

For each active $v$, the near-full and single-leaf deductions occur at least twice as often in total as the addable omissions of $v$, by the pairing in Section 5. Its last type of contribution occurs at most $M_v$ times. Consequently the total score is at most

$$
 2\sum_{v\ \mathrm{active}}D_v(M_v-L_v).
$$

It therefore suffices to prove that every fiber has nonnegative total.

Fix $e,B$ and normalize the fiber score by multiplying by $k-1$, where $k=|e|$. For active $v\in e$ write

$$
 p_v=(k-1)D_v,\quad p=1+(k-1)/5,\quad
 H_v=2q_v/D_v-2,\quad Q_v=(k-1)q_v.
$$

Then $p_v\ge p$. An active occupied point contributes one, and replacing it by an addable omission changes the score by $H_v$ before the additional deductions.

**No leaves.** All members of $e$ are active. For the allowed down-set of omissions let $x_v$ count sets containing $v$. A near-full deduction occurs for this $v$ exactly when $x_v>0$. For $1\le x=x_v\le2^{k-1}$,

$$
 xH_v-Q_v\ge -2x+\frac{k-1}{2^k-1}(2x-2^k).
 \tag{2}
$$

For $D_v\ge4$ the left side is $-2x$. Otherwise put $z=1/((k-1)D_v)$ and $t=1/(5D_v)$. Then $z\ge t$ and $z\ge 2^{-k}$ because $4(k-1)\le2^k$ for $3\le k\le6$. The left side plus $2x$ equals $(k-1)(2xz-1)/(1-t)$. If its numerator is negative, use $t\le z<1$ and monotonicity of $(2xz-1)/(1-z)$ in $z$ to bound it below by the value at $z=2^{-k}$. If its numerator is nonnegative, the desired inequality is immediate. This proves (2). Summing the lower bounds gives exactly the no-leaf score of Section 5 with $a=1,d=2^k$, divided by $d-1$. It is nonnegative on every down-set.

**At least one leaf.** Use $b=|C|$ and $r=|U_C\setminus C|$ as in Section 5. Each of the $r$ nonleaves is active. If $b=1$ the full row and the row omitting just the leaf have combined normalized score at least $\sum_{u\in U_C\setminus C}p_u$. For an inactive leaf the remaining contribution is $2(k-1)$. For an active leaf $v$ it is

$$
 2(k-1)+2q_v/D_v-2Q_v\ge0,
$$

by $D_v\ge1/(k-1)+1/5$. The other rows have $j=|J|\ge1$. Their contributions are at least $k-3+\sum_{u\in J} H_u$, with equality for an active leaf.

For $b\ge2$ let $i$ be the number of inactive leaves. The full row contributes at least

$$
 k-i+(b-i)p+\sum_{u\in U_C\setminus C} p_u.
$$

Each nonfull row contributes $k-3b+2i+\sum_{u\in J} H_u$. The correction from inactive leaves to the bound obtained by using $i=0$ is at least $i(2n-1-p)$ where $n$ counts nonfull rows. This is nonnegative for $n\ge2$, since $p\le2$. For $n=0$ the full row alone gives a nonnegative score. For $n=1$ the down-set has only $J=\varnothing$, and adding the displayed bounds gives at least $2(k-b)+(p-1)(b-i)\ge0$. Thus in the remaining argument it suffices to use the bounds for $i=0$.

For $r\ge1$ set $R=2^{r-1}$. If $u\in U_C\setminus C$ then the number $x$ of omitted subsets $J$ containing $u$ satisfies $0\le x\le R$. Define

```math
\eta_r=\min\left\{\frac{4(k-1)-p}{R}-2,\quad
 2\sqrt{\frac{2(k-1)}R}-\frac1R-2\right\}.
```

Then

$$
 p_u+xH_u\ge p+\eta_r x.
 \tag{3}
$$

It suffices to check $x=0,R$ by affinity. At $0$ use $p_u\ge p$. At $R$ with $D_u\ge4$ use $p_u\ge4(k-1)$ and $H_u=-2$. Otherwise the arithmetic-geometric mean inequality gives

$$
 p_u+RH_u=\frac{k-1}5+(k-1)(D_u-1/5)+\frac{2R}{D_u-1/5}-2R
 \ge \frac{k-1}5+2\sqrt{2R(k-1)}-2R.
$$

This proves (3).

Summing (3) over $u$ and applying the down-set prefix argument from Section 5 leaves the inequalities

$$
 p\big(r+b\mathbf{1}_{b>1}\big)+k\mathbf{1}_{b>1}
 +\sum_{j=\mathbf{1}_{b=1}}^h\binom rj(k-3b+\eta_r j)\ge0,
 \qquad \mathbf{1}_{b=1}\le h\le r,
$$

where $\eta_0=0$. Empty prefixes have nonnegative constant. For $k=3,4,5,6$ the 103 inequalities are verified by the function `mixed_checks` in `check_counts.py`. It rounds each square root down to a multiple of $10^{-4}$ by integer square root and uses rational arithmetic throughout. Lower bounds on the minima for these four sizes are $6/5$, $5747/2500$, $3321/1250$ and $236/125$ respectively. This proves the theorem.

## 8. Linear systems of maximum point degree three with arbitrary sizes

**Theorem.** Suppose the system is linear and $d_v\le3$ for every point $v$, with arbitrary generator sizes. Then Frankl's conclusion holds.

As before, a generator of size one or two suffices on its own. Suppose all sizes are at least three. Give every incidence $v\in e$ the weight $a_e=1/(|e|-1)$, including vertices of degree one. Set $q_v=d_v/(d_v-1)$ for $d_v\ge2$ and $q_v=0$ otherwise.

For each $(A,e)$ give an occupied point $v\in e$ score $a_e$, a point in $e\cap L(A)$ score $-a_e$, and an addable omission in $e$ score $2q_v/d_v-a_e$. Subtract $q_v$ for a near-full edge with omitted point $v$ and for a full edge with sole leaf $v$. There are no further contributions. By the near-full pairing of Section 5 the total score is at most

$$
 \sum_v\left(\sum_{e\ni v} a_e\right)(M_v-L_v).
$$

It suffices to prove nonnegativity in every fiber.

Fix a fiber as before and multiply its score by $k-1$, where $k=|e|$. Every nonleaf in $e$ has degree two or three. Replacing that occupied point by an addable omission changes its normalized contribution, before the extra deductions, by

$$
 H_v=2(k-1)/(d_v-1)-2\ge k-3.
$$

If $b=0$, let $x\ge1$ count the allowed omission subsets containing a given point $v$, when there are any. The combined change and deduction for this point is

$$
 xH_v-(k-1)q_v=-2x+(k-1)\frac{2x-d_v}{d_v-1}.
$$

For $x\ge1$ this expression is decreasing in $d_v$. The no-leaf score is thus bounded below by the no-leaf score of Section 5 with $a=1,d=3$ divided by $d-1$, which is nonnegative.

If $b=1$, the combined normalized scores of the full row and the row omitting just the leaf are zero when the leaf has degree two or three, and $2(k-1)$ when its degree is one. Every other row contributes at least $k-2+(k-3)j\ge0$. If $b\ge2$, put $p=k-b$. The full row contributes $k$, and each other row contributes at least $2p-k+(k-3)j$. The $j=0$ row, if present, leaves a total of $2p$. For $p\ge2$ all terms with $j\ge1$ are nonnegative. For $p=1$ there is at most one additional term, bounded below by $-1$, and for $p=0$ there is none. This proves the theorem without numerical tests.
