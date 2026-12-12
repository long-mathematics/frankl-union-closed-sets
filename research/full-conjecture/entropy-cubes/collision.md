# A collision label and a rank bound for unions

Research draft for independent review · 11 December 2026 · [Height results](../../height/README.md) · [Earlier partition argument](adaptive.md) · [Exact checks](collision_checks.txt)

Let $\mathcal F$ be a finite union-closed family with $m>0$ nonempty members and nonempty height at most $h$. Height counts the nonempty members of a longest chain. Delete the empty member throughout. Suppose each point occurs in **at most half** the $m$ remaining members.

**Update.** [Removing low ranks from the input](trimming.md) improves the height-seven cutoff to $2^{32}$ nonempty members. The growing-height estimate below still applies.

**Theorem.** At height at most seven,
$$
                              m<2^{80}.
$$
More generally for $h\ge3$, with $M=2^{h-2}-1$,
$$
 \ln m\ \le\ 12/5+2M\big(0.263(h-1)+2/\sqrt{\mathrm e}\big). \tag{1}
$$

This replaces the [previous exponent 360](adaptive.md) at seven levels and gives $\log_2 m\le (0.263/(2\ln 2)+o(1))h2^h$ as $h$ grows. A strict counterexample to ordinary Frankl satisfies the hypothesis upon deleting its empty member by integrality. The bounds leave a large finite problem at height seven. They give no absolute upper bound on height.

We make three changes to the proof. We record a class label only if both inputs fall into that class. We use the fact that a row can be encoded by its undecided absences, saving nearly one unit of rank in the entropy error. Finally, when the two ranks differ by at most one, their union almost always has strictly smaller rank than both. This last fact uses intersection counts in the inclusion order.

## 1. Entropy accounting

Take independent uniform members $X,Y$, and let $Z=X\cup Y$, $L=\ln m$. Use one fixed order of the points. Let $P_i=(X_{<i},Y_{<i})$ be both histories just before point $i$. Write
$$
 G=\sum_i H(Z_i\mid P_i),\qquad
 G_E=\sum_i H(Z_i\mid P_i,E)
$$
where $E$ in the second expression means conditioning on a specified event of positive probability. Then $G_E\le H(Z\mid E)$ since $P_i$ determines the earlier output bits. For **any** discrete label $D$ determined by the inputs,
$$
 G\le H(D)+\sum_d\Pr(D=d)\,G_{\{D=d\}}. \tag{2}
$$
Indeed, the difference between $G$ and the sum on the right is $\sum_i I(D;Z_i\mid P_i)$, at most $\sum_i I(D;X_i,Y_i\mid P_i)=H(D)$ by the chain rule.

Let $r(X)$ be the maximum number of strict steps **up** from $X$ in the family, so $0\le r(X)\le h-1$. Write $Q_i=\Pr(X_i=0\mid X_{<i})$ and $u_i=\mathbb E[Q_i{\bf1}_{Q_i<1}]$. Put $\kappa=263/1000$. We will use
$$
 L-G\ \le\ \sum_i\min(u_i^2,\kappa u_i),\qquad
                       \sum_i u_i\le\mathbb E r(X). \tag{3}
$$
For the first inequality let $f$ denote binary entropy in nats, and $Q_i'$ the independent copy for $Y$. The difference between $2\mathbb E Q_i\,\mathbb E f(Q_i)$ and $\mathbb E f(Q_iQ_i')$ equals
$$
 \sum_{j\ge1}\frac{(\mathbb E[Q_i(1-Q_i^j)])^2}{j(j+1)}
