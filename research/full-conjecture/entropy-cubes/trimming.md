# A cutoff of $2^{32}$ nonempty members at height seven

Research draft for independent review · 12 December 2026 · [Height results](../../height/README.md) · [Previous cutoff](collision.md) · [Exact checks](trimming_checks.txt)

**Theorem.** Let a finite union-closed family have $m>0$ nonempty members and at most seven nonempty members in any strict inclusion chain. If every point occurs in at most half of the **nonempty** members, then
$$
                              m<2^{32}.
$$

This improves the [previous $2^{80}$ bound](collision.md). A strict counterexample to ordinary Frankl satisfies this hypothesis after removing the empty member, by integrality. This leaves a finite problem, potentially still very large. The proof applies whether or not a three-element member occurs.

We discard some low ranks from the **inputs** to an entropy inequality. A count of short generating lists shows that these ranks carry little information, so the remaining inputs satisfy a stronger weighted frequency inequality. We still allow all ranks in the output. A long line changes which ranks we discard but gives two other savings. The numerical inequalities in Sections 4 and 5 use [a rational verifier](check_trimming.py).

## 1. A weighted count of generators

Delete the empty member and identify points with identical incidence columns. Complement each remaining member in the union of the family. This gives an intersection-closed family $G$ with bottom $\varnothing$, distinct columns and maximum rank six. Rank is the largest number of strict steps up from the bottom. Write $r(Y)$ for the rank of $Y$. Each point belongs to at least $m/2$ members of $G$. A rank-one member is a singleton by separation. Thus two different points in a rank-two member generate it under closure. Call such members lines. Closure of a set lying in a member is the intersection of its supersets in $G$.

**Lemma.** On the points place nonnegative weights $b_i$ of total at most $L$. Suppose each member of rank less than $d$ has weight at most $M$, for a positive integer $d$. For any collection of $N>0$ members of ranks at most $d$,
$$
                    \frac1N\sum_Y b(Y)\le M+L N^{-1/d}.                 \tag{1}
$$

Indeed for $b(Y)>M$, form a list of $d$ points of $Y$. Until the current closure reaches $Y$, choose each point outside the closure of its predecessors. Every proper closure in $Y$ has rank less than $d$. If the closure reaches $Y$ early, allow arbitrary points of $Y$ for the rest of the list. At every step the available weight is at least $b(Y)-M$. The final closure is $Y$ by strict increase until reaching it. Lists for different $Y$ are disjoint. Summing their product weights gives $\sum_Y(b(Y)-M)_+^d\le L^d$. Jensen's inequality proves (1). The proof works at arbitrary height.

Assume henceforth that $m\ge 2^{32}$, and put $L=\ln m>22.18$. For a random member under **any** input law let $e_i$ be its conditional bit entropy given previous bits in a fixed order. Then $\sum_i e_i\le L$. The sum on any set of points is at most the entropy of the projection there, by conditioning. In particular $e(Y)$ is at most the log of the size of the lower interval of $Y$, since intersection with $Y$ is that projection.

Use the following two cases. Remove all members of rank at most $d$ from the input. Denote the removed fraction by $w$, the remaining fraction by $v=1-w$.

| Case | $d$ | Bound $M$ on $e(Y)$ below rank $d$ | $C$ |
| --- | ---: | ---: | ---: |
| Every line has at most 29 points | 3 | $\ln 31$ | 14 |
| Some line has at least 30 points | 2 | $\ln 2$ | 19 |

A line has at most its points as nonempty proper members. This gives the first bound.

## 2. The effect of removing the low ranks

For any of these entropy weights, the average weight on the removed members is at most
$$
                 M+E,\qquad E=L/(mw)^{1/d}.
$$
If $w\ge .001$ then $E<.14$ by monotonicity in $m$ and the bound at $2^{32}$. First apply this to the uniform law on **all** members. Their average weight is at least $L/2$ by the marginals, whereas the removed members average less than $L/3$ and the others at most $L$. Thus $v\ge 1/4$, also immediate if $w<.001$.

Now let $X,Y$ be independent uniform inputs from the retained members. From here $e_i$ refers to $X$, and $q_i=\Pr(i\in X)$. The sum of the $e_i$ is $L+\ln v$. Apply the original marginal inequalities with these new weights and subtract the contribution of the removed members. This gives
$$
 2\sum_i q_i e_i \ge \frac{L+\ln v-2w(M+E)}{v}
             \ge L+Cw-.001.                                         \tag{2}
