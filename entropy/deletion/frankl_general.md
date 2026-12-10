# Entropy and coordinate deletion for union-closed families

**Research draft · 10 December 2026**

Let $\mathcal F$ be a finite union-closed family with nonempty union. Write $m=|\mathcal F|$, let $n$ count the distinct nonzero incidence columns and let $`p_*`$ be the maximum fraction of members containing a given element. We may retain just one representative of each column without changing $`m`$ or $`p_*`$. A counterexample means $p_*<1/2$. Sections 1 and 2 use natural logarithms.

**Frequency.** Without restrictions on $n$, each of the following implications holds.

```math
\begin{aligned}
\ln m\le45 &\quad\Longrightarrow\quad p_*>.41,\\[0pt]
\ln m\le60 &\quad\Longrightarrow\quad p_*>.405,\\[0pt]
\ln m\le90 &\quad\Longrightarrow\quad p_*>.4001.
\end{aligned}
```

In particular the last bound holds for $m\le10^{39}$. The input distributions are chosen by minimizing an exponential moment. The method also controls unions landing outside the set of possible inputs.

**Sparse families.** If $N=m-n-1$ satisfies $N\le e^{90}$, a counterexample has $m>6n+1$. Consequently $m\ge6n+2$ whenever $m\le10^{39}$ or $n\le10^{39}/5$ in a counterexample. In the second case, a violation would have $N\le5n$. The proof for $N\le121$ uses the known twelve-element and fifty-member theorems.

**Minimality and asymptotics.** In a counterexample minimizing first $m$ and then $n$, every direction has at least five pairs of members differing just there. At least two remain after removing the top and all largest members omitting individual elements. For any sequence of separating counterexamples with these two edge conditions and $n\to\infty$, we obtain

$$
\liminf m/n>10.58.
$$

These are partial results. The asymptotic statement has additional hypotheses, and the two finite bounds have explicit size cutoffs. None of the arguments assumes that any triple is present.

## 1. The exponential moment method

Write $\mathcal H$ for Shannon entropy. We start from the scalar inequality of [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689), with binary entropy $h$ in the same units,

$$
h(rs)\ge \frac{\Phi}{2}\big(s h(r)+r h(s)\big),
\qquad \Phi=\frac{1+\sqrt5}{2}.
$$

For independent copies $X,X'$ of a random member with any common law, set $Z=X\cup X'$. Use a fixed coordinate order. Let $q_i$ denote the probability of missing $i$ and $e_i$ the conditional entropy of bit $i$ given all earlier bits of $X$. For the output bit we may condition on both input histories to get a lower bound on its conditional entropy given only preceding output bits. The two conditional absence probabilities $r,s$ are independent with mean $q_i$ and $\mathbb E h(r)=e_i$. Thus

$$
\mathcal H(Z)\ge\Phi\sum_i q_i e_i .
\tag{1.1}
$$

### Choosing an input law

Let $E$ be any nonempty subset of $\mathcal F$, $N=|E|$, $H=\ln N$ and $U_0$ uniform on $E$. Suppose all column frequencies under $U_0$ are at most $P$. Order the columns by inclusion of their supports in the original family. A maximal column dominates each column below it. For $L>0$, choose a probability vector $w$ on the maximal columns minimizing

$$
\mathbb E_{U_0}e^{-L S(A)},\qquad S(A)=\sum_{i\in A}w_i.
$$

All other weights are zero. The simplex is compact. Let $\nu$ be the probability on $E$ proportional to $e^{-LS(A)}$ and put $p=\mathbb E_\nu S$. Differentiating the objective at the minimum toward the unit vector at a maximal column $i$ gives $\Pr_\nu(i\in X)\le p$. This holds for all columns by domination, and equality holds at each positive weight by averaging. In particular, $p$ is the maximum marginal under the chosen law.

Put $d=D(\nu\Vert U_0)=H-\mathcal H(X)$ and $x(A)=S(A)-p$. The log density is affine in $x$ with mean $d$ under $\nu$, whence

$$
\frac{\nu}{U_0}=e^{d-Lx},\qquad
\mathbb E_\nu e^{Lx}=e^d,\qquad
\mathbb E_{U_0} e^{-Lx}=e^{-d}.
$$

The reverse divergence is $L\mathbb E_{U_0}x-d$. Consequently

$$
0\le d\le L\mathbb E_{U_0}x\le L(P-p).
\tag{1.2}
$$

For $X,X'$ independent with law $\nu$, equality of the active marginals implies $\mathbb E x(Z)=2p-p^2-p=p(1-p)$. This identity supplies the main benefit of optimizing the weights.

### An inequality for every test function

Take $c=.38196$, $u=1-c=.61804$, so $\Phi>1/u$. By (1.1), $\mathcal H(Z)\ge(1-p)(H-d)/u$. Union closure gives $Z\in\mathcal F$. Comparing its law with the probability proportional to $e^f$ on $\mathcal F$ by nonnegativity of relative entropy yields

$$
\exp\left(\frac{H(c-p)-(1-p)d}{u}+\mathbb E f(Z)\right)
\le \frac1N\sum_{A\in\mathcal F} e^{f(A)}.
\tag{1.3}
$$

This formulation also applies when $E$ itself fails to be union-closed.

### Truncating the score

Let $t>0$ and initially use $f_0(A)=t\min(x(A),p)$. For $Lp>1$ put

$$
\Gamma=\frac{e^{tp}-1-tp}{e^{-Lp}-1+Lp}.
$$

For every real $x$,

$$
e^{t\min(x,p)}\le1+tx+\Gamma(e^{-Lx}-1+Lx).
$$

For $x\le p$ the ratio of the two exponential remainders increases in $x$. To see this, use $`e^z-1-z=z^2\int_0^1(1-v)e^{vz}\,dv`$ and cancel $x^2$, with continuity at zero. Beyond $p$ the right side increases. Thus (1.2) gives

$$
\mathbb E_{U_0}e^{f_0}\le M
=1+t(P-p)+\Gamma\big(L(P-p)-1+e^{-d}\big).
\tag{1.4}
$$

