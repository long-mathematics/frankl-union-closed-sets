# Marked extensions and principal ideals under recursive deletion

Research draft for independent review · 12 December 2026

**Proposed result.** If a strict failure exists on at most fifteen points, choose a smallest one in this class, identify duplicate columns, include the empty set and stabilize as in the [normalized upper bound](../../../finite203/companions/Frankl-normalized-upper.md). The resulting family has fifteen distinct points and odd size $m$. We obtain **$m\le 1633$**, improved to **$m\le 1495$** when the normalized family has no triple. The earlier [lower bound of 245](../../../finite203/companions/Frankl-245-on-15-points.md) leaves a substantial interval. We do not exclude fifteen points.

The two certificates each treat an interval in one calculation. We use the previous upper bounds 1,811 and 1,615 respectively. The respective lower endpoints 1,100 and 850 suffice because smaller sizes already satisfy the conclusions. All the inputs to the normalized upper bound are still needed, including the fourteen-point theorem, the stability and column order restrictions and the local Frankl-completeness bounds. The present calculation does not use the lower bound of 245.

## 1. What the marks record

Use the random history $p$ ending at a member $K$ of size $k$ from the [recursive deletion proof](../../../finite203/companions/Frankl-deletion.md), Sections 1–3 and 6. At each step choose a uniform point of the current ground, remove it and pass to the largest remaining member. The restricted family is the principal ideal of $K$, meaning all members contained in $K$. Write $J(V)$ for the union of all members contained in an arbitrary $V\subseteq K$. It is the largest such member. All probabilities and averages below include the history indicator, giving zero when it is not visited. The pair probabilities $M_p(a,b,h)$ concern two fixed sets of sizes $a,b$ with intersection size $h$ after uniform relabeling. Write $X_p(a)=M_p(0,a,0)$.

Fix an $a$-set $A$ in $K$, write $r=k-a$ and set
$$
 D_A=\{x\in K\setminus A:A+x\in\mathcal F\},\qquad d_A=|D_A|.
$$
Here $A+x$ adjoins one point. If $A$ is present, each direction in $D_A$ is compulsory in every minimal set of omissions that pins $A$. The witness is $A+x$ itself. Every subset of $D_A$ gives an extension of $A$ by union closure. In the union tensor these are independent Boolean coordinates above $A$. For an absent $A$ the same assertion holds for every nonempty subset.

For present $A$ put $R_A=K\setminus(A\cup D_A)$. Let $g_A$ count pairs $\{x,y\}\subseteq R_A$ for which $A+x+y$ belongs to the family. Each such pair gives a cover with no intermediate member. The key identity is
$$
 \#\{V\supseteq A:|V|=a+2,\ J(V)=A\}
 =\binom{r-d_A}{2}-g_A. \tag{1}
$$
Indeed a pair containing a marked direction already gives a larger member in $V$. For two unmarked points only $V$ itself can be larger. This is how a statistic on the upward extensions becomes accessible through downward deletion.

## 2. Counting the same hosts by deletion

Let $U_p(a)$ be the probability that a uniform $(a+2)$-set in $K$ has largest contained member of size $a$. It vanishes for $k=a+2$. Otherwise choose a random point to remove, choose a uniform $(a+2)$-set in the remaining $k-1$ points and let the new largest member have size $j$. This samples the correct marginal host. Put $b=k-1-j$. Points outside the new largest member are unusable. The host can include zero, one or two such points. Consequently
$$
\begin{aligned}
 \binom{k-1}{a+2}U_p(a)=\sum_{j=a}^{k-1}\bigg[
 &\binom j{a+2}U_{pj}(a) \\
 &+ b\binom j{a+1}(a+1)\big(X_{pj}(a)-M_{pj}(a,a+1,a)\big)\\
 &+\binom b2\binom ja X_{pj}(a)\bigg].
\end{aligned} \tag{2}
$$
Skip impossible terms. The middle term counts present $a$-subsets of an absent $(a+1)$-set. There is at most one, since two force the whole set. No independence assumption on the next largest member is involved.

Use $H_p(a,e,d)$ for the probability that a uniform $A$ has membership indicator $e$ and $d_A=d$. Write $H_d=H_p(a,1,d)$. Let $G_d$ be the average of $g_A/\binom r2$ over uniform $A$, multiplied inside the average by the indicator of presence and $d_A=d$. Thus $0\le\binom r2G_d\le\binom{r-d}2H_d$. Each host on the left of (1) has a unique largest member. Summing gives
$$
 \binom r2 U_p(a)=\binom{a+2}2
 \sum_{d=0}^{r-2}\bigg(\binom{r-d}2 H_d-\binom r2 G_d\bigg). \tag{3}