$$
For the last step use $\ln v\ge -w-w^2/(2v)$ from the series. If $w\ge .001$ then $L-2M-2E-1>C\ge 1/(2v)$. If $w<.001$, first use the same comparison with $E$ replaced by zero. The omitted error $2wE/v$ is below $.001$ since $wE$ increases in $w$ and $v>.999$.

## 3. Coding the input

Let $Z=X\cap Y$ and $P_i=(X_{<i},Y_{<i})$. Write
$$
 B=\sum_i H(Z_i\mid P_i),\qquad I=r(X),\quad J=r(Y),\quad R=r(Z).
$$
Write $Q_i=\Pr(i\in X\mid X_{<i})$, with $Q'_i$ its independent copy for $Y$. Set $u_i=\mathbb E[Q_i{\bf1}_{Q_i<1}]$. With binary entropy $f$ put
$$
 D(s,t)=t f(s)+s f(t)-f(st),\qquad D_i=\mathbb E D(Q_i,Q'_i).
$$
By [the scalar calculation](collision.md#1-entropy-accounting) with $\kappa=.263$,
$$
 B=2\sum_i q_i e_i-\sum_i D_i,\qquad D_i\le\min(u_i^2,\kappa u_i).
$$
The power series there also gives $D(s,t)\le\sqrt{D(s,s)D(t,t)}$.

In the long-line case reserve two initial bits as specified below. Otherwise start with no initial bits. Let $h(X)$ be the number of ones among the initial bits. The closure of these ones has rank at least $h(X)$. On all subsequent bits mark each one when a zero was possible. The intersection of all remaining candidate members increases strictly at each mark, and ends at $X$. Thus the number of marks is at most $I-h(X)$. The initial bits and set of marked positions determine the input by reading in order and taking zero whenever possible at an unmarked position.

Here is a sharper error estimate for these subsequent bits, called the tail. Pick the 32 largest tail $u_i$ (pad with zeros if needed), and let $b$ be the next largest, zero if absent. At most $4\sum_{j=0}^6\binom{32}j$ inputs have marks only in the selected positions. Write $\epsilon$ for this bound divided by $vm$. The sum of $u_i$ on the remaining tail positions is at least $1-\epsilon$. On the 32 positions the saving over $\kappa\sum u_i$ is at least
$$
 \sum u_i(\kappa-u_i)_+\ge b(32\kappa-6)\ge b .
$$
On the others the saving is at least $(\kappa-b)(1-\epsilon)$, since $33b\le6$. In total
$$
             \sum_{\rm tail}D_i\le \kappa(\mathbb E[I-h(X)]-1)+.002,   \tag{3}
$$
using $\kappa\epsilon<.002$.


**Initial bits on a long line.** Fix a line $T$ of size $t\ge30$. A member either contains $T$ or meets it in at most one point. In the full uniform law the fraction containing it is therefore at least $(t-2)/(2(t-1))\ge14/29$ by summing marginals on $T$. The only removed member containing it is $T$ itself. Thus for the new input law
$$
                  a=\Pr(T\subseteq X)\ge(14/29-1/m)/v>.482 .
$$
Read first the two points of $T$ with smallest probabilities of being alone on $T$, in increasing order of those probabilities $b_1,b_2$. Then $b_1\le(1-a)/t$ and $b_2\le(1-a)/(t-1)$. The first bit costs $D_1\le\kappa(a+b_1)$. On the second bit, use the square-root bound for $D$ and
$$
 \sqrt{D(s,s)}\le\min\{s,\sqrt{(2\ln2)(1-s)}\}.
$$
The first bound follows from the series, and the second from
$D(s,s)=(1-s)((1-s)\ln(1-s)+(1+s)\ln(1+s))$.
Conditioning on the first bit and using the second bound on a one and the first on a zero gives
$$
 D_2 \le \left(\sqrt{(2\ln2)(a+b_1)b_1}+b_2\right)^2 < .017.
$$
Indeed $(a+b_1)b_1\le (1-(t-1)b_1)b_1\le1/(4(t-1))$. Since $\mathbb E h(X)=2a+b_1+b_2$, the saving $\kappa\mathbb E h(X)-D_1-D_2$ exceeds $.109$.

Combining (2) and (3), with $\sigma=0$ for short lines and $\sigma=.109$ for a long line, gives
$$
                    L-B\le\kappa(\mathbb E I-1)-Cw-\sigma+.003.       \tag{4}
$$

## 4. Using the distribution of ranks

Partition any portion of the retained inputs into classes of probabilities $s_j$. Give a pair of inputs label $j$ when both are in class $j$, and a single default label otherwise. On label $j$ let $B_j$ be the same conditional entropy sum as $B$, computed under that event. Suppose $R\ge l_j$ on this event. Take positive nonincreasing weights $c_0,\ldots,c_6$ with $c_i=C$ for $i\le d$. Then
$$
 \sum_j s_j^2\big(L-B_j-1-\ln c_{l_j}+2\ln s_j\big)
 \le L-B+\mathbb E_{\rm full} c_{r(X)}-1-\mathbb E\ln c_R .           \tag{5}
$$
Here the full expectation uses the original uniform law on all $m$ members. To see this, revealing the label can cost at most its entropy, by the chain rule applied to both inputs as in [the collision proof](collision.md#1-entropy-accounting). Put $p=1-\sum_j s_j^2$. Under the default label the conditional entropy sum is at most the output entropy there, hence at most the cross entropy for the law on $G$ proportional to $c_{r(Z)}$. The normalizing factor is $m\mathbb E_{\rm full}c_{r(X)}$. Use $p\ln(\mathbb E_{\rm full}c_{r(X)}/p)\le\mathbb E_{\rm full}c_{r(X)}-p$ and $\ln c_R\le\ln c_{l_j}$ on label $j$. This yields (5), including $p=0$ by continuity.

Write
$$
 b(i,j)=\min(i,j)-{\bf1}_{|i-j|\le1}\qquad(i,j>d).
$$
As in [the rank count](collision.md#3-two-rank-savings-at-height-seven),
$$
 \Pr(R>b(I,J))\le 3/(vm)+2/\sqrt{vm}.
$$
Indeed, equal ranks give an exception only on identical rows. Count for each retained row its retained subsets one rank lower. Any two distinct such subsets determine the row by taking the closure of their union. The sum of the counts is at most $vm+(vm)^{3/2}$ by counting pairs and using Cauchy's inequality. This controls the two orders of adjacent comparable inputs. For $.001\le c_i\le19$ the resulting error in the log term is below $.001$.

Since $\mathbb E_{\rm full} c_{r(X)}\le Cw+\mathbb E c_I$, the $Cw$ cancels in (4) and (5). For $p_i=\Pr(I=i)$ the right side of (5) is at most
$$
                 p^\mathsf{T} A p-\sigma+.004,\qquad
 A_{ij}=\frac{\kappa(i+j-2)+c_i+c_j-2}{2}-\ln c_{b(i,j)}.             \tag{6}
$$
It matters that both ranks have the **same** law and are independent. We choose the weights after specifying this law.

The [checker](check_trimming.py) proves the following bounds for every probability vector on ranks $d+1,\ldots,6$. Each has some nonincreasing $c$ with minimum at least $.001$ and the indicated coordinate caps.

| $d$ | $c_0,\ldots,c_d$ | Caps for $c_{d+1},\ldots,c_6$ | $p^\mathsf{T} A p$ below | Upper bound in (5) |
| ---: | ---: | --- | ---: | ---: |
| 3 | 14 | $4,3,.001$ | .035 | .04 |
| 2 | 19 | $6,3.5,3,.001$ | .255 | .151 |

Starting with the standard probability simplex, bisect a longest edge until a single choice of $c$ works throughout the piece. Replacing each endpoint in turn by the midpoint covers the whole piece, according to which endpoint has smaller barycentric coordinate. For vertices $x,y$ of one piece the checker bounds every $x^\mathsf{T} A y$, including $x=y$. Convex combinations then give the same bound everywhere in that piece. The choice routine only proposes weights. The certificate uses explicit inequalities at all vertex pairs on 26 and 515 pieces respectively.


## 5. A lower bound from the classes

All masses here are measured under the retained input law. Use the following pools and caps $K_j$, with $j$ now denoting the **depth** within a pool. In the long-line case take a pool of mass $\lceil .482vm\rceil/(vm)$ from rows containing $T$ and use all other retained rows as the other pool. By Section 3 this is possible, and rounding costs less than $.001$.

| Pool | Guaranteed mass $s$ | Initial rank $l$ | Caps $K_0,\ldots,K_{4-l}$ |
| --- | ---: | ---: | --- |
| Short lines, all retained rows | 1 | 0 | $14,14,14,14,4$ |
| Long line, selected rows containing $T$ | .482 | 2 | $19,6,3.5$ |
| Long line, remaining rows | .517 | 0 | $19,19,19,6,3.5$ |

Starting with the remaining rows of one pool, a restriction keeps those containing a chosen varying point. It strictly increases the intersection of the candidate rows. Thus after $j$ restrictions the intersection has rank at least $l+j$. In particular two rows from the resulting class have intersection of rank at least $l+j$, so we can use $K_j$ in place of $c_{l+j}$ in the left side of (5) for a lower bound.

At each class start let $z$ be the remaining pool mass and $i=\min(63,\lfloor64z/s\rfloor)$. Use $t$ given by entry $i$ of the corresponding 64-entry table in the checker, divided by 1000, with indexing from zero. Where $t=0$ assign no more labels in this pool. Otherwise put $z_0=is/64$, $L_0=22.18$. The checker constructs positive thresholds $\rho_0=1,\ldots,\rho_{4-l}$ with $z_0\rho_j\ge.0001$. For $j<4-l$ let $a_j=\rho_{j+1}/\rho_j<1/2$ and $g_j=0$. At $j=4-l$ let $a_j=0$, $g_j=1.42$. The thresholds satisfy
$$
 \rho_j\big(L_0+t-1-\ln K_j+2\ln(z_0\rho_j)
                   -2a_j(L_0+\ln(z_0\rho_j))-g_j\big)\ge 2t.         \tag{7}
$$
For example at a nonfinal depth, solve the linear inequality for $\rho_{j+1}$ with a lower bound for $\ln(z_0\rho_j)$ and an upper bound for $\ln K_j$, rounding the resulting upper endpoint down. The coefficient of the mass logarithm in (7) is positive.

At depth $j<4-l$ restrict on any varying point present in at least fraction $a_j$ of the current candidates. Stop if there is none, or on reaching depth $4-l$. At either kind of stop, remove the resulting class from the remaining pool and repeat. A class stopping at $j$ has mass $u\ge z\rho_j$ and size $N=uvm\ge10^5$. For two independent inputs from the class the entropy sum in (5) satisfies
$$
                           B_{\rm class}\le 2a_j(L+\ln u)+g_j.       \tag{8}
$$
At an early stop, the scalar inequality $f(st)\le t f(s)+s f(t)$ bounds the sum by twice the sum of class bit entropies weighted by class marginals. The varying marginals are below $a_j$, and the bit entropies sum to $\ln N\le L+\ln u$.

At the final depth at most two strict steps remain above the common intersection. Here is the [two-step estimate](adaptive.md#2-the-last-two-levels-above-a-row) with the larger minimum class size. Two distinct varying incidence patterns share at most one class row. Otherwise the intersection of two distinct common rows lies strictly below at least one of those rows and contains the intersection of each pattern's rows. Those two pattern intersections differ, since each determines its pattern within the class. At least one is strictly below the intersection of the common pair and strictly above the intersection of the class. This gives three strict steps. Keep only the first bit of each pattern, since subsequent copies have zero conditional entropy. For the sum of class bit entropies on a random class row, with mean $S$, the second moment gives
$$
                 S^2\le (\ln 2)S+(\ln N)^2/N .
$$
The diagonal terms use the bound $\ln 2$ on a bit, and the cross terms use the common-row count. Thus $S<.71$, giving $B_{\rm class}\le2S<1.42$.

By (7) and (8) the contribution of this class to (5) is at least
$$
 u^2\big(L-1-\ln K_j+2\ln u-2a_j(L+\ln u)-g_j\big)
                       \ \ge\ t\big(z^2-(z-u)^2\big).
$$
Indeed after adding $t$ to the bracket it is nondecreasing in $L$ and $u$, and at least $2t/\rho_j$ since $u\ge z_0\rho_j$. Use $u\ge z\rho_j$. Each table is nondecreasing, so summing over the successive intervals $[z-u,z]$ lower-bounds the integral of $2z\,t(z)$ from zero to $s$. For table entries $t_i$ after division by 1000, this integral is
$$
                     (s/64)^2\sum_{i=0}^{63}(2i+1)t_i.
$$
The short-line integral exceeds **.05**, contradicting the upper bound **.04**. The two long-line integrals together exceed **.16**, contradicting **.151**. This completes the proof.

## Verification and scope

Run `python3 -IB check_trimming.py | diff -u trimming_checks.txt -` from this directory. The [recorded results](trimming_checks.txt) include both simplex subdivisions and all three rational integrals. Logarithms are enclosed by reducing to $1\le x\le2$ and using $2\sum_{j\text{ odd}}y^j/j$ with $y=(x-1)/(x+1)$, bounding the tail from $j=27$ by $2y^{27}/(27(1-y^2))$. The earlier [collision checker](check_collision.py) verifies the scalar coefficient and exercises the rank and label inequalities. The numerical checks use only the Python standard library and require assertions enabled.

These checks verify the displayed numerical estimates. They do not formally verify the mathematical proof or enumerate the surviving families. The draft and code were prepared with AI assistance. Height seven and the unrestricted conjecture remain open.