The factor of $\Gamma$ is nonnegative. To bound the loss from truncation, put $W=L(x(X)+x(X'))$. We have $\mathbb E W=0$, $\mathbb E e^W=e^{2d}$ and $L(x(Z)-p)\le W$. Hence

$$
\mathbb E f_0(Z)\ge t\big(p(1-p)-J(d)/L\big),
\qquad
J(d)=\min\left(2e^{d-1},e^{2d-1},\frac{e^{2d}-1+.022}{.4}\right).
\tag{1.5}
$$

Indeed $a_+\le e^{a-1}$ can be used on the two summands of $W$ or on their sum. For the last estimate, $.2|a|\le e^a-1-a+.022$. The maxima of the difference on the two half-lines occur at $\ln(1.2)$ and $\ln(.8)$, with respective values $1.2\ln(1.2)-.2$ and $.8\ln(.8)+.2$, both below $.022$ by the cubic upper bounds for the logarithms at these arguments. Use $.4W_+=.2 W+.2|W|$ and take expectations.

### Proof of the frequency bounds

Here $E=\mathcal F$ and $L=.6H$. We may assume $m>1$, the singleton family being immediate. If $p_*\le P$, equation (1.3) with $f=0$ gives $H(c-p)\le(1-p)d\le.6H(P-p)$. Therefore

$$
P-\tfrac52(P-c)\le p\le P.
$$

Use (1.3) with (1.4) and (1.5). A necessary inequality is

$$
\exp\left(\frac{H(c-p)-(1-p)d}{u}
+t\big(p(1-p)-J(d)/L\big)\right)\le M.
\tag{1.6}
$$

The integer verifier described in Section 2 rules this out on each of the three ranges below, using (1.2) and the indicated bound on $p$. In all checks $Lp>1$.

```math
\begin{array}{c|c|c|r}
P&H&t&\text{certified boxes}\\ \hline
.41 &[22.5,45]&9&4845\\[0pt]
.405 &[30,60]&11&2075\\[0pt]
.4001 &[45,90]&12&41525
\end{array}
```

For a smaller positive $H$, take a product of the family on disjoint copies of the ground set. This preserves union closure and the maximum frequency, and multiplies $H$ by the number of copies. The first integer multiple reaching the left endpoint lies in the interval. This proves the three frequency bounds. The verifier checks $e^{90}>10^{39}$ as well.

## 2. The residual linear bound

Identify equal columns. For each $i$ let $M_i$ be the union of all members missing $i$. In a counterexample these members exist. The complement of $M_i$ is exactly the set of columns dominated by $i$, so the $M_i$ are distinct. The family $\mathcal S$ of these rows and the full union has size $n+1$. Each maximal column occurs in exactly $n$ of these rows.

Let $E=\mathcal F\setminus\mathcal S$ and $N=m-n-1$. Every frequency in $E$ is at most $((m-1)/2-n)/N=(N-n)/(2N)$ by integrality and domination by a maximal column. In particular $N\ge n$. Assuming $m\le6n+1$ makes this at most $P=.4$. With the notation of Section 1,

$$
\frac{|\mathcal S|}{N}\le R:=1-2p+e^{-H},\qquad H=\ln N.
$$

For $13\le H\le90$ use $L=.6H$. We have $p\ge.25$. Otherwise (1.3) at $f=0$ and (1.2) imply $H(c-p-.6(P-p))\le u\ln(2+e^{-13})$, impossible since $13(.38196-.25-.09)>.61804\cdot.7$.

### Charging the removed rows

For $A=M_i$ we have $S(A)=1-w_i$ because the only maximal column that can be absent is $i$. Thus at most 100 rows of $\mathcal S$ have $S(A)<.99$. Use $f=f_0$ everywhere except on the removed rows with $S(A)\ge.99$, where we put $f=-\beta$. The right side of (1.3) is at most

$$
M+Re^{-\beta}+100e^{tp-H}.
$$

If $Z$ is one of the changed rows then $W\ge a=L(.99-2p)>0$. By Markov's inequality applied to $e^W$ and $e^W-1-W$, the event has probability at most

$$
B_0=\min\left(e^{2d-a},\frac{e^{2d}-1}{e^a-1-a}\right).
$$

The score decreases by at most $tp+\beta$ there. This gives the necessary inequality

$$
\exp\left(\frac{H(c-p)-(1-p)d}{u}
+t\big(p(1-p)-J(d)/L\big)-(tp+\beta)B_0\right)
\le M+Re^{-\beta}+100e^{tp-H}.
\tag{2.1}
$$

Together with (1.3) for $f=0$ this fails throughout the ranges below.

```math
\begin{array}{c|c|c|r}
H&t&\beta&\text{certified boxes}\\ \hline
{} [13,15]&3&.4&10116\\[0pt]
{} [15,24]&4&.4&809\\[0pt]
{} [24,40]&10&1&472\\[0pt]
{} [40,90]&12&4.5&18167
\end{array}
```

Appendix A uses a different penalty for the shorter range $4.8\le H\le13$. Since $e^{4.8}<122$, the two calculations cover all $122\le N\le e^{90}$. Appendix B closes the finite range through 121, proving the linear bound.

### Exact interval verification for Sections 1 and 2

The program `verify_frequency.py` uses closed boxes in $(H,p,d)$ with endpoints scaled by $10^{18}$. Subscripts 1 and 2 denote lower and upper endpoints. It reduces $d_2$ to at most $D_2=L_2(P-p_1)$ with upward rounding, discarding empty boxes. A valid upper bound on $M$ is

$$
1+t(P-p_1)+\frac{e^{tp_2}-1-tp_2}{L_1p_1-1}
\big(D_2-1+e^{-d_1}\big).
$$

In the exponent use $p_1(1-p_1)$ for the lower bound on $p(1-p)$, $J(d_2)/L_1$ for the upper bound on the loss, and $\max_j H_j(p_2-c)+(1-p_1)d_2$ for an upper bound on $H(p-c)+(1-p)d$. For (2.1), use $L_1(.99-2p_2)$ in place of $a$, $d_2$ in the tail and $1-2p_1+\exp(-\min(H_1,60))$ in place of $R$. The remaining positive terms are bounded above at the corresponding endpoints. The program accepts only strict contradictions, bisecting unresolved boxes. Splitting a box at a shared endpoint leaves no gap.

All calculations use integer lower and upper bounds, rounding every division outward. For $0\le z\le64$ the exponential routine evaluates the degree-18 Taylor polynomial at $z/64$ by Horner's rule. The error is at most $3/19!<100\cdot10^{-18}$. It then squares the interval six times. Negative exponents use reciprocals. No floating-point optimization or external solver is used for a proof step.

## 3. Five pairs in each direction

Suppose Frankl’s conjecture fails. Choose a counterexample $\mathcal F$ minimizing first the number of members and then the size of the ground set $U=\bigcup\mathcal F$. Write $f_z$ for the number of members containing $z$. An $i$-pair consists of $B$ and $`B\cup\{i\}`$ in $\mathcal F$ with $i\notin B$. Let $r_i$ count these pairs. Define

```math
M_i=\bigcup_{A\in\mathcal F,\ i\notin A} A,
\qquad
E=\mathcal F\setminus\bigl(\{U\}\cup\{M_k:k\in U\}\bigr).
```

Let $s_i$ count the $i$-pairs with both endpoints in $E$.

**Theorem.** Every $i\in U$ satisfies

$$
r_i\ge 5,
\qquad
s_i\ge\left\lfloor\frac{r_i}{2}\right\rfloor\ge 2.
$$

The projection argument giving $r_i\ge3$ appears in [Carvalho and Machiavelo, Theorem 3.3](https://arxiv.org/pdf/2408.11213#page=11). The additional step here deletes selected members of the projection. We include the residual count to make explicit what survives after removing the $M_k$ and $U$.

### Projection and its witnesses

There are at least two points, since the conjecture holds on a one-point ground set. The family contains $U$ by union closure. Its incidence columns are distinct, since identifying equal columns would preserve the member count and all remaining frequencies. Each $M_i$ is a member because some member omits $i$ and the family is union-closed.

Removing any inclusion-minimal member preserves union closure and leaves $U$. Indeed, a counterexample has more than one member, and a removed minimal member cannot be a union of remaining ones. If the original size were even, all frequencies would still be strictly below half after this removal. The same holds at odd size $2t+1$ if every frequency is below $t$. Hence

$$
|\mathcal F|=2t+1,\qquad \max_{z\in U} f_z=t,
\qquad \delta_z=t-f_z\ge 0.
$$

Fix $i$ and abbreviate $r=r_i$. Let $P$ be the set of lower endpoints of the $i$-pairs. For $z\ne i$ put

```math
j_i(z)=|\{B\in P:z\in B\}|,\qquad
d=\min_{z\ne i}\bigl(\delta_z+j_i(z)\bigr).
```

Deleting $i$ and identifying equal members gives the union-closed family
$`\mathcal G=\{A\setminus\{i\}:A\in\mathcal F\}`$. Each pair collapses exactly once. Thus $|\mathcal G|=2t+1-r$, and the frequency of $z\ne i$ becomes $t-\delta_z-j_i(z)$. The ground set $`U\setminus\{i\}`$ is nonempty. If $r=0$, this would be a counterexample on fewer points. Therefore $r>0$, and minimality applied to $\mathcal G$ gives

$$
t-d\ge\frac{2t+1-r}{2},
\qquad 2d\le r-1.
$$

Union of any upper endpoint with $M_i$ shows that $M_i\in P$. Call its pair distinguished. A point $z\ne i$ with $j_i(z)=0$ lies outside $M_i$. All members containing $z$ then contain $i$, while all $r$ upper endpoints omit $z$. Consequently $\delta_z\ge\delta_i+r$. Such a point cannot attain $d$.

### Deleting members after projection

We claim the following quantitative restriction for every $z\ne i$.

$$
j_i(z)=1\quad\Longrightarrow\quad
\delta_z\ge\delta_i+2d-1.
$$

Suppose $j_i(z)=1$. Only the distinguished pair contains $z$, since all lower endpoints lie in $M_i$. Consider the members

```math
\mathcal A=\{A\in\mathcal F:i\notin A,\ z\in A,\ A\subsetneq M_i\}.
```

Among the $f_i$ members containing $i$, at least $r-1$ omit $z$. Subtracting also the one member $M_i$ from the $i$-avoiding count gives

$$
|\mathcal A|\ge f_z-(f_i-r+1)-1
=r-2+\delta_i-\delta_z.
$$

For every $A\in\mathcal A$ and every $B\in P$, the union $A\cup B$ belongs to $P$ by taking the union of $A$ with both endpoints. It contains $z$, so $A\cup B=M_i$. It follows that **each $A\in\mathcal A$ contains every point $y\ne i$ with $\delta_y+j_i(y)<r$**. Indeed, outside $M_i$ one has $\delta_y\ge\delta_i+r$ as above. Inside $M_i$, a point missed by $A$ belongs to every $B\in P$, giving $j_i(y)=r$.

Order $\mathcal A$ by nondecreasing size, breaking ties arbitrarily. Any initial segment can be deleted from $\mathcal G$ while preserving union closure. To see this, fix a deleted $A$. The set $`A\cup\{i\}`$ is absent from $\mathcal F$, since its presence would give a second $i$-pair containing $z$. If $X\in\mathcal G$ and $X\subseteq A$, a lift $`X\cup\{i\}\in\mathcal F`$ would force $`A\cup\{i\}\in\mathcal F`$. Thus $X$ itself belongs to $\mathcal F$ and avoids $i$. In any representation of $A$ as a union of two proper projected submembers, one of them must contain $z$. That submember lies earlier in $\mathcal A$ and has also been deleted.

Now $L=r-2d\ge1$. If $|\mathcal A|\ge L$, delete the first $L$ members. The projected top $`U\setminus\{i\}`$ survives because every deleted member is a proper subset of $M_i$. The new size is

$$
2t+1-r-L=2(t-r+d)+1.
$$

Every point with $\delta_y+j_i(y)<r$ loses $L$ occurrences, leaving frequency at most $t-d-L=t-r+d$. All other remaining points already had frequency at most $t-r$. This produces a smaller counterexample. Hence $r-2+\delta_i-\delta_z\le |\mathcal A|\le r-2d-1$, proving the claim.

If a minimizer of $d$ had $j_i(z)=1$, then $\delta_z=d-1$ and the claim would give $d-1\ge\delta_i+2d-1$, impossible since $d\ge1$ in this case. Thus every minimizer has $j_i(z)\ge2$. It follows that $d\ge2$ and $r\ge2d+1\ge5$.

### Pairs remaining in the residual family

Among minimizers of $d$, choose $z$ maximal under inclusion of the original incidence columns. If the column of $z$ is contained in that of some $k\ne i$, containment persists after projection. Since $z$ has maximum projected frequency, $k$ must then also be a minimizer. Distinctness of the original columns and maximality force $k=z$.

Exactly $r-j_i(z)$ pairs omit $z$. None is distinguished, so none has lower endpoint $M_i$ or upper endpoint $U$. A lower endpoint cannot equal $M_k$ for $k\ne i$, since its upper endpoint would be a larger member still omitting $k$. If an upper endpoint equals $M_k$ and omits $z$, then $k\ne i$ and every member containing $z$ contains $k$. By the choice of $z$, this forces $k=z$. At most one pair has upper endpoint $M_z$. We conclude that

$$
s_i\ge r-j_i(z)-1
=r-d+\delta_z-1
\ge\left\lfloor\frac r2\right\rfloor+\delta_z.
$$

This proves the theorem.

## 4. A conditional asymptotic bound

Let $\mathcal F$ be a union-closed family of $m$ distinct sets with union $U=[n]$. Assume that the incidence columns are distinct and that each element occurs in fewer than $m/2$ members. Write

```math
M_i=\bigcup_{A\in\mathcal F,\ i\notin A} A,
\qquad
E=\mathcal F\setminus\bigl(\{U\}\cup\{M_i:i\in U\}\bigr).
```

An edge in direction $i$ is a pair $`A,A\cup\{i\}`$ of members with $i\notin A$. Let $r_i$ count all such edges and $s_i$ those with both endpoints in $E$.

**Theorem.** For any sequence of families as above with $n\to\infty$ satisfying $r_i\ge5$ and $s_i\ge2$ in every direction, we have

$$
\liminf\frac mn>10.58.
$$

Section 3 supplies the edge hypotheses under its minimality assumptions. The theorem concerns all families satisfying the stated structural conditions. It gives no numerical cutoff for an individual finite family.

**Proof.** Use base-two logarithms. For a random member $X$ of $\mathcal F$, let $X_i$ denote the membership bit at $i$, put $q_X(i)=\Pr(X_i=0)$, and write $e_X(i)=H(X_i\mid X_1,\ldots,X_{i-1})$. Thus $\sum_i e_X(i)=H(X)$. For an independent copy $X'$ we use the inequality from Section 1,

$$
\log m\ge H(X\cup X')\ge
\Phi\sum_i q_X(i)e_X(i),
\qquad
\Phi=\frac{1+\sqrt5}{2},
\qquad
\frac1\Phi=\frac{\sqrt5-1}{2}.
\tag{4.1}
$$

The upper bound follows from union closure. We may pass to a subsequence on which $m/n$ tends to the finite lower limit $c$, since an infinite lower limit already suffices.

### The first group of removed rows

Order the elements by inclusion of their incidence supports, so $j\preceq i$ means that every member containing $j$ contains $i$. This is a partial order by separation. Write $`D_i=\{j:j\preceq i\}`$. Each $M_i$ exists as a member by the frequency assumption and union closure, and $M_i=U\setminus D_i$. Thus the $M_i$ and $U$ are $n+1$ distinct members. Each maximal element in the order belongs to exactly $n$ of these members. Every element is below a maximal element, so its frequency in $E$ is at most $m/2-n$. In particular $m>2n$.

For $X$ uniform on $E$, we have $H(X)=\log(m-n-1)=\log n+O(1)$ and

$$
q_X(i)\ge 1-\frac{m/2-n}{m-n-1}.
$$

Inserting this in (4.1) and taking the limit gives $1\ge\Phi c/[2(c-1)]$, or $c\ge 3+\sqrt5$. This will ensure that the final collection of rows used for the entropy estimate still has size of order $n$.

### Choosing four edges in every direction

Taking unions of an $i$-edge with $M_i$ gives the distinguished edge $`M_i,M_i\cup\{i\}`$. Every other $i$-edge has lower endpoint in $E$ and upper endpoint either in $E$ or equal to some $M_z$ with $z\ne i$. Indeed, a lower endpoint $M_j$ for $j\ne i$ would give a strictly larger member still missing $j$. An edge ending at $U$ must start at $M_i$.

In each direction choose four edges other than the distinguished one, with at least two entirely in $E$. Make a bipartite graph with two copies of $U$. Join $i$ on the left to $z$ on the right if a chosen $i$-edge ends at $M_z$. Let $k$ be the size of a maximum matching. By the bipartite matching theorem there is a vertex cover with $k$ vertices. Write $k=\ell+r$ according as these vertices are on the left or the right.

For a direction in the left cover keep just two chosen edges entirely in $E$. For the other directions keep all four. Let $V$ be the set of endpoints of the kept edges. By the cover property, at most $r$ members of $V$ are outside $E$.

We claim that

$$
|V|\ge 1+\frac73(n-\ell)+\frac32\ell.
\tag{4.2}
$$

To see this, compress $V$ downwards in each coordinate. A compression in coordinate $j$ moves an upper endpoint to the lower endpoint whenever the latter is absent. It preserves cardinality and the number of $j$-edges. In any other direction the number of edges cannot decrease. Indeed, for two adjacent $j$-fibres in that direction, the number of edges between them is the intersection size of their two subsets of $`\{0,1\}`$. Compression makes both subsets initial segments, so the intersection has the smaller of their sizes. Repeat until no change occurs, which terminates because each nontrivial compression reduces total set size.

The resulting family $\mathcal D$ is closed under taking subsets, and the number of edges in direction $i$ is the number of members containing $i$. If at least two members contain $i$, they include $`\{i\}`$ and a pair through $i$. If at least four contain $i$, there are either at least three pairs through $i$, or a triple through $i$ and its two pairs through $i$. Consequently the contribution of $i$ to

$$
|\mathcal D|-1=\sum_{i\in U}\sum_{S\in\mathcal D,\ i\in S}\frac1{|S|}
$$

is at least $3/2$ in the first case and at least $1+2/2+1/3=7/3$ in the second. This proves (4.2). In particular

$$
|V\cap E|\ge 1+\frac73 n-\frac56\ell-r
\ge 1+\frac73 n-k.
\tag{4.3}
$$

### Removing rows supplied by the matching

For every edge $(i,z)$ of the original maximum matching take the lower endpoint $`B_{i,z}=M_z\setminus\{i\}`$ of its chosen $i$-edge. These rows belong to $E$ even if the edge was subsequently discarded. Each such row occurs at most twice in this list. Indeed, equality of two of them gives

```math
D_z\cup\{i\}=D_w\cup\{j\},
\qquad i\notin D_z,
\qquad j\notin D_w,
```

with $i\ne j$ and $z\ne w$ by the matching. Then $j\in D_z$. If $z\ne j$ we would have $z\in D_w$, hence $D_z\subseteq D_w$, contradicting $j\notin D_w$. Thus $z=j$ and likewise $w=i$, leaving at most one possible partner.

Take a set $P$ of $\lfloor k/2\rfloor$ distinct such rows. A maximal element $a$ is absent from $B_{i,z}$ only if $a=i$ or $a=z$. Each possibility occurs at most once in the matching. Therefore each maximal element occurs in at least $|P|-2$ members of $P$. By domination every element occurs in at most

$$
\frac m2-n-|P|+2
\tag{4.4}
$$

members of $E\setminus P$.

Pass to a further subsequence with $k/n\to h\in[0,1]$. Set

$$
y=1+\frac h2,
\qquad b=\frac73-\frac{3h}{2},
\qquad L=c-y-b.
$$

Here $b\ge5/6$ and $L>0$ by the first entropy estimate. By (4.3) choose a collection $\mathcal A\subseteq(V\cap E)\setminus P$ of exactly $\lfloor 7n/3-k-|P|\rfloor$ rows. Write $\mathcal Y=E\setminus(P\cup\mathcal A)$. The sizes of $\mathcal A$ and $\mathcal Y$ are $(b+o(1))n$ and $(L+o(1))n$, respectively. For each $T\in\mathcal A$ choose a direction $v(T)$ of a kept edge incident to $T$. Each direction can be used at most eight times because we kept at most four edges in it. We need the other endpoint only in $\mathcal F$.

### Counting squares

Let $T,T'$ be independent uniform rows of $\mathcal A$, and put $p_i=\Pr(i\in T)$. We will show

$$
u:=\mathbb E_T p_{v(T)}
=\Pr\bigl(v(T)\in T'\bigr)\ge\frac12-o(1).
\tag{4.5}
$$

For any family of $d\ge1$ vertices of a Boolean cube, the number of internal edges is at most $d\log d/2$. Indeed, for a uniform vertex $Z$ the conditional entropy of bit $i$ given all other bits is twice the number of $i$-edges divided by $d$. These entropies sum to at most $H(Z)=\log d$ by conditioning and the chain rule. Applied to $\mathcal F$ this gives $\sum_i r_i\le m\log m/2$.

A square consists of the four sets obtained by varying two coordinates freely while fixing the others. For a fixed $i$, the squares in $\mathcal F$ using $i$ correspond to internal edges among the $r_i$ lower endpoints of $i$-edges. Each square is counted in its two directions. The total number of squares is therefore at most

$$
\frac14\sum_i r_i\log r_i
\le\frac m8(\log m)^2=o(n^2).
$$

If $i=v(T)$ and $j=v(T')$ are different and both $i\notin T'$ and $j\notin T$, the union of each endpoint of the first edge with each endpoint of the second gives an $ij$-square. Each unordered pair of directions accounts for at most $2\cdot8^2$ ordered pairs of sampled rows. The probability of equal directions is at most $8/|\mathcal A|$. Thus with probability $1-o(1)$ at least one of $v(T)\in T'$ and $v(T')\in T$ holds. Symmetry gives (4.5).

### Projecting away the chosen rows

Let $Y$ be uniform on $\mathcal Y$, independent of $T$. Put

$$
x=\frac{1}{H(Y)}\sum_i (1-p_i)e_Y(i).
$$

Fix $T$ and write $v=v(T)$. The chain rule restricted to coordinates outside $T$ gives

$$
\sum_{i\notin T}e_Y(i)\le H(Y\setminus T)=H(Y\cup T).
$$

When $v\notin Y$, taking unions with $Y$ preserves the chosen edge in direction $v$. The orientation of $T$ on this edge is fixed, so $Y\cup T$ has at most $r_v$ possible values on this event. Otherwise it has at most $m$ possible values. Conditioning on the bit $Y_v$ gives

$$
H(Y\cup T)\le 1+\log r_v+\Pr(v\in Y)\log m.
$$

The average of $r_{v(T)}$ is at most $8\sum_i r_i/|\mathcal A|=O(\log n)$, so the average of $\log r_{v(T)}$ is $O(\log\log n)$. Averaging the last two displays and using $H(Y)=\log n+O(1)$ yields

$$
x\le\mathbb E_T\Pr_Y(v(T)\in Y)+o(1).
$$

By (4.4), uniformly over $i$,

$$
\Pr(i\in Y)\le\frac{c/2-y-bp_i}{L}+o(1).
\tag{4.6}
$$

Thus (4.5) implies

$$
x\le\frac{c/2-y-b/2}{L}+o(1)
=\frac12-\frac{y}{2L}+o(1).
\tag{4.7}
$$


### Retaining the entropy loss when a bit is missing

Here is a refinement of (4.1). Let $h_2$ be binary entropy in bits and put

```math
\kappa(r)=2r-\frac{h_2(r^2)}{h_2(r)}\quad(0\lt r<1),
\qquad \kappa(0)=\kappa(1)=0 .
```

This is continuous, as follows from the leading terms of entropy at zero and one. The power series for $g(r)=h_2(r)/r$ gives

$$
g(r)+g(s)-g(rs)
=\frac{1}{\ln 2}\sum_{k\ge1}\frac{(1-r^k)(1-s^k)}{k(k+1)} .
$$

For positive arguments apply Cauchy–Schwarz and then extend by continuity. Using the two diagonal values of this kernel gives $\kappa\ge0$ and

$$
h_2(rs)\ge r h_2(s)+s h_2(r)
-\sqrt{\kappa(r)h_2(r)\kappa(s)h_2(s)}.
$$

If $R_i$ is the conditional absence probability at coordinate $i$ in any fixed reveal order, independent copies and one more Cauchy–Schwarz give the following lower bound on the contribution from this coordinate to the entropy of the union,

$$
\big(2q_Y(i)-\mathbb E\kappa(R_i)\big)e_Y(i).
\tag{4.8}
$$

We use the following pair of scalar estimates, proved below,

$$
\kappa(r)\le .079+.27r,\qquad \kappa(r)\le .305.
\tag{4.9}
$$

For each $T\in\mathcal A$, put $v=v(T)$ and first reveal bit $v$, followed by the common order on all remaining bits. Write $e_i^{(v)}$ for the resulting conditional entropies and $R_i^{(v)}$ for the conditional absence probabilities. Moving one bit to the front increases its entropy contribution by at most one bit and can only decrease each of the other contributions. Thus $\sum_i|e_i^{(v)}-e_Y(i)|\le2$.

On coordinates in $T$ use the first bound in (4.9). Outside $T$ the second bound gives a contribution to $\mathbb E\kappa(R_i^{(v)})$ of at most $.305\Pr(v\in Y)$ from histories where $v$ is present, for $i\ne v$. When $v$ is missing, the projection outside $T$ has at most $r_v$ values. Consequently

```math
\sum_{i\notin T,\ i\ne v}
\mathbb E\big[\mathbf 1_{\{v\notin Y\}}h_2(R_i^{(v)})\big]
\le \log r_v .
```

For each $\eta>0$, continuity at the endpoints gives $\kappa(r)\le\eta+C_\eta h_2(r)$ uniformly for a finite $C_\eta$. After multiplying by $e_i^{(v)}\le1$ and summing, the error from these histories is at most $\eta H(Y)+C_\eta\log r_v$. We may omit the bit $v$ at cost $O(1)$. Average over $T$, divide by $H(Y)$, take the limit and then let $\eta$ tend to zero. The error vanishes since the average of $\log r_v$ is $O(\log\log n)$. The replacement of $e_i^{(v)}$ by $e_Y(i)$ in the main terms costs only $O(1)$ before normalization.

### Using the squares a second time

Write $\mu_i=1-p_i$ and $`B_i=\{T\in\mathcal A:i\notin T\}`$. The count of exceptional ordered pairs in (4.5) is $o(|\mathcal A|^2)$ even when we restrict both rows to $B_i$, uniformly in $i$. Thus

$$
\mathbb E_T\big[\mathbf 1_{B_i}(T)p_{v(T)}\big]\ge\frac{\mu_i^2}{2}-o(1).
$$

Indeed, the left side counts pairs with the first row in $B_i$ and its assigned direction in the second. Restricting the second row to $B_i$ and interchanging the pair proves the inequality. By (4.6),

$$
\mathbb E_T\big[\mathbf 1_{B_i}(T)\Pr_Y(v(T)\in Y)\big]
\le\frac{(c/2-y)\mu_i-b\mu_i^2/2}{L}+o(1).
$$

Write $Q(z)=1/2+(y+b)/(2L)-bz/L$ and $X=1/2-y/(2L)$. The absence probability $q_Y(i)$ is at least $Q(\mu_i)-o(1)$, and its coefficient in (4.8) after the preceding estimates is positive. Since $\log m/H(Y)\to1$, averaging (4.8) over the orders described above gives

$$
1+o(1)\ge\sum_i\frac{e_Y(i)}{H(Y)}F(\mu_i),
$$

where

```math
F(z)=2Q(z)-(1-z)(.079+.27Q(z))
-.305\,\frac{(c/2-y)z-bz^2/2}{L}.
```

The quadratic coefficient is $(-.27+.305/2)b/L<0$. Its chord between 0 and 1 is a lower bound. Write $F_0=1.73Q(0)-.079$ and $F_1=2Q(1)-.305X$. We may assume $3+\sqrt5\le c\le10.58$. In this range

$$
L(F_0-F_1)=(51230-36033h-738c)/12000>0.
$$

Using (4.7) for the mean $x$ of $\mu_i$ now gives $1\ge(1-X)F_0+XF_1$. Multiplying the difference from one by $144000L^2$ and simplifying gives the necessary condition

$$
26388c^2-294072c+394420+(54708-32220c)h+47277h^2\ge0 .
$$

The terms involving $h$ have nonpositive sum for $0\le h\le1$ and $c\ge3+\sqrt5$. The smaller root at $h=0$ is below two. The larger root gives the preliminary estimate $c\ge(12253+4\sqrt{4866159})/2199>9.58$.

### Separating the histories according to the direction bit

We strengthen the preceding calculation to exclude $c\le10.58$. We need only consider $9.5\le c\le10.58$, by the preceding quadratic. Pass to a subsequence on which $x$ has a limit, also called $x$. Put $B=b/L$ and $\gamma=.305$. Fix $T\in\mathcal A$ and again reveal $v=v(T)$ first. Write $\pi=\Pr(v\in Y)$ and, for $i\ne v$, put

```math
e_{ij}=\mathbb E\big[\mathbf 1_{\{Y_v=j\}}h_2(R_i^{(v)})\big],
\qquad j=0,1.
```

The negative term at coordinate $i$ before the last Cauchy–Schwarz in (4.8) is $(\mathbb E\sqrt{\kappa(R_i^{(v)})h_2(R_i^{(v)})})^2$. Splitting the expectation into its two parts and applying Cauchy–Schwarz separately bounds this loss by

$$
\gamma\left(\sqrt{(1-\pi)e_{i0}}+\sqrt{\pi e_{i1}}\right)^2.
$$

Set $H_Y=H(Y)$ and $x_T=\sum_{i\notin T}e_Y(i)/H_Y$, so $\mathbb E_T x_T=x$ before passing to the limit. The two sums of $e_{ij}$ over $i\ne v$ are respectively $(1-\pi)H_Y+O(1)$ and $\pi H_Y+O(1)$ since $Y$ is uniform and conditioning on one bit restricts it to a subcollection. Outside $T$, the sum of $e_{i0}$ is at most $\log r_v$. Thus inside $T$ the sum of $e_{i1}$ is at most $(\pi-x_T)H_Y+O(1+\log r_v)$, by the bounded entropy change from reordering.

Expand the square and sum. For the cross term outside $T$, Cauchy–Schwarz gives an error $O(\sqrt{H_Y\log r_v})$ before normalization. Inside $T$ use Cauchy–Schwarz with the two bounds on the sums just proved. Average over $T$ and use Cauchy–Schwarz again. Writing $P$ for a subsequential limit of $\mathbb E_T\pi$ and $V$ for one of $\mathbb E_T\pi^2$, the limiting normalized loss is at most

$$
\gamma\left(1-2P+2V+2\sqrt{\frac4{27}(P-x)}\right).
$$

Here $P\ge x$ by the projection estimate. In the cross term we used $\pi(1-\pi)^2\le4/27$. All normalized errors vanish because $\mathbb E_T\log r_v=O(\log\log n)$.

### A second moment from the square count

Inequality (4.6) gives $\pi\le X+B/2-Bp_v+o(1)$. To bound its second moment, orient each pair of distinct rows of $\mathcal A$ from $T$ to $T'$ if $v(T)\in T'$, choosing either valid orientation if both work and choosing arbitrarily if neither does. There are $o(|\mathcal A|^2)$ invalid edges by (4.5) and its proof. For $D_T$ the outdegree divided by $|\mathcal A|$, the mean of $(D_T-p_v)_+$ tends to zero. The mean of $D_T$ tends to $1/2$, and the mean of $D_T^2$ is at most $1/3+o(1)$, since each triple has at most one vertex pointing to the other two. On the range of $c$ under consideration, $X-B/2>0$. We can therefore use $D_T$ in place of $p_v$ in the upper bound for $\pi^2$ with vanishing mean error. Expanding the square yields

$$
V\le X^2+B^2/12,\qquad P\le X .
$$

For $a=2.1$ use $2\sqrt{4z/27}\le az+4/(27a)$. The coefficient of $P$ in the resulting loss bound is $a-2>0$. The positive term in (4.8), normalized, is at least $2Q(x)$ in the limit. We have proved a second affine restriction, alongside the first chord bound,

$$
\begin{aligned}
1&\ge G(x)=2Q(x)-\gamma\left(1-2X+2X^2+B^2/6+a(X-x)+4/(27a)\right),\\
1&\ge F_0-(F_0-F_1)x,\qquad 0\le x\le X.
\end{aligned}
$$

### Final algebra

Write $D=F_0-F_1>0$ and $s=\gamma a-2B$, the slope of $G$. On $9.5\le c\le10.58$ and $0\le h\le1$ the three expressions

$$
G(X)-1,\qquad F_0-1,\qquad D(G(0)-1)+s(F_0-1)
$$

are strictly positive. To verify this, multiply each by $L^3$, substitute $h=z/(1+z)$ and $c=(9.5+10.58t)/(1+t)$, and multiply by $(1+z)^3(1+t)^3$. Each resulting polynomial has degree at most three in each variable and all sixteen coefficients are strictly positive. The script `verify_polynomials.py` recovers the coefficients by exact interpolation. Positivity on the closed rectangle follows also at the upper boundaries from the leading coefficients.

If $s\le0$, then $G(x)\ge G(X)>1$. If $s>0$, the first chord requires $x\ge(F_0-1)/D$ and the third positive expression gives $G(x)>1$ again. This contradiction proves the stronger bound $\liminf m/n>10.58$. $\square$

### Verification of (4.9)

Up to $r=.7$, the diagonal Chase–Lovett inequality gives $\kappa(r)\le(2-\Phi)r$, which suffices. For $r=1-\epsilon\ge.999$ use natural entropy $h$ and $A=1+\ln(1/\epsilon)$. We have $h(r)\le\epsilon A$ and $h(r^2)\ge(1+r)\epsilon(A-\ln2-2\epsilon)$, by $-\ln(1-z)\ge z$. As $.305 A>2(\ln 2+2\epsilon)$, the ratio is at least $2r-.305$, which also proves the other bound there.

On $[.7,.999]$ the function $h(r^2)$ is concave. Indeed its second derivative is $2\ln((1-r^2)/r^2)-4/(1-r^2)<0$. Each function $(a r-b)h(r)$ for $(a,b)=(1.73,.079),(2,.305)$ is concave as well, since $h'<0$, $h''<0$ and $a r-b>0$. On intervals of length $.001$ compare the chord of the former with the tangent at the midpoint of the latter. The script `verify_scalar.py` checks both endpoints for both comparisons on all 299 intervals using rational upper and lower bounds. It reduces logarithms to $1\le z\le2$, expands in $(z-1)/(z+1)$ up to degree 31 and bounds the remaining positive terms by a geometric series. This completes the scalar verification.

## Appendix A. A shorter range for the residual entropy estimate

We prove that a separating counterexample cannot satisfy both $m\le6n+1$ and $4.8\le H=\ln N\le13$, where $N=m-n-1$. The lower endpoint includes every integer $N\ge122$ up to the stated upper endpoint. This argument uses no minimality hypothesis and no small-ground-set theorem.

### The tilted input

Use the residual family $E$ obtained by removing the full set and the $n$ largest members $M_i$ omitting individual elements. Each maximal column occurs on exactly $n$ removed rows. Every column is dominated by a maximal one, so every frequency under the uniform law $U_0$ on $E$ is at most

$$
\frac{(m-1)/2-n}{N}=\frac12-\frac{n}{2N}\le P=0.4.
$$

In this appendix take $L=5.4$, $t=2.2$ and $\beta=0.9$ throughout. These parameters are independent of the choice used for the longer interval. Use natural logarithms and put $c=0.38196$, $u=1-c$.

For completeness, choose probability weights on maximal columns minimizing $\mathbb E_{U_0}\exp(-LS)$, where $S(A)=\sum_{i\in A}w_i$. A minimizer exists by compactness. Let $\nu$ be the probability law on $E$ proportional to $\exp(-LS)$, and let $p=\mathbb E_\nu S$. Differentiation towards the point mass on any maximal column $i$ gives $\Pr_\nu(i\in X)\le p$. Equality holds on the support of $w$ by averaging. These bounds extend to all columns by domination. Put $x=S-p$, $d=D(\nu\Vert U_0)$ and $\mu=\mathbb E_{U_0}x$. Then

$$
\frac{\nu}{U_0}=\exp(d-Lx),
\qquad
0\le d\le L\mu\le L(P-p).
$$

Indeed the constant in the exponential is $d$ since $\mathbb E_\nu x=0$, and $L\mu-d=D(U_0\Vert\nu)\ge0$.

For independent $X,X'$ with law $\nu$ and $Z=X\cup X'$, we have $\mathbb E x(Z)=p(1-p)$ by equality on the support of $w$. Write $\mathcal H$ for Shannon entropy. The independent union estimate gives $\mathcal H(Z)\ge\Phi(1-p)(H-d)$, where $\Phi=(1+\sqrt5)/2>1/u$. Comparing the law of $Z$ to the distribution proportional to $e^f$ on the full family yields, for any real test function $f$,

$$
\exp\left(\frac{H(c-p)-(1-p)d}{u}+\mathbb E f(Z)\right)
\le \frac1N\sum_{A\in\mathcal F} e^{f(A)}.
\tag{A.1}
$$

For $f=0$ the right side is at most $2-2p+e^{-H}$, since $n/N\le1-2p$.

### Moment bounds

Define

$$
R(v)=\frac{v(e^v-1)}{e^v-1-v},
\qquad R(0)=2,
\qquad
g_r(v)=v(e^v-1)-r(e^v-1-v).
$$

The function $R$ is increasing. Off zero the numerator of its derivative after multiplying by $(e^v-1-v)^2$ is $(e^v-1)^2-v^2e^v\ge0$, by $2|\sinh(v/2)|\ge|v|$. Thus $g_{R(-a)}(v)\ge0$ for $v\ge-a$. For $a>0$, $1<R(-a)<2$. For $1\le r\le2$, $g_r$ is convex and increasing on $[0,\infty)$ since $g'_r(0)=0$ and $g''_r(v)=(2-r+v)e^v$.

Put $V=Lx(X)$. We have $\mathbb E V=0$, $\mathbb E e^V=e^d$, and $\mathbb E Ve^V=L\mu e^d$. Since $V\le L(1-p)$, the expectation of $g_{R(L(1-p))}(V)$ is nonpositive. This gives

$$
\mu\le m_0=\min\left(P-p,\frac{R(L(1-p))}{L}(1-e^{-d})\right).
\tag{A.2}
$$

For any $s\ge0$, take $r_s=R(-Lp-s)$. The expectation of $g_{r_s}(V-s)$ is nonnegative by $V\ge-Lp$. Increasing $\mu$ to $P-p$ gives the necessary inequality

$$
0\le e^{d-s}\bigl(L(P-p)-s-r_s\bigr)+r_s-(r_s-1)s.
\tag{A.3}
$$

Finally let $W=L(x(X)+x(X'))$, $r=R(-2Lp)$ and $g=g_r$. Independence gives

$$
0\le\mathbb E g(W)=e^{2d}(2L\mu-r)+r
\le B_0=e^{2d}(2Lm_0-r)+r .
\tag{A.4}
$$

### A penalty for large unions

Put $a=L(1-2p)>0$, $\alpha=(t(1-p)+\beta)/g(a)$, and use the test function

$$
f(A)=F(x(A)),\qquad F(x)=tx-\alpha g\big((L(x-p))_+\big).
$$

Since $S(Z)\le S(X)+S(X')$, we have $L(x(Z)-p)\le W$. Monotonicity of $g$ on the positive half-line and its nonnegativity on $[-2Lp,0]$ imply

$$
\mathbb E f(Z)\ge tp(1-p)-\alpha B_0.
\tag{A.5}
$$

Let $w$ denote the maximum of $F$ on the real line, distinct from the individual weights $w_i$. We have

```math
w=tp+\max_{z\ge0}\{tz/L-\alpha g(z)\}.
```

Write $b=w/t>0$ and $\Gamma=(e^{tb}-1-tb)/(e^{-Lb}-1+Lb)$. Then

$$
e^{F(x)}\le1+tx+\Gamma(e^{-Lx}-1+Lx).
\tag{A.6}
$$

Indeed $F(x)\le t\min(x,b)$. For $x\le b$ the ratio $(e^{tx}-1-tx)/(e^{-Lx}-1+Lx)$ is increasing, as follows by using $`e^z-1-z=z^2\int_0^1(1-v)e^{zv}\,dv`$ on both sides. For $x\ge b$ the right side of (A.6) increases from $e^{tb}$. Averaging over $E$ gives the upper bound $1+tm_0+\Gamma(Lm_0-1+e^{-d})$. The coefficient of $\Gamma$ is nonnegative since $e^{-d}=\mathbb E_{U_0}e^{-Lx}\ge1-L\mu$.

On the full set $x=1-p$, so $F(x)=-\beta$. On $M_i$ we have $x=1-p-w_i$, assigning zero weight to nonmaximal columns. This holds because the only maximal column that could be absent from $M_i$ is $i$ itself. For $v\ge0$ define
```math
\begin{aligned}
J(v)&=F(1-p-v/L)=-\beta-tv/L+\alpha\big(g(a)-g((a-v)_+)\big),
\\[0pt]
K&=\max\left(0,\sup_{v>0}\frac{L(e^{J(v)}-e^{-\beta})}{v}\right).
\end{aligned}
```

The slope $K$ is finite since $J(0)=-\beta$ and $J$ is differentiable at zero. Substituting $v=Lw_i$ gives $e^{f(M_i)}\le e^{-\beta}+Kw_i$. Summing and using $\sum_i w_i=1$, the necessary inequality (A.1) becomes

$$
\begin{aligned}
&\exp\left(\frac{H(c-p)-(1-p)d}{u}+tp(1-p)-\alpha B_0\right)\\
&\quad\le 1+tm_0+\Gamma(Lm_0-1+e^{-d})
+(1-2p+e^{-H})e^{-\beta}+Ke^{-H}.
\end{aligned}
\tag{A.7}
$$

### Reproducible check

Run `python3 -IB short.py` with Python 3.10 or later. The checker covers $0\le p\le P$ and $0\le d\le L(P-p)$ by closed boxes. It tests (A.1) for $f=0$, (A.3) for nine choices of $s$, nonnegativity in (A.4) and (A.6) after averaging, and (A.7). Each accepted box violates a necessary inequality.

Only the endpoints $H=4.8,13$ are needed. For $p\le c$ both (A.1) with $f=0$ and (A.7) have left sides nondecreasing in $H$ and right sides decreasing. Thus an exclusion at the lower endpoint persists. For $p>c$ the simple test $f=0$ cannot exclude any case. The logarithm of the left side of (A.7) minus the logarithm of the right side is concave in $H$, since the right side is of the form $A+B e^{-H}$ with $A,B>0$. Hence strict violation at both endpoints suffices. All other tests are independent of $H$.

Arithmetic uses integers scaled by $10^{18}$. Floors and ceilings make every bound outward. The exponential routine reduces the absolute argument by a factor of $64$, uses the Taylor polynomial of degree $18$ with remainder bounded by $3/19!$ on $[0,1]$, and squares six times. Negative arguments use reciprocals. The functions `rl` and `ru` bound $R(-x)$, using $2$ as an upper bound near zero.

For the maximum defining $w$, the checker first replaces $p$ by its upper endpoint, $\alpha$ by a lower bound and $r$ by an upper bound. This increases the function being maximized. Bisection brackets the maximizing $z$ for this relaxed function by bounding its derivative from both sides. Inconclusive derivative tests leave the current bracket intact. An upper bound on $w$ suffices because $\Gamma$ increases with $w$.

The checker bounds $K$ by replacing $a,\alpha$ by their upper bounds $a_+,\alpha_+$ and $`r`$ by its lower bound $r_-$ in the expression for $`J`$. Indeed $`g_r(a)-g_r((a-v)_+)`$ is nonnegative, increasing in $`a`$ by convexity on the positive half-line, and decreasing in $`r`$ by the formula for $`g_r`$. The resulting upper function $`J_+`$ is concave in $v$ and decreasing beyond $a_+$. It suffices to bound the slope on $[0,a_+]$.

Divide this interval into 24 parts, rounding the subdivision points down on the integer grid. On each part upper-bound $J_+$ by its tangent at a grid point near the midpoint, using the tangent at zero for the first part. The exponential of an affine function is convex, so its chord on each part bounds it from above. To prove $e^{J_+(v)}\le e^{-\beta}+Kv/L$ for a proposed upper bound on $K$, it therefore suffices to check each chord at its endpoints. The code takes the largest required slope. At zero the first tangent has the exact value $-\beta$, so this endpoint requires no division. Beyond $a_+$ the left side decreases and the right side is nondecreasing.

All other estimates substitute interval endpoints using monotonicity, with sign checks when multiplying by exponential factors. Any box whose estimates remain inconclusive is divided again. Both endpoint runs terminate with strict exclusions. The checker also certifies $e^{4.8}<122$.

## Appendix B. The finite range through 121 residual members

Assume a separating counterexample with $m\le6n+1$, and put $N=m-n-1$. This appendix excludes $N\le121$ by an integer search using at most four coordinates. The argument adapts the prefix tests from the earlier sparse-family analysis. It applies to every such counterexample, with either parity of $m$.

### Starting parameters

Write $D$ for the largest frequency. Remove the full set and the $n$ largest avoiding sets $M_i$, leaving $E$ of size $N$. Each maximal incidence column occurs in exactly $n$ removed rows, and every column is contained in a maximal one. Hence the largest frequency on $E$ is $k=D-n$. In particular $m\ge 2n+1$ and $N\ge n$. We use the known [12-point and 50-member exclusions](https://arxiv.org/abs/1706.06167). Thus $m\ge51$, $n\ge13$, and $N\ge25$. Also $k\ge1$, because $E$ has more than one distinct member. The program `tiny.cpp` tests the entire range

```math
\begin{gathered}
25\le N\le121,\qquad
\max\{13,\lceil N/5\rceil\}\le n\le N-2,\\[0pt]
1\le k\le\lfloor (N-n)/2\rfloor,
\qquad m=N+n+1\ge51.
\end{gathered}
```

Put $q=N-k$ and $\Phi=(1+\sqrt5)/2$. Logarithms are natural, and $h$ denotes binary entropy. We use the [Chase–Lovett scalar inequality](https://arxiv.org/abs/2211.11689)

$$
h(rs)\ge\frac{\Phi}{2}\bigl(s h(r)+r h(s)\bigr).
$$

### Greedy choice of coordinates

Choose a most frequent element first. Thereafter choose a most frequent element among members avoiding every earlier choice. Each choice may be taken maximal in the original incidence order, since extending its support can only improve its restricted frequency. The earlier coordinates have zero frequency in this restriction. If a restriction has fewer than two members before a needed split, the program reports an unresolved profile.

For a restriction with $S\ge2$ members after $a$ choices, the selected frequency is at least $\lceil S/2\rceil$ if $S\le50$ or $n-a\le12$. Otherwise the lower bound used, before outward rounding, is

```math
\min\left\{\lceil S/2\rceil,\,
 S-1-\left\lfloor\frac{(S-14)\log S}{\Phi\log(S-14)}\right\rfloor\right\}.
```

Indeed the restriction is union-closed. If it fails the conjecture, identify equal nonzero columns and let $n'$ denote their number, $D'$ the maximum frequency, and $b=S-n'-1$. We have $n'\ge13$ and $(S-1)/2\le b\le S-14$. The empty-prefix entropy estimate below gives $\Phi(S-1-D')\log b\le b\log S$. Now use monotonicity of $b/\log b$ on this range.

For an $a$-bit prefix let $P_i,F_i$ count the members of $E,\mathcal F$ with mask $i$. The first counts are $(N-k,k)$. The difference $F_i-P_i$ is $n+1-a$ for the all-ones mask, one for each mask missing precisely one bit, and zero otherwise. In particular the avoiding restriction has size $P_0+1$ at $a=1$ and $P_0$ subsequently. At $a=1$ the extra row contains every other maximal column, so subtract one from the greedy lower bound to obtain the required residual count.

In a split let $x_i$ be the number of rows of cell $i$ with the next bit present. The search requires $0\le x_i\le P_i$ and $\sum_i x_i\le k$. It also bounds the sum of $x_i$ over masks missing the first $u$ bits by the residual frequency attained when the $`(u+1)`$ st bit was chosen, for $1\le u<a$. This follows from the greedy rule, since any removed-row contribution there is the same for both candidates.

### Entropy budget

For independent uniform inputs from $E$, condition on both prefix masks. A pair of masks $i,j$ allows at most $F_{i\lor j}$ output rows. The following budget, at scale $N^2$, must be nonnegative.

$$
B_a=\sum_{i,j} P_iP_j\log F_{i\lor j}
   -\Phi q\sum_i P_i\log P_i .
$$

Zero multiplicities contribute zero. A positive multiplicity with no output is impossible. For the lower entropy estimate apply the chain rule to the union suffix and condition further at each bit on both input histories. The absence probabilities in these histories are independent copies with mean at least $q/N$. The scalar inequality gives at least $\Phi q/N$ times the input suffix entropy, which is $\sum_i P_i\log P_i/N$. With an empty prefix this also gives the estimate used on smaller restrictions above.

Three deductions from this budget are available.

1. **Suffix gain.** Use $G_a=0.529 k(q-k)$ if $`k\ge2^a`$, and zero otherwise. Just before a suffix bit let $b$ be $N$ minus the number of history classes and let $d$ be the number of classes split by the bit. Then $b$ decreases by $d\le k$. At most $b$ absent rows are in split classes, so at least $`(q-b)_+`$ rows have deterministic absence. Pairing such a row with a split class in both orders gives extra scalar slack at least $`4(1-\Phi/2)\log 2>0.529`$ per class, since a split class of size $`s`$ contributes at least $`s h(1/s)\ge2\log 2`$. If $`k\ge2^a`$, initially $`b\ge q`$ and finally $`b=0`$. The increments $`v`$ of $`(q-b)_+`$ total $q$ and satisfy $0\le v\le d\le k$. Thus $\sum d(q-b)_+\ge(q^2-\sum v^2)/2\ge k(q-k)$, since the two entries $k,q-k$ in decreasing order majorize the increments. This argument permits bits splitting no class.
2. **Diagonal loss.** If $P_i=F_i=s>0$, order that cell by increasing set size. The union rank is at least the maximum of two independent uniform ranks, whose probabilities are $v_j=(2j-1)/s^2$. Relative entropy against $v$ and monotonicity of $\log v_j$ bound the output entropy above by the entropy of $v$. Deduct $V_s=\sum_{j=1}^s(2j-1)\log(2j-1)-s^2\log s$.
3. **Zero-cell loss.** If $a\ge2$ and $2\le s=P_0\le50$, some remaining bit occurs in at least half the zero cell by the 50-member theorem. Write $u_i$ for its absence fraction in residual cell $i$. For masks $(0,i)$ with $i\ne0$, the union misses that bit with probability at most $u_i/2$, while the uniform law on the full target cell misses it with probability at least $u_i-(F_i-P_i)/F_i$. Binary Pinsker gives an entropy loss of at least twice the square of the positive part of their difference. Summing both orders, using $\sum_{i\ne0}P_i u_i\ge q-\lfloor s/2\rfloor$ and Cauchy–Schwarz, deduct

$$
\frac{4s}{N-s}\left(
\frac{q-\lfloor s/2\rfloor}{2}
-\sum_{i\ne0,\ P_i>0}\frac{P_i(F_i-P_i)}{F_i}
\right)_+^2.
$$

The suffix gain improves the lower bound. The two losses improve the upper bound on disjoint input pairs. The function `calc` checks these deductions on completed profiles.

### Testing a partial split

For $u$ equiprobable ordered pairs and $f$ possible outputs define $L(u,f)$ as the least value of $u\log(f/u)+\sum_{j=1}^f c_j\log c_j$ over nonnegative integer multiplicities totaling $u$. Convexity gives the minimum when all counts differ by at most one. Set $L(0,f)=0$. A positive count with zero capacity is impossible.

For each ordered pair of nonempty old cells $i,j$, put $w_i=P_i-x_i$, $r_i=w_i/P_i$, and similarly for $j$. Write $f,g$ for the two full child capacities of output cell $i\lor j$. The four input products are $d=w_iw_j$, $b=x_ix_j$, $c=x_iw_j$, $e=w_ix_j$. Charge the refinement cost

$$
\begin{aligned}
C_{ij}={}&P_iP_j\log(f+g)-d\log f-(b+c+e)\log g\\
&-\tfrac\Phi2 P_iP_j\bigl(r_i h(r_j)+r_j h(r_i)\bigr)\\
&+L(d,f)+L(b,g)+L(c,g)+L(e,g).
\end{aligned}
$$

For $i=j$ the code replaces the first two multiplicity losses by the diagonal loss on each corresponding child if its input and full counts agree, and by zero otherwise. Each cost remains nonnegative. The first line is $P_iP_j$ times a binary cross entropy, at least $P_iP_j h(r_i r_j)$, so the scalar inequality pays for the second line.

A necessary condition is $\sum_{i,j}C_{ij}+G_{a+1}\le B_a$. Indeed, apply the entropy estimate to the child profile with its output losses. The second line summed over all pairs subtracts $\Phi(\sum_i w_i)\sum_i P_i h(r_i)$, at least as much as the $\Phi q\sum_i P_i h(r_i)$ allowance obtained by splitting the input entropy. The comparison starts with the uncorrected parent budget to avoid double counting.

The search splits cell zero first and other occupied cells in decreasing mask cardinality. When a new nonzero cell is assigned, the output capacity for every pair with a previously assigned cell is known. Empty parent cells have fixed child counts. For each unassigned cell the search reserves the minimum of its diagonal and two zero-cell interactions taken together, dropping all other unknown costs. A branch stops only if no split can meet the budget or an integer count constraint fails.

### Replay and rounding

Run the checker with a C++17 compiler supporting signed 128-bit integers.

```sh
g++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all tiny.cpp -o tiny
./tiny
```

Logarithms are enclosed at scale $10^9$. Reduce the argument by a power of two and use the first 18 terms of $2\sum_{j\ge0} t^{2j+1}/(2j+1)$ with $0\le t\le1/3$. At scale $2^{50}$ the remaining tail is below one unit. The initial argument and its square have errors below two units, every later odd power below three units by the multiplication recurrence, and each term after division and doubling below eight units. Combining at most 15 such series gives error below $15\cdot145$ units. This and the final downward rounding justify adding two units at scale $10^9$ for an upper bound. The program brackets $\Phi$ by consecutive scaled integers using exact squares. Costs and corrections round down, available budgets round up.

The run examined 91,300 triples $(N,n,k)$. The numbers of profiles surviving the first three completed-prefix checks were 953, 3,096 and 834. The fourth split eliminated every remaining profile during refinement. This closes $N\le121$ without a minimality hypothesis.

## Scope and sources

The entropy argument starts from [Chase and Lovett, Corollary 3.2](https://arxiv.org/abs/2211.11689) in the entropy method introduced by Gilmer. The deletion argument builds on [Carvalho and Machiavelo, Theorem 3.3](https://arxiv.org/abs/2408.11213). The finite computation uses the twelve-point and fifty-member results summarized by [Hu, Theorem 1 and the paragraph following it](https://arxiv.org/abs/1706.06167). We do not rely on the reported fourteen-element computation. The prefix budgets, entropy kernel and residual projections develop the earlier sparse-family arguments in this project. These attributions identify inputs and do not assert priority.

The strongest obstruction still present in the exponential test is visible in (1.6). For a fixed cap $P>c$ and fixed test slope $t$, the relaxation permits $p=P$, $d=0$ as $H$ grows. The term $H(c-P)/u$ tends to minus infinity while the score contribution stays bounded. This is a limitation of those scalar inequalities. It does not construct a family realizing the parameters. Taking Cartesian powers preserves frequencies and only increases $H$, so it cannot remove that upper cutoff.

The [verification script](check.sh) runs the Python checks and the finite C++ search. The proof of the conditional asymptotic bound uses only the scalar and polynomial checks in addition to the analytic argument. No triples or four-set classifications are needed for any result in this note.
