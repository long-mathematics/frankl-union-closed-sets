# Frequency at each point of degree three

**Theorem 2.** Let $\mathcal H$ be a finite linear $k$-uniform hypergraph of maximum degree at most three. Linearity means that two different generators meet in at most one point. Let $\mathcal F$ consist of all distinct unions of generators, including the empty union. For $k\ge8$, every point of degree three belongs to more than half the members of $\mathcal F$.

The following lower bounds are for individual points of degree three. The numbers are rounded down.

| $k$ | $a_{k-3}$ | $a_{k-2}$ | $a_{k-1}$ | Frequency fraction |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 0.70507150 | 0.79837421 | 0.86162084 | 0.52182368 |
| 9 | 0.79837421 | 0.86162084 | 0.90586718 | 0.61328234 |
| 10 | 0.86162084 | 0.90586718 | 0.93615497 | 0.68518446 |
| 11 | 0.90584005 | 0.93602085 | 0.95660946 | 0.73868410 |
| 12 | 0.93582742 | 0.95643659 | 0.97022524 | 0.77691898 |
| 13 | 0.95622658 | 0.97008606 | 0.97926372 | 0.80373210 |
| 14 | 0.96992135 | 0.97917427 | 0.98535491 | 0.82255388 |
| 15 | 0.97906816 | 0.98530396 | 0.98952274 | 0.83591146 |

## Deleting points and counting coverage

Write $\pi_S$ for projection deleting the points of $S$ and identifying duplicate rows. Projecting a family of all unions gives the family of all unions of the projected generators. Empty generators and duplicate singletons may be discarded. Projection preserves linearity and cannot increase degrees.

Fix $k$. We will bound the fraction of rows surviving projection off one point $y$ in an auxiliary system whose generators have sizes between $s$ and $k$, and whose maximum degree is at most three. The point $y$ has degree at most two, and each generator through $y$ has size at least $s+1$. Denote a valid lower bound on this fraction by $a_s$. Take $a_0=1/2$, since deletion of one bit can merge at most two rows into one. We build the other $a_s$ in increasing order.

Here is the local counting estimate used throughout. In a family of all unions, let $P$ be a set of $p$ points such that each point has degree at most two and no current generator meets $P$ twice. We may impose the condition that some specified subsets **outside** $P$ are not fully covered. Let $\mathcal L$ denote the qualifying rows. For $S\subseteq P$ put $T_S=|\pi_S\mathcal L|$. The number of rows of $\mathcal L$ containing $P$ is at most

$$
\sum_{S\subseteq P}2^{-p-|S|}T_S. \tag{1}
$$

To prove this, choose $z\in P$ and require that all of $`P\setminus\{z\}`$ be present. Among rows satisfying these conditions let $L,H$ count those omitting and containing $z$, and let $C$ count pairs differing just at $z$. For each row containing $z$, fix a representation as a union and remove the generators through $z$ from that representation. The resulting row still contains $`P\setminus\{z\}`$ and still satisfies the avoidance conditions. Each resulting row $W$ has at most three preimages, one for each nonempty subset of at most two incident generators. If $`W\cup\{z\}`$ is a member, some incident generator is contained in $`W\cup\{z\}`$. In this case there are at most two distinct preimages. Indeed, adding that generator along with the other one gives the same union as adding the other alone. Thus

$$
H\le3L-C,\qquad H\le\tfrac12(L+H)+\tfrac14(L+H-C).
$$

The second term on the right uses the count after projecting off $z$. The other requirements concern only retained points and therefore commute with this projection. Iterating the bound proves (1). In particular the proportion containing $P$ is at most $b^p$, where $b=3/4$. This also holds after requiring that another disjoint set is not fully covered.

For the stronger version, take a reference size $N>0$. Suppose $|\mathcal L|\le zN$, and the unrestricted family before the avoidance conditions has size at most $tN$ **after** projecting off all of $P$. Suppose also that in that unrestricted family each successive projection off one point of $P$, in any order, retains at least a fraction $A>0$. Applying this to the remaining points after first deleting $S$ gives

