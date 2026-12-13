# A computer-assisted lower bound of 401 sets for a counterexample to Frankl's conjecture

[Hexagon 2612.01184v6](https://hexagonmath.org/2612.01184v6) · 13 December 2026. The proof and software await independent review.

[Manuscript](manuscript/frankl401.pdf) · [LaTeX](manuscript/main.tex) · [Changes since the 203-set paper](manuscript/README.md)

**Verification note.** This revision corrects the definition of $D_J$ in Section 4.1 and the upper chord in Section 5. The archived calculation at commit 1516739 used a lower enclosure for the left endpoint of that chord. The revised verifier rounds both endpoint values up and checks the line against both exact values. The input certificates are unchanged.

**Theorem.** Let $\mathcal F$ be a finite union-closed family of distinct finite sets, with nonempty union. If every point is in strictly fewer than half the members, then $|\mathcal F|\ge401$. The empty set counts when present.

**What makes the difference.** In a smallest failure every direction has at least five pairs of members differing only there. Choose a direction to reveal last, after the one, two or three bits used to estimate the output entropy. If that final bit is reasonably unpredictable, part of the entropy inequality has a uniform positive surplus. If it is nearly determined, the five pairs still carry a cost. Counting that cost for both the tilted input and the union output closes the gap left by the scalar estimate. The choice of direction may depend on the first bits. Section 4.1 explains why the same correction survives averaging over different choices.

The check has two size intervals, using only fifteen distinct omission witnesses throughout.

| Odd sizes excluded | Accepted parameter boxes | Boxes using the last coordinate |
|---|---:|---:|
| 31–359 | 528 | 0 |
| 361–399 | 636 | 271 |

Size enters by an explicit minimum on a closed interval. Each row of the table treats every ground with at least fifteen distinct columns simultaneously. There is no enumeration of the individual odd sizes. The conclusion also excludes even size 400 by deletion. It leaves open whether fifteen ground elements suffice for a counterexample of any larger size.

The mathematical inputs include the [fourteen-point theorem and its verification package](https://github.com/long-mathematics/frankl-union-closed-sets/tree/4f5ef2222b14a47b5170f8ff64224b1372247c20/entropy/finite/fourteen) and [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689). The [tilt proof](https://github.com/long-mathematics/frankl-union-closed-sets/tree/4f5ef2222b14a47b5170f8ff64224b1372247c20/research/finite203/tilt) and [projected triangle argument](https://github.com/long-mathematics/frankl-union-closed-sets/tree/4f5ef2222b14a47b5170f8ff64224b1372247c20/research/subset-kernels) give background. The earlier numerical 361-set claim is rechecked within this calculation. All logarithms are natural.

## 1. An extra inequality at every scale

Give the ground nonnegative weights summing to one and write $S(A)$ for the weight in a member. Choose independent members $X,Y$ of the same law $\nu$ and let $Z=X\cup Y$. For every $b\ge0$,
$$
 E e^{-b S(Z)}\ \ge\ (E e^{-b S(X)})^2. \tag{1}
$$
This follows pointwise from $S(Z)\le S(X)+S(Y)$ and independence. In particular a proposed high-entropy output cannot put arbitrarily little mass on low scores when the input frequently has low scores.

**A generalization.** Sample $k$ points independently with the ground weights, allowing repetition, and call their set $I$. Put $U_I=\Pr(X\cap I=\varnothing\mid I)$ for marks independent of the inputs. For the union of $r$ independent copies of $X$,
$$
 E(1-S(X_1\cup\cdots\cup X_r))^k
 = E_I U_I^r \ge \big[E(1-S(X))^k\big]^r .
$$
For two inputs the difference is exactly the variance over the marks. Any nonnegative mixture of these powers gives the corresponding sum of lower bounds. Taking a Poisson number of marks of mean $b$ and averaging the squares before using Jensen strengthens (1). More generally the same construction works with any independent random test set $I$.
### A test depending on the number of marks

Let $K_0$ have Poisson law with mean $b>0$ and sample $K_0$ marks. For $d\ge0$ put $R_d=e^{b-d}(d/b)^{K_0}$, taking the zeroth power as one. Its first moment is one. By the Poisson generating function,
$$
 E U_I^2=E_\nu e^{-b S(Z)},\quad
 E U_I R_d=E_\nu e^{-d S(X)},\quad
 E R_d R_e=\exp((b-d)(b-e)/b).
$$
In the first identity the expectation on the right is over two independent inputs of law $\nu$. In the second, condition on $X$ and use the probability $(1-S(X))^{K_0}$ that all marks miss it. Expand $E(U_I-\gamma R_d)^2\ge0$. This proves
$$
 E e^{-b S(Z)}\ge 2\gamma E e^{-d S(X)}-\gamma^2\exp((b-d)^2/b).\tag{1a}
$$
The output and input scales can now differ. The tangent to (1) takes $d=b$. The price keeps the dependence of avoidance on the number of marks, with a computable quadratic cost.

More generally, replacing $\gamma R_d$ by $\sum_i\gamma_i R_{d_i}$ gives the sum of linear terms and subtracts $\sum_{i,j}\gamma_i\gamma_j\exp((b-d_i)(b-d_j)/b)$. The coefficients may have either sign. This is a positive semidefinite Gram matrix calculation for every finite list of scales. Only the single-scale form (1a) is needed here.

## 2. Minimality, edges, tilt and marks

Assume there is a counterexample of size at most 400. Minimize the number of members, then the number of ground elements in the union. If the size is even, deleting an inclusion-minimal member preserves union closure and strict failure. The top survives, since failure is impossible with at most two members. Thus $m=2n+1$ is odd and $m\le399$. If necessary replace a minimal member by the empty set. This preserves strict failure and the top. Any equal nonzero columns could be merged while preserving the number of members, contradicting minimality. By the fourteen-point theorem the ground has at least fifteen points.

### Five edges in every direction

We give the [directional argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/rank-entropy/rank.tex) since the minimum required here is unrestricted. For a point $i$ let $P_i$ consist of members $A$ missing $i$ for which $A\cup\{i\}$ is present. Write $r_i=|P_i|$, $j_z=|\{A\in P_i:z\in A\}|$, $\delta_z=n-\deg(z)$ and $d=\min_{z\ne i}(\delta_z+j_z)$. The projection forgetting $i$ has size $m-r_i$ and maximum degree $n-d$. Every union-closed subfamily of the projection with nonempty union satisfies Frankl by minimality, even if the projection has lost no members. Thus $r_i\ge2d+1$.

Let $M_i$ be the union of members missing $i$. Joining an edge to any member missing $i$ gives an edge, so $M_i\in P_i$. When $j_z=0$, point $z$ is missing from $M_i$ and from all $r_i$ upper endpoints, hence $\delta_z\ge\delta_i+r_i$. Such $z$ cannot attain $d$.

Suppose a minimizer $z$ has $j_z=1$, so $d=\delta_z+1$. The only lower endpoint containing $z$ is $M_i$. Let $\mathcal D$ consist of members containing $z$ strictly inside $M_i$. At least $r_i-1$ of the members through $i$ miss $z$. Hence
$$
 |\mathcal D|\ge r_i-2+\delta_i-\delta_z\ge r_i-2d.
$$
For $A\in\mathcal D$ and $B\in P_i$, joining $A$ to both endpoints gives $A\cup B=M_i$. Thus every $y\ne i$ with $\delta_y+j_y<r_i$ belongs to every such $A$, since $y\in M_i$ and some $B$ omits it.

From the projection delete the first $r_i-2d$ rows of $\mathcal D$ in increasing size. No projected subset of a deleted $A$ could lift to a member containing $i$, since adjoining $A$ would then give an edge over $A$. A representation of $A$ by the union of two proper projected subsets would therefore use a smaller member of $\mathcal D$ already deleted. Closure and the projected top survive. The remaining size is $2(n-r_i+d)+1$. Each point with $\delta_y+j_y<r_i$ lost $r_i-2d$ occurrences, and all others had degree at most $n-r_i$ already. This contradicts minimality. Thus $d\ge2$ and $r_i\ge5$.

### Choice of weights

For each point $i$ the union $M_i$ of rows missing $i$ is present, proper and nonempty, since at least $n+1$ rows miss $i$. It misses exactly the points with column contained in column $i$. Thus the $M_i$ are distinct. A maximal column occurs in all but its own such row, and in the top. Hence $n\ge15$. With weights supported on maximal columns, any $l$ of the $M_i$ satisfy
$$
 \sum_{i\text{ chosen}} (1-S(M_i))\le1. \tag{2}
$$

Write $U$ for uniform measure on the family. For $L=1.45$, $K=3.50$, put $F(s)=e^{-Ls-Ks^2}$. Minimize $E_U\int_{S(X)}^1 F(t)\,dt$ on the simplex of weights on maximal columns. A minimum exists. Put
$$
 h=E_U F(S),\qquad d\nu=F(S)dU/h,\qquad p=E_\nu S,\qquad W=E_\nu S^2,\quad q=1-p .
$$
Differentiation towards each vertex shows its marginal under $\nu$ is at most $p$. Domination gives this for all points. Equality holds at every positive-weight point by averaging. The decreasing tilt gives $p\le E_U S\le n/m$, Jensen gives $h\ge e^{-(L+K)/2}>7/100$, and $p^2\le W\le p$. The input entropy in nats is $H(\nu)=\log(mh)+Lp+KW$.

## 3. Entropy gains and the projected triangle test

Let $\phi=(1+\sqrt5)/2$, $\lambda=\phi q$, $G=H(Z)-\lambda H(\nu)$. Reveal any listed positive-weight bits first. Their output entropy less $\lambda$ times their input entropy is a lower bound on $G$. For every subsequent bit condition on the two input histories. Its two conditional absence probabilities $a,b$ are independent and identically distributed with mean at least $q$. Apply [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689), $H_2(ab)\ge\frac\phi2(aH_2(b)+bH_2(a))$, then average. Conditioning on both input histories gives no more entropy than conditioning on output history alone. In particular $G\ge0$.

For active points let $A_i$ denote the event that point $i$ is present and put $d_{ij}=\nu(A_i\triangle A_j)/2$, $D=\max d_{ij}$, and $T=d_{ij}$ for independent indices of the optimizing weights. Direct expansion gives
$$
 ET=p-W,\quad E S(Z)=2p-p^2,\quad E S(Z)^2=p^2+2qW+ET^2.
$$
The joint output probability for two presences is $1-2q^2+(q-d_{ij})^2$. Always $ET^2\le D(p-W)$. Reveal a pair attaining $D$ to obtain the gain from input law $(q-D,D,D,p-D)$ and output law $(a,q^2-a,q^2-a,1-2q^2+a)$ with $a=(q-D)^2$.

### A continuous inequality for the second moment

Fix a range of $p$ with upper endpoint $p_+<1/2$. Write $V=p_+(1-p_+)$, and choose $B>0$, $C>0$, $k\ge0$, and an affine function $a(p)\ge0$. Define
$$
 f(d)=d(d-C),\qquad \alpha=\frac{BV}{2V+C+2k}.
$$
Suppose the following two comparisons hold. The entropy gains on the left can be checked using only the two or three displayed columns.

* For a pair at distance $d$, its gain plus $a(p)$ is at least $Bf(d)/2$.
* For a triple with each distance greater than $C$, its gain plus $a(p)$ is at least $\alpha(k^2+\sum_{j=1}^3 f(d_j))$.

Then the same $B$ can be used as the coefficient in the output price, with
$$
 \boxed{B ET^2-G\le BC(p-W)+a(p).} \tag{3}
$$
This combines the moment cost and the entropy gain before taking the worst case.

**Proof.** Among probability vectors $z$ on the active columns, maximize $M=\sum z_i z_j f(d_{ij})$, choosing a maximizer of smallest support. Every distinct support distance exceeds $C$. If a cross term were nonpositive, transferring mass between the two endpoints at fixed total would give a convex function along the segment, and an endpoint would be at least as good. Each support row has weighted mean $M$ by stationarity and averaging. For any such vector, the variance of $\sum z_i1_{A_i}$ is $pq-\sum z_i z_j d_{ij}$, so its weighted mean distance is at most $V$.

Take a largest support distance $d_*$. Singleton support gives $M=0$, which suffices. Otherwise $M>0$ and $M\le(d_*-C)V$. If $2M\le f(d_*)$, apply the pair comparison. In the remaining case, the sum of the two endpoint rows has weighted mean $2M$ and is strictly below this at both endpoint indices. Some third support index therefore gives a triangle with
$$
 \sum f(d_j)>2M+f(d_*)\ge(2+C/V)M+(M/V)^2 .
$$
As $k^2+(M/V)^2\ge 2kM/V$, the triple comparison again gives $G+a(p)\ge BM$. The original optimizing weights are among the admissible vectors, giving (3) by $ET=p-W$. This argument never replaces the input law by the auxiliary vector.

This proof strengthens the earlier projected triangle test by retaining the quadratic term in $M$ and using a tangent to it. All fifteen choices are in `rates.json`. A row $(l,h,b,c,t,u,v)$ gives $p\in[l,h]/1000$, $B=b/1000$, $(C,k)=(c,t)/10^5$, and endpoint values $(u,v)/10^8$ of $a$. The symbol $h$ in this encoding is unrelated to the input normalizer. The two comparisons are certified for the entire interval, including all nonsymmetric triples. On cells outside both triangle tests the direct bound $ET^2\le D(p-W)$ with gain zero or the pair gain suffices.

### A weighted triangle inequality using the variance of the score

This second method of proving (3) uses the actual weights throughout. For clarity write $r=p-W$ in this subsection only. Suppose $r_0\le r\le r_1$, $p\le p_+<2r_0$, $V=p_+(1-p_+)>r_0$. Draw three column indices $i,j,k$ independently with the optimizing weights, with replacement. Write $d=d_{ij},e=d_{ik},f=d_{jk}$. Conditional on the first two indices,
$$
 E_k(e+f)\ge L_*(d):=2V-\sqrt{(4V-2d)(V-r_0)}. \tag{3a}
$$
Indeed, for $v=pq$ we have $\operatorname{Var}_\nu S=v-r$ and
$$
 \operatorname{Var}_\nu(1_{A_i}+1_{A_j})=4v-2d,\qquad
 \operatorname{Cov}_\nu(1_{A_i}+1_{A_j},S)=2v-E_k(e+f).
$$
Cauchy–Schwarz gives the claim with $v,r$ in place of $V,r_0$. Replacing $r$ by $r_0$ can only decrease the lower bound. To see the same for increasing $v$ to $V$, put $a=2v-d$ and $b=2(v-r_0)$. Then $a>b\ge0$ and the gap above $d$ is $a-\sqrt{ab}=(2r_0-d)/(1+\sqrt{b/a})$, decreasing as $v$ increases. This also proves $L_*(d)>d$.

Here are the quantities for the new comparison. Use $B,C,a(p)$ as in (3), with parameters $\tau>0,\epsilon\ge0$ and $b_*=2-\tau r_1>0$. Put
$$
 g_d=d(d-C)_+,\qquad R_d(x)=b_*xg_d+\tau d x^2,\qquad
 U_d(x)=g_d(g_d+\epsilon)-R_d(x),\qquad
 w_d(x)=\frac{(U_d(x))_+}{L_*(d)-d}.
$$
For the gain $G_3$ from revealing these three bits let $x=(G_3+a(p))/B$. The finite calculation checks
$$
 \sum_{\rm cyc}\big[g_d(g_e+g_f)-R_d(x)+w_d(x)(e+f-L_*(d))\big]\le0 .\tag{3b}
$$
The sum uses each edge once. Repetitions of columns are allowed. The entropy argument gives $0\le G_3\le G$ by applying the same chain rule to the three bits alone and then to the full family, starting with those bits. A repeated bit contributes zero after its first appearance.

**Why this suffices.** Each summand is nonincreasing for $x\ge0$. In fact, with $D_d=(e+f-d)/(L_*(d)-d)\ge0$ it equals
$$
 g_d(g_e+g_f-g_d-\epsilon)+\min(U_d(x),0)+D_d\max(U_d(x),0).\tag{3c}
$$
The triangle inequality for symmetric difference gives the sign of $D_d$. Thus we may replace $x$ by the *same* $X_*=(G+a(p))/B$ in every triple before averaging. This is essential for (3a) because $w_d(X_*)$ is now fixed given $i,j$. Each correction term has nonnegative conditional expectation.

Put $M=E g_d$. Two edges sharing an index have
$E(g_d g_e)=E_i(E_j g_{d_{ij}})^2\ge M^2$.
Taking expectations in (3b) and dividing by three gives
$$
 2M^2\le b_*X_*M+\tau r X_*^2\le b_*X_*M+\tau r_1 X_*^2 .
$$
Equivalently $(M-X_*)(2M+\tau r_1 X_*)\le0$, so $M\le X_*$. Since $ET^2-Cr\le M$, this proves (3).

**Choice of correction.** For a repeated pair of indices the distances can be $d,d,0$. The expression $e+f-L_*(d)$ then equals $d-L_*(d)<0$ at either long edge. The positive part in $w_d$ cancels an excess $g_d^2-R_d$ there, with $\epsilon$ providing room close to the repeated case. At other triangles the same term may be positive. The test checks the full cyclic sum, including that cost.

The rows $(l,h,b,c,t,u,v,j,k,z)$ of `lines.json` encode $[l,h]/1000$ for $p$, $B=b/1000$, $C=c/10^5$, $\tau=t/100$, endpoint values $(u,v)/10^8$ for $a(p)$, $[r_0,r_1]=[j,k]/1000$ and $\epsilon=z/10^6$. Hereafter the symbols $r,t$ have their earlier roles as scalar prices.

## 4. Modified price and certificate

Use nonnegative $\beta_j$ at fixed scales $b_j$ and parameters $a_j$ and input scales $d_j$ specified by the triples $(b_j,100a_j,d_j)$ in the checker. The output price is
$$
 P(s)=c+As-Bs^2+\sum_j\beta_j e^{-b_js},\qquad B\ge0.
$$
The parameters $a_j$ here are independent of the affine function $a(p)$. For $T_j=E_U F(S)e^{-d_jS}$ and $\rho_j=\exp((b_j-d_j)^2/b_j)$, (1a) at $\gamma=a_j h$ gives $E e^{-b_j S(Z)}\ge2a_jT_j-a_j^2 h^2\rho_j$. Closure and relative entropy against a density proportional to $e^P$ with respect to $U$ give $1+H(Z)-\log m+E P(S(Z))\le E_U e^P$.

For $t,r\ge0$ and unrestricted $z,u,v$ set
$$
 J(s)=e^{P(s)}-ts-F(s)\left(z+us+vs^2+2\sum_j a_j\beta_j e^{-d_js}\right).
$$
Put $c_0=\max J$, $c_2=\max(J-r(1-s))$ on $[0,1]$. Use (2), count the empty member and top separately, and cancel the $T_j$ terms. With $R_2$ any proved upper bound on $ET^2$ the necessary inequality is
$$
\begin{aligned}
1+\lambda H(\nu)+G-\log m+c+A(2p-p^2)
-B(p^2+2qW+R_2)-h^2\sum_j a_j^2\beta_j \rho_j
\ \le\ h(z+up+vW)+\frac{nt+(m-l-2)c_0+lc_2+J(0)+J(1)+r}{m}.
\end{aligned} \tag{4}
$$
Take $l=15$ witnesses, regardless of the support size of the optimizing weights. The checker uses $n=(m-1)/2$ throughout. For the second interval the checker also uses the strengthening below. The new negative quadratic term in $h$ preserves concavity of the difference. For the continuous test take $R_2=ET^2$ in (4) and use (3) to replace $G-BR_2$ by the lower bound $-BC(p-W)-a(p)$. The other two modes use $R_2=D(p-W)$.

For clarity, $P''\ge-2B$, so the largest value $E$ of $e^P$ on the grid of step $1/N$ gives a global bound $E\exp(B/(4N^2))$. A lower bound for $J''$ and $(J-r(1-s))''$ is minus
$$
2BE\exp(B/(4N^2))+2|v|+18(|u|+2|v|)+80(|z|+|u|+|v|)
+2\sum_j a_j\beta_j(80+18d_j+d_j^2).
$$
Use $F\le1$, $|F'|\le9$, $|F''|\le80$. Divide this constant by $8N^2$ and add to each grid maximum. In the new terms exponential bounds round upwards in the output price and downwards in the multiplier of $F$. With scale $10^{16}$, prices stored in units of $10^{-8}$ and $a_j$ in hundredths, both $2a_j\beta_j$ and $a_j^2\beta_j$ are represented exactly. Bound $\rho_j$ above, first rounding the exponent up and then evaluating the exponential upwards. Round up its product with $a_j^2\beta_j$.

### 4.1. Selecting the final coordinate

Here we strengthen (4). Write $Y(s)=\exp P(s)$, let $\pi_A=\Pr(Z=A)$ and put
$$
 R=\sum_{A\in\mathcal F}\left[\pi_A\log\frac{\pi_A}{Y(S(A))/m}-\pi_A+Y(S(A))/m\right],
 \qquad
 D_J=\frac{nt+(m-l-2)c_0+lc_2+J(0)+J(1)+r}{m}-E_U J(S)-tE_U S.
$$
Each is nonnegative. In this section $l=15$ and the bounds $c_0,c_2$ may be rounded upwards. Expanding both quantities shows that (4) holds with $G$ replaced by
$$
 G^\#=G+R+D_J .
$$
Indeed $R=E_U Y-1-H(Z)+\log m-E_\pi P$, and $D_J$ accounts for the rest of the upper estimate on $E_U Y$. The Poisson inequalities remain available. For any $i$, the fifteen marks can be chosen to include $M_i$. Writing $w$ for the weight of $i$, the maximal-column construction gives $S(M_i)=1-w$ and $S(M_i\cup\{i\})=1$. Therefore
$$
 mD_J\ge c_2+rw-J(1-w). \tag{5}
$$
The definition of $D_J$ does not depend on the choice of those fifteen marks.

For $.370\le p\le.410$ we will certify a common number $\gamma>0$ such that
$$
 G^\#-\gamma\ge G_I \tag{6}
$$
for **every** list $I$ of one, two or three active bits, including repetitions. Here $G_I=H(Z_I)-\lambda H(X_I)$. In particular the left side is nonnegative. One may thus use $G^\#-\gamma$ throughout Section 3 in place of the upper bound $G$ on the gains. The necessary inequality (4) then has the extra term $+\gamma$ on the left after applying the same moment comparison. The direction selected below can vary with $I$, since (6) has the same left side for all lists.

Fix $I$. Write $b_i=H(X_i\mid X_{-i})$. The chain rule and conditioning give
$$
 \sum_{i\notin I} b_i\le H(X)-H(X_I)\le \log399-H_2(p)<5.35.
$$
There are at least twelve remaining points and the sum of their weights is at most one. Some $i\notin I$ of weight $w$ thus satisfies
$$
 b_i+4.75w\le(5.35+4.75)/12<.842,\qquad 0\le w<.178 .
$$
Also $b_i\le H_2(p)<.678$ since the marginal is at most $p$. Reveal $I$ first and $i$ last. Put $b=b_i$, $b'=H(Z_i\mid Z_{-i})$ and $\Delta=b'-\lambda b$. By Section 3,
$$
 G\ge G_I+\Delta .
$$

Let $a$ be the conditional absence probability of $i$ given the other input coordinates, and $d_0=\Pr(a=1)$. For two independent histories giving $a_1,a_2$, the scalar inequality in Section 3 has surplus $(1-\phi/2)H_2(a_2)$ when $a_1=1$, and the corresponding surplus when $a_2=1$. If both are one the surpluses vanish. Since $E a\ge q$, averaging gives
$$
 \Delta\ge(2-\phi)d_0 b . \tag{7}
$$

Define $\mathcal H(u,v)=(u+v)\log(u+v)-u\log u-v\log v$, with the continuous convention at zero. An ambiguous history corresponds to a complete edge with scores $s,s+w$. The ratio of upper to lower input masses is
$$
 F(s+w)/F(s)\ge e^{-8.45w}.
$$
Its contribution to $b$ is the lower input mass times $\mathcal H(1,F(s+w)/F(s))$. With $f(w)=\mathcal H(1,e^{-8.45w})$ the total lower mass of ambiguous histories is at most $b/f(w)$, whence $d_0\ge q-b/f(w)$.

For $b\ge.022$, the elementary check below gives $\Delta>.0044$. For $b<.022$ use $f(w)>.55$, so $d_0\ge q-.04$. Write $[p_-,p_+]$ for the current interval of $p$. Set
$$
 \delta=.381(.96-p_+),\qquad \alpha=\frac{7\delta-\phi(1-p_-)}8>0.
$$
Then (7) implies
$$
 \Delta=\tfrac78\Delta+\tfrac18(b'-\lambda b)
       \ge\alpha b+\tfrac18 b'. \tag{8}
$$

### 4.2. Charging both ends of an edge

For nonnegative $a_1,a_2$ and positive $u_1,u_2$,
$$
 \sum_{j=1}^2(a_j\log(a_j/u_j)-a_j+u_j)+\tfrac18\mathcal H(a_1,a_2)
 \ \ge\ \mathcal B(u_1,u_2)
 :=u_1+u_2-(u_1^{8/7}+u_2^{8/7})^{7/8}.
$$
At fixed positive sum the minimum has proportions $u_j^{8/7}$ by relative entropy. Minimizing over the sum gives the displayed value, with the zero case immediate. Apply this to the two union-output masses on each complete edge and to $u_j=Y(s_j)/m$. In a fixed direction the edges are disjoint and $b'$ is exactly the sum of their binary entropies $\mathcal H$. Unpaired rows have nonnegative contributions to $R$.

With $h_+$ the parameter box's upper endpoint of $h$, set
$$
 C(s,w)=\mathcal B(Y(s),Y(s+w))+
  \alpha\mathcal H(F(s)/h_+,F(s+w)/h_+).
$$
Both functions are homogeneous of degree one and nondecreasing in each entry. Equations (5) and (8), the edge at $M_i$ and four other edges now give
$$
 m(G^\#-G_I)\ge c_2+rw-J(1-w)+C(1-w,w)+
          4\min_{0\le s\le1-w} C(s,w). \tag{9}
$$
This is the small-$b$ case. In the other case $G^\#-G_I>.0044$. For a leaf where the earlier scalar test falls short, the checker takes $\gamma$ equal to one unit above the required correction. It requires $\gamma<.0044$ and verifies that the right side of (9) is at least $399\gamma$ for all $w\in[0,.178]$. This proves (6) on that entire box.

## 5. Checking the comparisons and the trees

The calculations use the chord and tangent method of the earlier tilt proof. Here are the details relevant to reproducing this calculation.

**Triangle.** Let $d_i$ be the distance of the pair opposite index $i$, $y$ the triple presence probability and $x=1-\sum d_i-y$. The eight input cells are $x$, the three $d_j+d_k-p+y$ for singletons, the three $p-d_i-y$ for doubletons and $y$. The eight output cells follow by inclusion-exclusion using squared absence probabilities. With $b_i=q-d_i$, these cells are
$$
 x^2,\quad b_i^2-x^2,\quad q^2-b_j^2-b_k^2+x^2,\quad 1-3q^2+\sum_i b_i^2-x^2.
$$
Order the distances and start from $p$ in its listed interval, $C\le d_i\le p_+$, $0\le y\le p_+-C$. Discard provably infeasible boxes. For $\eta(t)=-t\log t$, use tangents on the input cells and lower chords on outer intervals of the output cells clipped to $[0,1]$. Multiply the negative input bound by $\phi q$, bounding the product of deviations by the product of their radii. For each square with combined coefficient $w$ use the linearization plus $\min(w,0)$ times the squared radius. To subtract $\alpha f(d)$, round $\alpha$ up and subtract its product with the affine upper bound $f(d_0)+(2d_0-C)(d-d_0)+r^2$ at center $d_0$ and radius $r$. Include the constant $-\alpha k^2$ and the affine $a(p)$, rounding its slope down from the left endpoint. Bound the resulting affine function by its value at the center minus absolute slopes times radii. If this fails to prove nonnegativity, subdivide. The verifier fails on any unresolved small box.

**Weighted triangles.** The proof in `weighted.py` uses the same entropy calculation in `tangent.affine` but retains its affine lower bound. Order $d\ge e\ge f$. When $d\le C$ all $g$ vanish and (3b) is immediate. Otherwise start from $d\in[C,p_+]$, $e,f\in[0,p_+]$, $y\in[0,p_+-C]$ and the full interval for $p$. Tighten only by ordering, $d\le e+f$, and nonnegativity of input cells. For example $e\ge d/2$ is rounded down. Both children of each split include the dividing point.

To bound $D_d$ above, use the upper bound on $e+f-d$ and a lower bound on $L_*(d)-d$ at the largest $d$ in the box. The latter function is decreasing in $d$ since $a-\sqrt{2a(V-r_0)}$ increases in $a=2V-d>2(V-r_0)$. The code rounds the square root up by adding one integer unit to its floor. Write $D^+$ for this upper bound on the ratio.

Insert the affine bound on $(G_3+a(p))/B$ into (3c). Its five slopes are rounded down, with five units subtracted from the constant since every deviation is at most one. The constant lower bound $\min a(p)/B$ is also available. A first test uses interval bounds, grouping the sum of the first terms of (3c) as
$$
 2(g_d+g_e)g_f-g_f^2-(g_d-g_e)^2-\epsilon\sum g_d .
$$
The second test uses a nonnegative affine lower bound for $x$ on the whole box. It upper bounds the same sum by linearizing $(\sum g_d)^2-2\sum g_d^2-\epsilon\sum g_d$ at the centers of the three $g$ intervals and adding the square of the sum of their radii.

For $U_d$, denote deviations in $g_d,d,x$ by $\Delta g,\Delta d,\Delta x$ with bounds $s_g,s_d,s_x$ and central $x$ value $x_0$. In the linearization the residual is
$$
 (\Delta g)^2-b_*\Delta x\Delta g-2\tau x_0\Delta x\Delta d-\tau d(\Delta x)^2
 \le s_g^2+b_*s_xs_g+2\tau x_0s_xs_d .
$$
Apply $u\mapsto\min(u,0)+D^+\max(u,0)$ to this affine upper bound. The function is increasing. For $D^+\le1$ either branch bounds it above, and for $D^+>1$ take a chord on a crossing interval. On an interval $[u-\rho,u+\rho]$ crossing zero the chord has slope $1+(D^+-1)(u+\rho)/(2\rho)$. Rounding this slope down while anchoring at the left endpoint costs at most $2\rho$ times one slope unit.

The resulting bound is affine in $g_d,d,x$ and the other edge variables. Substitute the affine lower estimate already chosen for $x$, and upper chords or lower tangents of the convex $g_d$ according to the sign of its coefficient. For a positive coefficient round both endpoint values up. Round the chord slope down and anchor it at the right endpoint. The line then dominates both endpoint values and, by convexity, the entire graph. Check the two inequalities by integer multiplication. Finally take the center value plus the sum of absolute slopes times radii. All these steps use integers. With $S_0=10^{16}$, the affine expression has units $S_0^3$ and its slopes have units $S_0^2$. For a rounded slope add the corresponding integer radius to the constant, paying for an error of one unit in that slope. The division in $b_*$ is exact at this scale. Each test must give an upper bound at most zero or the box must be split. Any unresolved small box stops verification.

**Pair.** On $D\le.230$ use gain zero. For $.230\le D\le.480$, use the exact two-bit formula above on the mesh of step $.001$ in both variables. Replace $\eta(p-D)$ below $.020$ by its upper tangent there. This extends the estimate to artificial corners. The pure second derivatives of the gain are bounded above by 200 as in Section 6 of the earlier tilt proof. In brief, $q-D\ge.04$, each output cell is at least $.0016$, and the second derivatives of those cells have magnitude at most two. The output contribution after dropping negative curvature is at most $4\cdot2\cdot6$. The input reciprocal terms cost at most $1.1(25+2/.23+50)$ and differentiating the multiplier costs at most $2\phi\cdot4$. Subtract $.00005$ from each computed mesh gain to pay for both interpolations. The pair test for (3) subtracts a convex quadratic in $D$, so the same allowance suffices. Zero at both ends of the first interval is also checked. These estimates are valid on the pair grid $.330\le p\le.480$.

**Tree.** The root bounds $p,h,W$ in thousandths by $[0,500],[70,1000],[0,500]$. Internal nodes bisect one coordinate at the integer midpoint. A skip must contradict $p^2\le W\le p$. Each remaining leaf has a mode and a vector $10^8(c,A,B,t,z,u,v,r,\beta_1,\ldots,\beta_{19})$. Vectors ending at term 12 have seven implicit trailing zeros. Modes zero and one use direct and pair tests. Mode $j+2$ uses row $j$ of the concatenation of `rates.json` and `lines.json` with zero-based indexing and checks the same $B$. For the weighted test the entire box must satisfy the stated interval for $p-W$. The score difference is affine in $W$ and concave in $h$. Its base quadratic coefficient in $p$ is $-A-B-\phi L$. Subtract the positive part of this coefficient times the squared interval width divided by four. The direct moment cost is separately affine in $p,D,W$. In mode zero take $D$ between zero and the upper endpoint of $p$, even at artificial corners. In mode one interpolate the gain as above. The combined cost in (3) is affine. These checks cover the interior by successive endpoint chords. Size is eliminated in one step at each parameter corner as follows.

**Eliminating the size variable.** For each fixed parameter corner the only size dependence in the difference of the two sides of (4) is
$$
 f(m)=A_0\log m-D_0/m,\qquad A_0=\lambda-1,\qquad
 D_0=l(c_2-c_0)+J(0)+J(1)+r-2c_0-t/2 .
$$
The constant payment $c_0+t/2$ is subtracted separately. Since $m^2 f'(m)=A_0m+D_0$, a minimum over a whole closed interval is attained at an endpoint or, only when $A_0>0$, at $-D_0/A_0$ in the interval. The checker evaluates both endpoints. For an interior minimum it rounds the critical point down to the grid of step $10^{-16}$ for the logarithm and up for the reciprocal, using $D_0<0$. The signs of $A_0$ determine the log rounding at the endpoints. This uses the downward-rounded multiplier $\lambda$ on the entire nonnegative input entropy. It is legitimate to take all size minima at the corners before interpolating since the corner bounds then hold for each fixed size in the interval. In particular there is no loop through the integer sizes or size-specific list of certificates.

**Rounding.** The scale is $10^{16}$. Grid squares and the tilt exponents are exact for $N=1000,4000,10000,20000$. Price products are rounded outwards. For exponentials use a degree-18 Taylor sum at a nonnegative argument reduced by 1024, add one unit for the remainder $3/19!<10^{-16}$, square ten times and use reciprocals for negative arguments. Logarithms use range reduction to $[1,2]$ and the lower series for $2\operatorname{atanh}((x-1)/(x+1))$ through degree 35. The series tail is under one unit. The argument rounding and geometrically discounted Horner operations cost under 100 units on this interval. The log and entropy padding of 10,000 units covers the accumulated error including negative powers of two. The scalar comparison reserves a further $10^{-8}$. See the linked tilt proof for the common rounding estimates.

### 5.1. Last-coordinate computations

All computations in §§4.1–4.2 are in `edge.py`. In the selection test $w$ runs through 1,780 consecutive intervals of width $.0001$. Use the right endpoint for a lower bound on the decreasing $f$ and the left for an upper bound on $b\le\min(.678,.842-4.75w)$. The lower bound $.381 b(.590-b/f)$ is concave in $b$ at fixed $f$. The checker tests the endpoints of its remaining interval starting at $.022$, and also verifies $f>.55$. The entropy bounds at $.370$ and $.410$ follow by evaluating $\mathcal H(p,1-p)$ with logarithm padding, using monotonicity on this interval.

The test for (9) uses the same grid caps as (4). Denote the upper estimate of $J$ at mesh point $j/N$ by $f_j$ and the interpolation allowance by $e$. Then $c_2=e+\max_j(f_j-r(1-j/N))$. For a weight range $[l,u]$, subtract from $c_2$ the same padded maximum restricted to grid indices from $\lfloor(1-u)N\rfloor$ to $\lceil(1-l)N\rceil$. This gives a lower bound for the first three terms of (9). The same interpolation allowance works on each grid cell. In the rounding of (4) use this particular $c_2$, including its padding.

For any interval of scores, a lower bound on $P$ is the minimum of its quadratic part at the two endpoints plus each exponential term evaluated at the right endpoint. A lower bound on $F$ is its right endpoint value. Round downwards. For the special edge use the score intervals $[1-u,1-l]$ and $[1,1]$. For the other edges use a rectangle $s\in[a,b]$, $w\in[l,u]$ clipped to $s+w\le1$. Enclose the scores by $[a,\min(b,1-l)]$ and $[a+l,\min(1,b+u)]$. Empty rectangles can be discarded. The recursion initially uses the full ranges and splits either coordinate in two until the lower bound suffices. A failed or unresolved rectangle cannot certify a leaf.

The functions $\mathcal H,\mathcal B$ are concave by the entropy perspective and convexity of the norm, respectively. By symmetry and homogeneity one needs only their values at $(1,t)$, $0\le t\le1$. Chords between tabulated lower estimates at multiples of $.001$ give lower bounds in between. For the norm term the program takes an upper seventh root for $t^{8/7}$ and then an upper eighth root for $(1+t^{8/7})^{7/8}$. These roots use integer powers and comparisons. For the entropy table use the same directed log estimates as in the scalar test. All terms in (9) have nonnegative coefficients.

## 6. Reproduction and scope

Run the following in Bash from `research/finite401` in a repository checkout or from the directory containing the extracted verification files. Python 3.10 or later with assertions enabled suffices. No solver is required. The optional argument sets the number of workers. The full replay checks the triangle comparisons, both size intervals and the diagnostics against the saved output in `replay.txt`.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 8 | diff -u replay.txt -
~~~

For a shorter check of the size calculations using the supplied triangle parameters, run `python3 -IB parallel.py 8`. The full command also proves the triangle comparisons over the continuous domains and runs the diagnostics. The two trees skip 42 and 50 impossible boxes respectively.

The fifteen projected comparisons cover 549,316 evaluated boxes. The twenty-five weighted comparisons cover 28,512,085. The four additional weighted comparisons beyond the earlier calculation are the last four entries of `lines.json`. The diagnostics include 7,018 direct convolutions of three-bit laws, 43,248 decimal comparisons for the modified prices, 8,002 decimal checks of the two edge functions and 1,200 direct union tests of the conditional entropy and output penalty. A floating point calculation samples the correction independently on the new tree. These diagnostics supplement the integer certificates.

A smallest counterexample with at most 400 members would have odd size between 31 and 399. The two verified intervals contradict its existence. Thus a counterexample must have at least **401 sets**. The argument does not settle size 401 or the exclusion of a fifteen-point ground. Independent review should cover the written reductions, their implementation and the external inputs.