$$

## 3. Propagating the two kinds of extensions

For present $A$ let $W_j(A)$ count its present supersets of size $a+j$. An edge from $A$ to $A+x$ retains every marked direction other than $x$. Thus $d_{A+x}\ge d_A-1$. Write $d=d_A$. For $j\ge2$,
$$
 W_j(A)\ge\binom dj+\binom d{j-2}g_A+
 \frac{\binom{d-1}{j-2}}{j-1}
 \sum_{x\in D_A}(d_{A+x}+1-d). \tag{4}
$$
Take the last term as zero when $d=0$. The three terms count disjoint kinds of extensions with zero, two and one points in $R_A$ respectively. For the last term choose $x$, a newly available point of $R_A$ above $A+x$, and $j-2$ other marked directions. Each resulting set has at most $j-1$ choices for $x$. At $j=2$ this is an equality, since every possible pair falls into one of the three cases.

For a uniform pair $(A,x)$ with $x\in K\setminus A$, let $E_{dc}$ be the probability of a present edge with $d_A=d$ and $d_{A+x}=c$. Then $r\sum_c E_{dc}=dH_d$. These variables average the sum in (4), while the left side averages to $\binom rj M_p(a,a+j,a)$ when multiplied by membership of $A$. We also use (4) with its nonnegative second or third term omitted at selected levels.

For the upper endpoint $B$ of size $b=a+1$, let $t$ count its present immediate predecessors. On the event of presence and $d_B=c$, its unnormalized first moment is $b\sum_d E_{dc}$ and its second factorial moment is stored as $b(b-1)V_c$. Summing $V_c$ over $c$ gives $M_p(a,a,a-1)$, since two distinct predecessors force $B$. For the local cap $u=c(a,b)$ use $t\le u$, $t(t-1)\le(u-1)t$ and $(t-i)(t-i-1)\ge0$ for integers $1\le i<u$.

## 4. Other constraints and the implementation

* `marks.py` separates present and absent anchors. Their masses sum to $X_p(0)$, and the present mass is $X_p(a)$. The first moments are $r M_p(a,a+1,a)$ and $r(X_p(a+1)-M_p(a,a+1,a))$. For both statuses, $\binom{d_A}j\le W_j(A)$ for $j\ge2$. Over both together the second binomial moment is exactly $\binom r2 M_p(a+1,a+1,a)$, counting pairs of distinct extensions. At rank $a+2$ the last integer predecessor inequality above also applies without conditioning on $d_B$.
* For fixed $e$ and $d$, abbreviate $H_p(a,e,d)$ to $H_p(d)$. When $e=1$ or $d>0$, deletion gives
$$
 \binom{k-1}a\big((r-d)H_p(d)+(d+1)H_p(d+1)\big)
 =r\sum_{j=a+d}^{k-1}\binom ja H_{pj}(d).
$$
A surviving anchor loses one direction precisely if that direction was deleted. A present anchor or a surviving extension ensures the anchor lies inside the next largest member. The equation omits absent anchors with zero remaining directions. At $j=a$ the present top with zero directions has mass equal to the history probability. Leaving this variable free in $[0,1]$ is a relaxation.
* `flow.py` uses the edge distributions at $k\ge12$. `gaps.py` uses (2) throughout the tree and (3)–(4) at $k\ge10$, omitting the last term of (4) below 12. The tags 301, 302, 303, 305 and 306 denote $H,E,V,U,G$ respectively. All are in $[0,1]$.
* `strengthen.py` uses the first-child lower bound $\lceil(\mathrm{lo}+1)/2\rceil$ from strict deficiency. It also assigns two distinct representatives to every triple, with all representatives different. Hall's condition holds because any $q\ge2$ triples span at least $2q$ points by the local triple cap, and a single triple has three points. For a region $L$ equal to a present anchor or its complement, the sum over triples $T$ of $\max(0,|T\cap L|-1)$ is at most $|L|$. This includes the restriction that a triple has at most one other triple meeting it in two points.
* Every member with at most one point outside a present $A$ lies inside $A\cup D_A$. Apply the inherited rank caps there. For rank $a$ itself, distribute the other such members by their single outside point. Any $j$ directions contain at most $v=c(a,a+j)-1$ of them. If $d\ge j$, sort the loads in decreasing order. The top $j$ sum to at most $v$, and every later one is at most $\lfloor v/j\rfloor$.

## 5. Recovering the slack in the size bounds