```math
T_S\le N\min\{z,t/A^{p-|S|}\}.
```

Consequently the coverage count in (1), divided by $N$, is at most

```math
F_{p,A}(t,z)=\sum_{i=0}^p\binom pi 2^{-p-i}\min\{z,t/A^{p-i}\}. \tag{2}
```

This function is increasing and jointly concave in $(t,z)$, with change at most $b^p$ times the change in $z$ when $t$ is fixed. When $A\ge2/3$, it is nonincreasing in $p$. Indeed,

$$
F_{p+1,A}(t,z)=\tfrac14 F_{p,A}(t,z)+\tfrac12 F_{p,A}(t/A,z)
\le\left(\tfrac14+\tfrac1{2A}\right)F_{p,A}(t,z).
$$

Define a second function

```math
J_{p,A}(\lambda)=\min_{A^p\le t\le1}\{\lambda t-F_{p,A}(t,1)\}. \tag{3}
```

The minimum is attained at some $A^j$ for $0\le j\le p$, by piecewise linearity.

## Computing the survival bounds

For $s\ge1$ let $N$ count rows missing $y$, let $Y$ count rows containing it and let $M$ count pairs differing only at $y$. The lost fraction is $M/(N+Y)$. The $N$ rows form the union family obtained by discarding all generators through $y$. Denote their exteriors, with $y$ removed, by $P_i$ and put $p_i=|P_i|\in[s,k-1]$. They are pairwise disjoint. The remaining generators meet each $P_i$ in at most one point, and each point of $P_i$ now has degree at most two.

An absent row is the lower endpoint of a pair exactly when it contains at least one $P_i$. By the basic coverage estimate, first for one exterior and then for the other subject to avoiding the first, $M/N\le q=1-(1-b^s)^2$. Also $Y\ge M$. Hence

$$
\frac{M}{N+Y}\le \frac{q}{1+q}. \tag{4}
$$

This suffices whenever $A=a_{s-1}<2/3$. Otherwise put $C=a_{\max(0,s-2)}$. Let $t_iN$ count distinct projections of the $N$ rows off $P_i$. During this projection every remaining generator has size at least $s-1$ and one through the next point still has size at least $s$. Indeed it meets $P_i$ only at that next point. Thus every step retains at least fraction $A$ and $t_i\ge A^{p_i}$. The same argument for projecting off a second exterior after the first gives survival at least $C$ per step. The bound $a_0$ needs no size assumption.

Write $f(t)=F_{s,A}(t,1)$. With just one incident generator, $Y=t_1N$ and $M/N\le f(t_1)$ by (2). For degree zero the loss is zero. Suppose now there are two generators, and set $t=(t_1+t_2)/2$.

**Upper bound on $M$.** Let $q_i$ be the proportion of the $N$ rows containing $P_i$. For either ordering $i,j$ of the two indices we have

$$
q_i\le f(t_i),\qquad
M/N\le q_i+F_{s,A}(t_j,1-q_i).
$$

For the second bound use (2) on $P_j$ with the condition of avoiding $P_i$. The unrestricted projections bound all the conditioned projection counts. Replacing $p_i,p_j$ by $s$ is valid since $A\ge2/3$. Put $\bar q=(q_1+q_2)/2$. By concavity, $\bar q\le(f(t_1)+f(t_2))/2\le f(t)$. Average the two orders and use joint concavity in both arguments to obtain

$$
\begin{aligned}
M/N
&\le \bar q+\tfrac12 F_{s,A}(t_2,1-q_1)+\tfrac12 F_{s,A}(t_1,1-q_2)\\
&\le \bar q+F_{s,A}(t,1-\bar q)\\
&\le f(t)+F_{s,A}(t,1-f(t)).
\end{aligned}\tag{5}
$$

Here $u+F_{s,A}(t,1-u)$ is nondecreasing in $u$ by the bound on changes in the second variable.

