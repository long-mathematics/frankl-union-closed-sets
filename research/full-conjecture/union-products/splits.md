# When can one family be split against every partner?

Research draft · 12 December 2026 · [Two-family equivalence](equivalence.md) · [Exact comparisons](split_checks.txt)

The product $A\vee B$ consists of all **distinct** unions of a row from $A$ and a row from $B$. For a varying point $i$ of $A$ write $A_0,A_1$ for the two subfamilies, retaining the original ground and bits. Put
$$
 a=|A_0|,\qquad b=|A_1|,\qquad p=b/(a+b),\qquad r=1-p,
 \qquad h=-p\ln p-r\ln r .
$$
For a nonempty partner $B$, let $q_i(B)$ be its fraction of rows omitting $i$. We ask when
$$
 \boxed{\quad
 D_i(A\mid B):=\ln|A\vee B|-r\ln|A_0\vee B|-p\ln|A_1\vee B|
                         \ \ge\ q_i(B)h .\quad}                       \tag{1}
$$
This is exactly the amount needed to split one side of the [weighted product inequality](README.md#1-the-weights-and-the-theorem). It also permits splitting one family in a distribution of families without assuming the weighted version. Section 4 gives a different rule using stability that works in every smallest Frankl counterexample.

The [simultaneous test](partners/) uses an extremal distribution in which the reverse of (1) must hold strictly **in expectation** at every varying bit of every atom. It also gives a split using balanced mean frequencies when the zero section is a full cube and the one section consists of the top row.

**Sharp size criterion.** Fix positive integers $a,b$ and a nonnegative integer $k$. Over finite grounds of arbitrary size, (1) holds for every union-closed $A$ with these counts and smallest row of $A_0$ of size $k$, and every nonempty union-closed $B$, **if and only if**
$$
                  \alpha h\le p,\qquad \alpha r\le h,
                         \qquad \alpha=2^k a .                      \tag{2}
$$
In the sufficient direction neither family needs to be union-closed. There is a stronger test for an individual $A$. On the ground excluding $i$, let $\beta$ be the fraction of all subsets that contain at least one row of $A_0$. One may use $\alpha=a/\beta$ in (2), since $\beta\ge 2^{-k}$.

For $k=0$ the minimum $b$ for $a=1,2,3,4,5,6$ is respectively $2,12,31,79,271,888$. The tests become easier as $b$ increases, since $h/p$ decreases and $h/r$ increases with $p$. In particular one may split off the empty row whenever a point is common to all the other rows and there are at least two of them. For an example using $\beta$, let $A_0$ consist of the three nonempty subsets of a pair. Let $A_1$ consist of that pair together with $i$ and any subset of seven further points. Then $a=3$, $b=128$ and $\beta=3/4$. The parameter $4$ works while $6$ fails the second test.

## 1. An expansion estimate for arbitrary set families

On a finite ground $V$ write $\uparrow H$ for the sets containing some member of $H$. Then
$$
                   |H\vee W|\ge\frac{|\uparrow H|}{2^{|V|}}|W| .   \tag{3}
$$
To prove this, move each row of $W$ omitting a given point to its extension by that point whenever the extension is absent. In the sections on that point after erasing it, this replaces $W_0,W_1$ by $W_0\cap W_1,W_0\cup W_1$. The zero section of the product afterwards lies in the intersection of the old product sections, since either value of the bit was available in $W$ for each such witness. The one section lies in their union. Thus the total product size cannot increase. Repeat until $W$ is increasing, terminating since each effective step increases total incidence.

For increasing $W$ we have $H\vee W=(\uparrow H)\cap W$. Two increasing subsets of a uniform cube have intersection probability at least the product of their probabilities. Indeed induct on dimension, conditioning on one bit. The two sections satisfy the claim by induction, and the two conditional probabilities of each event are ordered in the same direction. This proves (3), with equality for the full cube.

## 2. The universal estimate

Write $u=|A_0\vee B|$, $v=|A_1\vee B|$, $q=q_i(B)$ and let $x$ be the fraction of the $u$ outputs omitting $i$. By (3) the zero section of $A_0\vee B$ has size at least $\beta q|B|$. The one section has size at most $a(1-q)|B|$. Thus for $\alpha\ge a/\beta$,
$$
                          q\le\frac{\alpha x}{1+(\alpha-1)x}.
$$
The product has at least $\max(u,xu+v)$ rows. Setting $y=v/u$ gives
$$
 D_i(A\mid B)\ge\ln\max(1,x+y)-p\ln y
 \ge F(x):=\begin{cases}
       -p\ln(1-x)&0\le x\le r,\\
       h+r\ln x&r\le x\le1 .
 \end{cases}                                                       \tag{4}
$$
The minimum in $y$ occurs at $\max(1-x,px/r)$ by differentiation.

For $x\le r$, use $F(x)\ge px\ge\alpha hx\ge qh$. For $r\le x<1$ it suffices to prove
$$
       \frac{(1+(\alpha-1)x)(-\ln x)}{1-x}\le h/r.                  \tag{5}
$$
With $t=-\ln x$, the left side is $t+\alpha t/(\exp t-1)$, convex on $[0,-\ln r]$ by continuity at zero. Indeed the second derivative of $t/(\exp t-1)$ has the sign of $(t-2)\exp t+t+2$, which starts at zero with zero first derivative and has nonnegative second derivative $t\exp t$. At zero (5) is $\alpha\le h/r$. At the other endpoint it is the comparison $F(r)\ge h\alpha r/(1+(\alpha-1)r)$ already proved. This proves (1), including $x=1$ by direct substitution.

## 3. Why both tests are necessary

The examples below concern (1) alone. They give no violation of Frankl. Take $k=0$ first, then adjoin $k$ fixed points as specified below.

If $b<a$, take a chain of $a$ prefix sets starting with the empty set as $A_0$, and the last $b$ of them with $i$ added as $A_1$. For $B=A$ we have $A_0\vee A=A$ and $A_1\vee A=A_1$. The difference in (1) is $r^2\ln r-p^2\ln p<0$. Indeed for $z=r/p>1$, $z^2\ln(1+1/z)-\ln(1+z)$ vanishes at one and has derivative $2z\ln(1+1/z)-1>0$. Adjoining the same $k$ points to all rows in both families does not change the difference. Here already $h>p$ by concavity on $[0,1/2]$.

Suppose $b\ge a$. Take a chain $P$ of $b$ prefix sets on $b-1$ points, including the empty set, and write $Q$ for its first $a$ rows. Use
$$
                  A_0=Q,\qquad A_1=\{X\cup\{i\}:X\in P\}.
$$
Both examples use additional disjoint sets of points to distinguish rows. A chain of length $n$ means $n$ prefixes including the empty prefix, with the full prefix denoted by a star. To obtain general $k$, add a disjoint fixed $k$-set to every row of $A$. In $B$ use all $2^k$ choices of this set on each zero row and the whole set on each one row. This preserves union closure and leaves all three product counts unchanged.

**Failure of $\alpha h\le p$.** Take a new chain $T$ of length $n$. Write $E=P^*\setminus Q^*$. Take $B_0$ to consist of $P^*\cup T^*$, and for $B_1$ add $i$ to each $E\cup t$ for $t\in T$ and to $P^*\cup T^*$. These are union-closed together. The zero-side product has one zero row and $an$ one rows, since the prefixes restricted to $Q^*$ give exactly $Q$. The one-side product consists of those same $an$ one rows. Hence
$$
 D_i(A\mid B)=p\ln(1+1/(an)),\qquad
                   q_i(B)=\frac{2^k}{2^k+n+\mathbf 1_{a>1}}.
$$
Multiplying the difference in (1) by $n$ gives limit $p/a-2^k h$, negative when the first test fails.

**Failure of $\alpha r\le h$.** Use two new chains $S,T$ of lengths $n^2,n$. Before adding the fixed points take
$$
\begin{aligned}
 B_0&=\{x\cup s\cup T^*:x\in Q,\ s\in S\},\\
 B_1&=\{S^*\cup t\cup\{i\}:t\in T\}
      \ \cup\ \{x\cup S^*\cup T^*\cup\{i\}:x\in Q\}.
\end{aligned}
$$
A cross union belongs to the second part of $B_1$, and both layers are union-closed. The zero-side product has $an^2$ zero rows and $an$ one rows. The one-side product contains all the latter and has $b(n^2+n-1)$ rows, since the two chains of extra coordinates meet at their common top. Therefore
$$
 \begin{aligned}
 D_i(A\mid B)&=\ln(an^2+b(n^2+n-1))-r\ln(a(n^2+n))-p\ln(b(n^2+n-1))\\
             &=h-r/n+O(n^{-2}),\\
 q_i(B)&=\frac{2^k an^2}{2^k an^2+n+a-1}
        =1-\frac1{\alpha n}+O(n^{-2}).
 \end{aligned}
$$
Now $n(D_i-q_i(B)h)\to h/\alpha-r$, proving necessity of the second test.

## 4. Splitting distributions and a descent by stable families

Let $A,B$ now be independent draws from the same finite law on nonempty union-closed families. Write
$$
 P_i=\mathbb E[1-q_i(A)],\quad P=\max_i P_i,\quad
 L=\mathbb E\ln |A|,\quad J=\mathbb E\ln|A\vee B| .
$$
The inequality $J\ge2(1-P)L$ for all such laws is [equivalent to Frankl](equivalence.md). An atom $H$ of mass $\lambda$ can be replaced by $H_0,H_1$ in proportions $r,p$ as above. This preserves every $P_i$ and costs $\lambda h$ in $L$. Primes denote the new averages.

**Universal split.** If (1) holds at $H$ against every partner, including the two children, then
$$
                  J-J'\ge2(1-P_i)\lambda h .
$$
Indeed split first the occurrences of $H$ in the first draw, then in the second. In both steps the average omission probability of the partner at $i$ is $1-P_i$. Any strict failure of the equivalent inequality survives. Thus at a fixed ground size it suffices to test laws with no atom admitting such a split. Repeating the operation terminates because each child has fewer rows on every branch.

There is also a way to lift weights from the leaves. Suppose each pair of leaf families satisfies
$$
 \ln|A\vee B|\ge w(A)\cdot q(B)+w(B)\cdot q(A)
$$
with nonnegative weights of total $\ln|A|$ on $A$ and similarly on $B$. Use $w(H)=h\,\mathbf e_i+r w(H_0)+p w(H_1)$, with $\mathbf e_i$ the coordinate unit vector. Apply (1) and the leaf comparisons inductively, using $q(H)=r q(H_0)+p q(H_1)$. The same pair inequality holds at the roots. One can for example take [chains and families generated by private markers](two-chains.md) at the leaves. This allows repeatedly adjoining new layers whose split satisfies (2). For example, on at least two points take the empty set and all rows containing a specified root. Splitting on the root gives a singleton family and a cube on a fixed row.

**Stable split.** Suppose $\varnothing\in H$, all partners $B$ in the law satisfy $H\vee B=B$, and $p\ge1/2$. There is no bound on $a$. Then
$$
 \boxed{\quad J-J'\ge 2\lambda p\ln(1/P_i)
                     +\lambda^2 r^2\ln(p/r).\quad}                 \tag{6}
$$
Indeed $H_0\vee B=B$ and $H_1\vee B\subseteq B_1$, so $D_i(H\mid B)\ge p\ln(1/(1-q_i(B)))$. The denominator is positive because $H$ has a row containing $i$ and $B$ is nonempty and stable. For $B=H$ the one-sided decrease is $p\ln(1/p)$. When both draws are $H$, the decrease after splitting both is exactly
$$
         -r^2\ln r-(1-r^2)\ln p=2p\ln(1/p)+r^2\ln(p/r)
$$
since $H_0\vee H_1=H_1$ and each child is union-closed. Average the one-sided decreases twice, correct the diagonal, and apply Jensen's inequality to $-\ln$.

When $P_i\le1/2$, $\ln(1/P_i)\ge2(1-P_i)\ln2$ by monotonicity of $(-\ln t)/(1-t)$. Hence $p\ln(1/P_i)\ge (1-P_i)h$. Again a strict failure survives. In the range $P_i<1/2$ we have the stronger conclusion that $J-L$ strictly decreases.

## 5. A necessary ordered decomposition in a smallest counterexample

Suppose a strict counterexample exists. Include the empty member and take one of smallest cardinality $m$ among those containing it. Begin with the deterministic law concentrated on this family. Choose **any** occurring point, of frequency $p<1/2$, and split. The exact diagonal calculation above, which does not need $p\ge1/2$, gives
$$
                       J'-L'=pr\ln(p/r)<0.
$$

Always continue on the child omitting all points chosen so far. If it has more than one row it has an abundant point by minimality. Split on any such point. The chosen child contains the empty row. Every previous positive layer consists of the rows having their **first** positive answer at a specific earlier question, and is stable under adjoining any current candidate row. All layers are union-closed. Thus (6) applies and $J-L$ drops further. Stop at the single empty row.

Consequently, for every such sequence of questions, its positive layers $W_1,\dots,W_s$ and $W_{s+1}=\{\varnothing\}$ must satisfy all the following. Set $m_j=|W_j|$.

* $W_j\vee W_k\subseteq W_j$ whenever $j<k$. The layers are pairwise disjoint and the points chosen at the questions distinguish the first positive answers.
* $m_1<m/2$ and $2m_j\ge\sum_{k\ge j}m_k$ for $2\le j\le s$. In particular $s\le1+\lfloor\log_2(m-m_1)\rfloor$.
* With $p=m_1/m$ and $r=1-p$,
$$
 \frac{1}{m^2}\sum_{j,k}m_jm_k\ln|W_j\vee W_k|
       \ \le\ \frac1m\sum_j m_j\ln m_j +pr\ln(p/r).
$$

The right side is strictly below the mean log size of the layers. This gives a test that needs only the layer sizes and their product counts. It further requires a failure of the averaged inequality among the terminal layers of **any** subsequent universal splits. In particular, no such procedure can end entirely in chains and private-marker families. The first queried bit can be erased throughout the law after its split, since it is constant within each layer and within each product.

The descent does not supply stable splits inside arbitrary positive layers. Nor do the ordered containments by themselves give the needed lower bound on the products in this argument. The unrestricted conjecture remains open.

The [two-coordinate argument](traces.md) starts by splitting **all four** traces of a suitable pair. It also identifies a limit on extending the same argument to three coordinates.

## Verification

Run `python3 -IB check_splits.py | diff -u split_checks.txt -` here. The [checker](check_splits.py) uses integer powers for (1) and rational log intervals for (2). It covers every pair of nonempty families on three labelled points for (3), all applicable splits for the density criterion there, explicit failures of both individual tests and the product identities of the stable split. The [recorded checks](split_checks.txt) are local. The general arguments and code were prepared with AI assistance and await independent review.