In the notation of the normalized upper bound, write $l,h$ for the two size endpoints, $N_a$ for the number of rank-$a$ rows, $X_a=N_a/\binom{15}a$ and $D$ for the square of the certificate scale. All linear rows have sign $\le0$. Add the specified nonnegative integer multiples and subtract the specified Gram squares. After subtracting $Dm$, write the resulting expression as $z_0+\sum z_i x_i$. Since each variable is in $[0,1]$, this is at least $-B$ for
$$
 B=-z_0-\sum_i\min(0,z_i).
$$
The first pass gives $m\le B/D$. We can retain some of the nonnegative slack in this comparison. Let $q$ be the multiplier on $(m-l)(m-h)$, and $L_a,R_a$ those on $(m-h)X_a$ and $(m-h)(1-X_a)$. These are precisely the consecutive rows in `more` in `psdm.py`. The root Gram block at contrast zero gives the squares of the components of $VN$, where the rows of $V$ are the stored integer directions. The last rank is omitted from that block, so extend $V$ by a zero column at 15. Indeed the rank pair counts summed over intersections are $N_iN_j$.

For $t=h-m$, these terms imply
$$
 B\ge Dm+t\left[q(m-l)+\sum_a\big(L_a X_a+R_a(1-X_a)\big)\right]+\|VN\|^2.
$$
For any fixed integer vector $y$, expand $\|VN-ty\|^2\ge0$. Put
$$
 w_a=\frac{L_a-R_a}{\binom{15}a}+2(y^TV)_a,\qquad
 c=\sum_a R_a+w_0+w_{15},\qquad
 \beta=\min_{s\le a<15} w_a.
$$
Here $s$ is the minimum allowed nonempty rank. Since the bottom and top have multiplicity one, the following expression must be nonpositive.
$$
 Dm+(h-m)\big[q(m-l)+c+\beta(m-2)-(h-m)\|y\|^2\big]-B. \tag{5}
$$
The checker verifies $q+\beta+\|y\|^2\ge0$, so (5) is concave. Strict positivity at both ends excludes the entire interval. We use $y=0$ for $s=3$ and `adjust4.json` for $s=4$.

| $s$ | Tested range | $B/D$ below | Interval excluded by (5) | Upper bound by oddness |
|---|---|---|---|---|
| 3 | 1100–1811 | 1648.229 | 1635–1811 | 1633 |
| 4 | 850–1615 | 1516.130 | 1497–1615 | 1495 |

The first line includes the second class. The bounds constrain a normalized minimum under the initial reduction. They do not bound the size of every counterexample by 1,633.

## 6. The link to the marked determinant

There is a further implication for the [marked omission statistic](https://github.com/long-mathematics/frankl-union-closed-sets/tree/f1975170dade09672488d48143f0ea7d1854f528/tensor/marked-omissions). On $R_A$ draw the graph of the $g_A$ pairs. If $b(A)$ is the largest cardinality of a minimal set of omissions pinning $A$ in this ideal, then
$$
 b(A)\ge d_A+\max\{\tau,\Delta\}\ge d_A+\lceil\sqrt{g_A}\rceil,
$$
where $\tau$ is the graph's vertex cover number and $\Delta$ its maximum degree, taken as zero for the empty graph. Every pinning set contains $D_A$ and must hit every edge. For any vertex $v$ we can also start by omitting every outside point except $v$, since $A+v$ is absent. Minimize these omissions by inclusion. Every neighbor of $v$ is compulsory, so choosing a highest-degree vertex proves the second contribution. Finally $g_A\le\tau\Delta$.

Thus the marked sign determinant gives $\sum_A(d_A+\lceil\sqrt{g_A}\rceil)\le |\mathcal F|\log_2|\mathcal F|/2$ at the root, and the corresponding bound inside every visited ideal. The verified ceilings above use the combinatorial counts in (1)–(4) and the interval argument (5). They require no numerical determinant estimate. The graph inequality alone has not excluded the remaining sizes.

## 7. Reproduction and scope

Run from this directory with Python 3.10 or later and assertions enabled. The standard library suffices.

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB audit.py
python3 -IB endpoints.py
~~~

The first program reconstructs the integer combinations and checks (5) with exact rationals. The second counts subsets, marks, edges and largest members directly on three explicit families and checks the local equations. It skips the global deficiency assumptions. The third rechecks the interval adjustment by placing all $m-2$ interior rows at each possible single rank in turn, using slightly weaker rounded upper bounds for $B/D$. The supporting expression before minimizing over ranks is affine in their populations at fixed $m$. The vertex check therefore suffices. The latter two programs are additional diagnostics.

The replay checks the new calculation. Its mathematical reductions, the translation into inequalities and the cited earlier bounds require independent review. The [prior normalized proof](../../../finite203/companions/Frankl-normalized-upper.md) and the [recursive deletion proof](../../../finite203/companions/Frankl-deletion.md) are included separately in the review bundle.
