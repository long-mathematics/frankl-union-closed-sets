# A weighted sufficient condition for Frankl-completeness

Let $\mathcal G$ be a nonempty family of nonempty sets with finite union $S$. We will choose weights on $S$ once and use them in **every** finite union-closed family $\mathcal F$ containing $\mathcal G$. The ambient family can contain arbitrary additional sets on a larger ground set. All counts are of distinct members. The empty set may be included or omitted.

## The certificate

Choose weights $w_v\ge 0$ for $v\in S$, with $w(S)>0$, where $w(A)=\sum_{v\in A}w_v$. For each $v\in g\in\mathcal G$ choose $a_{v,g}\ge 0$, and for $`j\in g\setminus\{v\}`$ choose $B_{v,g,j}\ge 0$. Suppose

```math
\begin{aligned}
\sum_{g\ni v}a_{v,g}&=w_v &&(v\in S),\\[0pt]
\sum_{g\supseteq\{v,j\}}B_{v,g,j}&\le w_j &&(v,j\in S,\ v\ne j),\\[0pt]
\sum_{j\in A}B_{v,g,j}&\ge (2^{|A|}-1)a_{v,g}
  &&(v\in g\in\mathcal G,\ A\subseteq g\setminus\{v\}).
\end{aligned} \tag{1}
```

The sums over $g$ use only $\mathcal G$. For a given candidate it suffices to check the last line for the sum of the smallest $t$ entries at each cardinality $t$.

**Theorem.** Under (1), every such $\mathcal F$ satisfies

$$
 2\sum_{Y\in\mathcal F}w(Y\cap S)\ \ge\ |\mathcal F|w(S). \tag{2}
$$

In particular, some positive-weight point belongs to at least half the members. Thus $\mathcal G$ is Frankl-complete.

### Proof

For $v\in S$ count a missing point at $X\in\mathcal F$ as a deficit if $v\notin X$ and $`X\cup\{v\}\notin\mathcal F`$. Count a present point at $Y\in\mathcal F$ as a credit if $v\in Y$ and $`Y\setminus\{v\}\notin\mathcal F`$. All other incidences cancel in pairs of sets differing at $v$. Thus the left side of (2) minus the right side equals the total weight of credits minus that of deficits.

For a deficit $(X,v)$ and each $g\in\mathcal G$ containing $v$, choose an inclusion-minimal member of

```math
\{Z\in\mathcal F:X\cup\{v\}\subseteq Z\subseteq X\cup g\}.
```

Such a member exists since $X\cup g\in\mathcal F$. Denote the choice by $Y$ and set $D=Y\setminus X$. Then $v\in D\subseteq g$ and $|D|\ge 2$. Assign $a_{v,g}$ to $Y$. This assigns the full deficit weight by (1).

Fix an upper set $Y\in\mathcal F$ receiving assignments. Define a preorder on its points by

$$
 i\preceq j\quad\Longleftrightarrow\quad
 \text{every }Z\in\mathcal F\text{ with }i\in Z\subseteq Y\text{ contains }j.
$$

Identify mutually comparable points in both directions as a single equivalence class, giving a finite partially ordered set of classes.

For any assignment arriving at $Y$, the set $D$ is downward closed in this preorder. Indeed $j\in D$ and $i\preceq j$ preclude $i\in X$. Also $v\preceq j$ for every $j\in D$. Otherwise some $Z\subseteq Y$ in $\mathcal F$ contains $v$ and omits $j$, making $X\cup Z$ a strictly smaller admissible choice than $Y$. Consequently the class $L$ of $v$ is the least class in $D$ and is minimal in the entire preorder.

For each such minimal class $L$, let $R_L$ be the set of points of $Y\cap S$ whose only minimal class below them is $L$. These sets are disjoint for different $L$. Every incoming assignment with least class $L$ satisfies

$$
 L\subseteq D\subseteq g\cap R_L.
$$

In fact every class below a point of $D$ is in $D$, and $D\subseteq S$. In particular $L\subseteq S$. Write $R=R_L$ and $b=|L|$. Every $j\in R$ with a distinct $i\in L$ is a credit at $Y$, since $i\preceq j$ rules out $`Y\setminus\{j\}\in\mathcal F`$. Thus when $b=1$ all points of $R\setminus L$ are credits, and when $b\ge 2$ all points of $R$ are credits.

For fixed $Y,L,v,g$, each possible $D$ determines $X=Y\setminus D$ and so gives at most one assignment. We need only consider $g$ containing $L$. Put $s=|g\cap R|$ and $`A=(g\cap R)\setminus\{v\}`$.

* If $b=1$, there are at most $2^{s-1}-1$ choices of $D$, since $`D\ne\{v\}`$. Their total assigned weight is at most $\sum_{j\in A}B_{v,g,j}$ by (1). Summing over $g$ gives at most $w(R\setminus L)$ by the second line of (1).
* If $b\ge 2$, there are at most $2^{s-b}$ choices of $D$. Fix a cyclic permutation $\pi$ of $L$ with no fixed point. Since $\pi(v)\in A$, applying (1) to $A$ and to $`\{\pi(v)\}`$ gives

$$
 2^{s-b}a_{v,g}\le
 \frac{1}{b}\left(\sum_{j\in A} B_{v,g,j}+B_{v,g,\pi(v)}\right).
$$

Indeed the right side is at least $2^{s-1}a_{v,g}/b$, and $b\le 2^{b-1}$. Summing over $g$ and $v\in L$ gives an upper bound of