**Lower bound on $Y$.** Put $wN$ equal to the count after projecting off both exteriors. Adding the generator through $P_i$ to the absent rows gives $t_iN$ distinct rows. Among them at most $t_iN F_{p_j,C}(w/t_i,1)$ also contain $P_j$, by (2) in the projected family. Count the rows containing just the specified exterior among the two, then add the $wN$ rows obtained by adding both generators. These three classes are disjoint. Assigning half of $wN$ to each index, and using $w/t_i\ge C^{p_j}$, gives

$$
Y/N\ge Dt,\qquad
D=2+2\min_{s\le p\le k-1}J_{p,C}(1/2). \tag{6}
$$

Thus a second upper bound for the lost fraction, valid for all degrees at most two, is the maximum over $A^{k-1}\le t\le1$ of

```math
\max\left\{\frac{f(t)}{1+t},
\frac{f(t)+F_{s,A}(t,1-f(t))}{1+Dt}\right\}. \tag{7}
```

Use the smaller of (4) and (7) when the latter is available, subtract from one and round down to eight decimal places to define $a_s$. To maximize (7), first split the interval at the powers $A^j$ for $0\le j\le k-1$. On each segment $f$ is affine. Split again at any interior solutions of $1-f(t)=t/A^j$ for $0\le j\le s$. On the resulting segments both ratios have affine numerators and positive affine denominators, so their maxima are at endpoints.

## The three generators at the specified point

Return to the original $k$-uniform system and take a point $v$ of degree three. Put $p=k-1$, and let $P_1,P_2,P_3$ be the three exteriors. For $`I\subseteq\{1,2,3\}`$ let $T_I$ count distinct projections of the rows missing $v$ off $\bigcup_{i\in I}P_i$. Write $N=T_\varnothing$. For nonempty $I$, adding back the generators indexed by $I$ gives $T_I$ rows containing $v$. Keep only the rows in which **exactly** the exteriors indexed by $I$ are fully present. This makes the classes disjoint.

For $j\notin I$, put $`t=T_{I\cup\{j\}}/T_I`$. The same size argument as above gives $t\ge a_{k-|I|-1}^p$. The loss from requiring that $P_j$ be absent as a full subset is at most

$$
T_I F_{p,a_{k-|I|-1}}(t,1)
$$

by (2). Sum these losses over the remaining indices to obtain a valid lower bound on the retained count.

Distribute the entire triple count equally over the three pairs. Each pair together with its share of the triple therefore contributes at least $R_2 T_I$ for

$$
R_2=1+J_{p,a_{k-3}}(1/3).
$$

Distribute these pair contributions equally over their two constituent singletons. Each singleton together with its shares now contributes at least $R_1T_I$, where

$$
R_1=1+2J_{p,a_{k-2}}(R_2/2).
$$

Since each singleton count is at least $Na_{k-1}^p$ and $R_1>0$ in the computed range, the number of rows containing $v$ divided by $N$ is at least $L=3R_1a_{k-1}^p$. Its frequency fraction is at least $L/(1+L)$.

Run `python3 every_point.py` to reproduce the table. The [verifier](every_point.py) uses rational arithmetic throughout. The [log](every_point.log) records the outcome.

## Large uniformity

For $k\ge16$ the preceding projection theorem gives the stronger quantitative result $p_v>.8416$, which in particular extends the size-15 bound to all larger uniform sizes. The following elementary check suffices for the half-frequency conclusion alone.

For $k\ge16$ the basic estimate suffices. Keep just the three singleton classes. Each projection step in a first exterior loses at most $2b^p$ by (4) with $s=p$. Avoiding the other two exteriors retains at least $(1-b^p)^2$. Thus the odds in favor of $v$ are at least

$$
3(1-2b^p)^p(1-b^p)^2\ge3\bigl(1-2(p+1)b^p\bigr)>1.
$$

The final inequality holds at $p=15$ and $(p+1)b^p$ decreases thereafter. This completes the proof.