$$
by expanding the logarithm. This is at most $u_i^2$. Conditioning on $Q_i<1$ and using concavity of $q(1-q^j)$ gives the linear estimate by the [scalar bound in Section 1](adaptive.md#1-the-entropy-cost-of-a-partition). The same rational verification gives the slightly smaller constant $0.263$ used here. Now $\mathbb E Q_i\ge1/2$ and $\sum_i\mathbb E f(Q_i)=L$.

For the second inequality, mark a point on the path of $X$ if its bit is zero and a one was still possible. Each mark strictly decreases the union of the remaining candidates. All such unions are members, ending at $X$. Thus the number of marks is at most $r(X)$, with mean $\sum_i u_i$.

## 2. Revealing only collisions

Partition the rows into classes of masses $w_j$. Use the label $D=j$ if $X,Y$ both belong to class $j$, and $D=*$ otherwise. Write $s=\sum_j w_j^2$, $G_j=G_{\{D=j\}}$. Conditional on $D=j$ the two rows are independent uniform inputs from that class. No such independence is needed on the other event. Each output belongs to the family, so (2) gives
$$
 \sum_j w_j^2(L-G_j)\le L-G+H(D).
$$
The label cost satisfies
$$
 H(D)\le\sum_j w_j^2(1-2\ln w_j)\le 2/\sqrt{\mathrm e},
$$
using $-(1-s)\ln(1-s)\le s$ and maximizing $w(1-2\ln w)$. Thus even a partition with many classes costs only a constant.

To see (1), use the [stopping construction](adaptive.md#3-thresholds-that-depend-on-depth) with $b=h-3$ and $\rho_d=(2^{b+1-d}-1)/M$. At each class start of remaining mass $v$, successively restrict to rows missing a nondeterministic point of conditional absence probability at least $\rho_{d+1}/\rho_d$, where $d$ restrictions have already been made. Stop when no such point exists or after $b$ restrictions. Take the resulting class out and repeat. A class stopping at $d$ has $w\ge v\rho_d$.

At an early stop all varying points have conditional absence probability below $\rho_{d+1}/\rho_d$ in the class. The entropy upper bound $f(qv)\le vf(q)+qf(v)$ from the nonnegative series in Section 1 gives $G_j\le 2(\rho_{d+1}/\rho_d)\ln(mw)$. At depth $b$ only two strict steps remain, so the [last two levels estimate](adaptive.md#2-the-last-two-levels-above-a-row) gives $G_j\le 12/5$. In particular, if $L>12/5$,
$$
 w^2(L-G_j)\ge w^2\frac{L-12/5}{M\rho_d}\ge wv\frac{L-12/5}{M}.
$$
The sum of $wv$ is at least $1/2$ by telescoping $v^2-(v-w)^2$. Combining with (3) proves (1).

## 3. Two rank savings at height seven

From here assume $h=7$ and $m\ge2^{80}$. First we sharpen (3) to
$$
 L-G\ \le\ \kappa(\mathbb E r(X)-1)+1/1000+\kappa/10000. \tag{4}
$$
At most 6000 points have $u_i>1/1000$. The marks determine the entire input. Read from the start, taking zero at marked positions and taking one at any other position where one is possible. There are at most $\sum_{j=0}^6\binom{6000}{j}<2^{80}/10000$ rows marked only on those 6000 points, including the no-mark case. Thus the sum of $u_i$ on the remaining points is at least $1-1/10000$. On those points we can charge at most $u_i/1000$ in (3), proving (4).

Second, write $I=r(X),J=r(Y),R=r(Z)$ and define
$$
 b(i,j)=\max(0,\min(i,j)-{\bf1}_{|i-j|\le1}).
$$
Then
$$
                         \Pr(R>b(I,J))<10^{-10}. \tag{5}
$$
Always $R\le\min(I,J)$, strictly if the inputs are incomparable. Equal ranks can give comparable inputs only in case of equality. For adjacent ranks let $d(A)$ count the strict supersets of $A$ of rank $r(A)-1$. Each pair $B,C$ counted in $\binom{d(A)}2$ determines $A$. In fact if $A'$ were a distinct common subset of that same rank, $A\cup A'$ would be a strict superset of $A$ contained in both $B,C$. The ranks force $A\cup A'=B=C$, impossible. Hence $\sum_A d(A)(d(A)-1)\le m(m-1)$. By Cauchy, $\sum_A d(A)\le m+m^{3/2}$. The exception probability is at most $3/m+2/\sqrt m$, proving (5).

## 4. Bounding the entropy off the collisions

Take the decreasing positive weights
$$
 (c_0,\ldots,c_6)=(2859,2596,2236,1824,1358,799,1)/1000.
$$
Use the probability on rows proportional to $c_{r(A)}$ to bound the entropy of $Z$ given $D=*$. By nonnegativity of relative entropy,
$$
 (1-s)G_{\{D=*\}}
 \le (1-s)(L+\ln\mathbb E c_I)-\mathbb E[{\bf1}_{D=*}\ln c_R] .
$$
Terms with zero probability are interpreted as zero. In (2), combine the logarithm of the normalizing factor with $-(1-s)\ln(1-s)$ by $x\ln(y/x)\le y-x$. Also $\mathbb E[{\bf1}_{D\ne *}\ln c_R]\le s\ln c_0$. This gives
$$
 \boxed{\quad
 \sum_j w_j^2(L-G_j-1-\ln c_0+2\ln w_j)
 \le L-G+\mathbb E(c_I-1)-\mathbb E\ln c_R .
 \quad} \tag{6}
$$

For all $0\le i,j\le6$ the [rational check](check_collision.py) verifies
$$
 \kappa\left(\frac{i+j}{2}-1\right)+\frac{c_i+c_j}{2}
                  -1-\ln c_{b(i,j)}<0.546 .
$$
By (5), replacing $-\ln c_R$ by $-\ln c_{b(I,J)}$ for the upper bound costs at most $10^{-10}\ln(c_0/c_6)<8\cdot10^{-10}$ in expectation. By (4), the right side of (6) is therefore **less than $0.548$**.

## 5. A partition giving the opposite inequality

For remaining mass $0\le v\le1$ put $i=\min(15,\lfloor16v\rfloor)$ and $t(v)=t_i$ with
$$
 1000(t_0,\ldots,t_{15})=
 (0,345,401,438,465,487,505,521,535,548,560,570,580,589,598,606).
$$
When $v<1/16$, assign **no further labels**. All remaining pairs then contribute to $D=*$, including pairs with one or both inputs in the unassigned part. Equations (2) and (6) still apply with $s$ the sum of squares of the assigned masses. The class sums need only include the assigned classes.

At each class start with $i\ge1$, write $t=t_i$, $v_0=i/16$ and $L_0=55.451<80\ln2$. Use $\rho_0=1$ and choose positive fractions satisfying, for $d=0,\dots,4$,
$$
 2L_0\rho_{d+1}\le
 \rho_d(L_0+t-2.06+2\ln(v_0\rho_d)-a_d)-2t,\qquad
 a_d=\begin{cases}0&d<4,\\ 12/5&d=4.\end{cases} \tag{7}
$$
The [checker](check_collision.py) takes the right side with a lower bound on the logarithm, divides by $2L_0$ and rounds down to ten decimal places. All fifteen recursions have $0<2\rho_{d+1}<\rho_d$ and end with $\rho_5>10^{-7}$. The fifth step only checks the last inequality.

Apply the stopping rule of Section 2 through depth four. At a stop at depth $d$, $w\ge v\rho_d$ and
$$
 L-G_j\ge L_0(1-2\rho_{d+1}/\rho_d)-a_d .
$$
At depth four this follows from $G_j\le12/5$. Since $\ln c_0<1.06$, (7) yields
$$
 \begin{aligned}
 L-G_j-1-\ln c_0+2\ln w
 &\ge t(2/\rho_d-1)\\
 &\ge t(2v/w-1).
 \end{aligned}
$$
Thus the contribution in (6) is at least $t(v)(v^2-(v-w)^2)$. The function $t$ is nondecreasing and zero on the unassigned tail. Summing over the successive intervals gives the lower bound
$$
 \int_0^1 2v t(v)\,dv
 =\sum_{i=0}^{15}\frac{(2i+1)t_i}{256}
 =\frac{17617}{32000}>0.550 .
$$
This contradicts Section 4 and proves the theorem.

## Verification and limits

Run `python3 -IB check_collision.py | diff -u collision_checks.txt -` in this directory. The [recorded output](collision_checks.txt) includes checks on all 2,479 nonempty union-closed families of nonempty subsets of a labelled four-point ground. Those checks test the mark encoding, the adjacent-rank count and (2) for a partition by rank and one point. They do not substitute for the estimates on all families. The constants in the proof use integer and rational arithmetic, with a positive series and a geometric tail for logarithms.

The adjacent-rank argument does not force a strict rank drop for widely separated ranks. The bound on marks still charges up to six steps before the encoding saving. The method has yet to exclude the finite interval left at height seven or to settle the unrestricted conjecture.

The argument and program were prepared with AI assistance and have not been independently verified.