```math
\frac{1}{b}\sum_{v\in L}\big(w(R\setminus\{v\})+w_{\pi(v)}\big)=w(R).
```

The available credits cover all assignments for this $Y,L$. The sets $R_L$ are disjoint, so no credit is used twice across classes. Summing over $Y$ proves (2). $\square$

## Consequences

For $k\ge 2$ put $c(k)=(2^{k-1}-1)/(k-1)$. The function $(2^t-1)/t$ is increasing on positive integers, since it is the average of $2^i$ for $0\le i<t$. Thus a simpler sufficient condition is

```math
\sum_{g\ni v}a_{v,g}=w_v,\qquad
 \sum_{g\supseteq\{v,j\}}c(|g|)a_{v,g}\le w_j\quad(v\ne j).
```

Take $B_{v,g,j}=c(|g|)a_{v,g}$. A singleton needs no $B$ variables.

Suppose $2\le |g|\le k$ for all $g\in\mathcal G$. At a point $v$ the petals are $`g\setminus\{v\}`$ for $g\in\mathcal G$ containing $v$. A fractional matching of these petals gives each petal a nonnegative mass such that the sum through each point $j\ne v$ is at most one. If at **every** $v\in S$ there is such a matching of total mass at least $c(k)$, normalize its masses to sum to one and use them as $a_{v,g}$ with $w_v=1$. Then (2) gives mean frequency at least $1/2$ on $S$ in every ambient family.

In particular, if any two sets of $\mathcal G$ meet in at most one point, the petals at each $v$ are pairwise disjoint. It suffices that each point of $S$ have degree at least $\lceil c(k)\rceil$ in $\mathcal G$. For $k=2,3,4,5,6,7,8$ the thresholds are $1,2,3,4,7,11,19$, respectively. The ambient family need not be generated by $\mathcal G$.

## Sharpness for the mean

Fix $k\ge 2$ and a positive integer $d$. Let $P_1,\ldots,P_d$ be disjoint sets of size $k-1$ and let $v$ be a new point. Generate a family by the $d$ sets $`\{v\}\cup P_i`$ and by all singletons of the peripheral points in $\bigcup_i P_i$. Include the empty union. Every subset missing $v$ is present, and a subset containing $v$ is present exactly when it contains some full $P_i$.

Put $M=2^{k-1}$. The number of members containing $v$ minus the number omitting it is $-(M-1)^d$. For each peripheral point this difference is $(M-1)^{d-1}$, since the point must finish its own petal and no other petal can be full for its presence to be essential. The sum of all differences is

$$
  (M-1)^{d-1}\big(d(k-1)-(M-1)\big). \tag{3}
$$

Thus the mean is below half for $d<c(k)$.

### Linear uniform examples without singletons

The same failure of the mean occurs for linear $k$-uniform generating families of minimum degree $d$ whenever $1\le d<c(k)$. Fix $k,d$, and let $\ell\ge\max(k,d)$ be prime. Replace each peripheral singleton $`\{y\}`$ by a separate system on $k\ell$ points, identifying one point with $y$ and using fresh points for all others. Take points $(i,z)$ with $i=0,\ldots,k-1$ and $z\in\mathbb F_\ell$, and take the $\ell^2$ sets

```math
\{(i,a+bi):0\le i\lt k\},\qquad a,b\in\mathbb F_\ell.
```

Two distinct sets intersect in at most one point. Each point belongs to exactly $\ell$ sets. Keep the original sets $`\{v\}\cup P_i`$. The combined system is linear, all sets have size $k$, and its minimum degree is $d$. All generators are irreducible since they are distinct and have equal size.

Let $\mathcal F_\ell$ consist of the distinct unions, including the empty union. Let $\mathcal H_\ell$ be the earlier singleton family extended by arbitrary subsets of the fresh points. Then $\mathcal F_\ell\subseteq\mathcal H_\ell$. A member of $\mathcal H_\ell$ is in $\mathcal F_\ell$ if each selected point in each of the separate systems is covered by a set of that system lying entirely in the member. Indeed these sets suffice for all points except possibly $v$, which is covered by a full central set whenever present.

Under a uniform subset of the entire enlarged ground set, a specified point in one separate system is selected and unsupported by its system with probability

$$
 \frac12(1-2^{1-k})^\ell
$$

because the $\ell$ petals through the point are disjoint. Write $n_\ell=1+d(k-1)k\ell$ for the enlarged ground size. The union bound gives

$$
 2^{-n_\ell}|\mathcal H_\ell\setminus\mathcal F_\ell|
 \le \frac{n_\ell-1}{2}(1-2^{1-k})^\ell.
$$

For a family $\mathcal A$ on this ground set put

$$
 Q(\mathcal A)=2^{-n_\ell}\sum_{X\in\mathcal A}(2|X|-n_\ell).
$$

The value $Q(\mathcal H_\ell)$ equals (3) divided by $2^{1+d(k-1)}$, since the fresh points cancel in pairs. This is a fixed negative constant for $d<c(k)$. On the other hand,

$$
 |Q(\mathcal H_\ell)-Q(\mathcal F_\ell)|
 \le \frac{n_\ell(n_\ell-1)}2(1-2^{1-k})^\ell\longrightarrow0.
$$

Consequently $\mathcal F_\ell$ has mean frequency below half for all sufficiently large primes $\ell$. This establishes sharpness of the minimum-degree threshold for the unweighted mean. It leaves open the possibility of an abundant point, and indeed each dense separate system above certifies one by (2).
