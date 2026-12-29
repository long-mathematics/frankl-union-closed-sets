# Reading generators backwards

28 December 2026 · Research note for independent review · [Exact tests](check.py) · [Output](checked.txt)

[Limitation of the sign test](obstruction.md) · For some separating examples every successful coordinate set has arbitrarily small relative size.

[Weighted face estimate](weighted.md) · Keeping one decision weight per target recovers the full coordinate test on those examples.

**Frankl's conjecture remains open.** We give a class-by-class probability law for generators of intersection-closed families. Its density decreases under inclusion, while the set of decisions where both bits are possible increases. This gives an exact coordinate sign formula and a transfer inequality that counts simultaneous changes. We also get linear inequalities coupling the full class-size distributions in two sections. The example in Section 5 separates these inequalities from the two projection constraints alone.

The starting points are [Aguilera's ordering](https://hexagonmath.org/2612.08211v1), [Long's transfer](https://hexagonmath.org/2612.08301v2), the [canonical representative construction](../normal-forms/) and [Huang's projections (P1) and (P2)](https://hexagonmath.org/2612.10095v1). Huang reports a sufficient density $127947/3200000$ with partition exceptions. We use the projection argument directly below and do not assume the numerical certificate. No change to that density threshold is claimed here.

## 1. A probability law on each class

Let $D$ be a nonempty intersection-closed family on $[n]$ and $K=\downarrow D$. For $y\in K$ let $X=x(y)$ be the intersection of the rows containing $y$. The generators of $X$ are the $y$ having this closure. Read their coordinates in order $n,n-1,\ldots,1$.

For coordinate $i$, test whether a row of $D$ omits $i$ and contains

$$
(X\cap[i-1])\ \cup\ (y\cap\{i+1,\ldots,n\}).
$$

Let $F_i$ be the event that **no** such witness exists. Set all $F_i$ true outside $K$. Each $F_i$ is increasing in $y$, because closure is monotone. Write $F(y)=\{i:y\in F_i\}$.

**Decoding lemma.** At any suffix reached in the class of $X$, precisely the following options occur.

* With a witness the bit has to be $X_i$. If $X_i=1$ and a generator omitted $i$, the witness would cover that generator, a contradiction. If $X_i=0$ every generator already omits $i$.
* Without a witness we have $X_i=1$ and both bit values are possible. Fill all unread earlier positions with the corresponding bits of $X$. With bit $i$ zero, the closure of this completion contains $i$ by the failed test. It therefore contains a generator extending the given suffix and is contained in $X$, so it equals $X$. Adding $i$ preserves this closure.

Fix $0\le p_i\le1/2$ and use probability $p_i$ of one at each two-way decision. With positive inclusion-nonincreasing row weights $W$, define on $K$

$$
u(y)=W(x(y))\prod_{i\in F(y)}
\begin{cases}p_i& i\in y,\\1-p_i& i\notin y.\end{cases}
$$

Extend by zero outside. Since the factor at a new decision is at most one and an existing factor can only decrease, $u$ is decreasing. The decoding lemma shows that it sums to $W(X)$ on each class. All-zero parameters choose one canonical generator per row. Fair coins give $u=W(x(y))2^{-|F(y)|}$, usually nonuniform inside the class.

One consequence for unit weights is a size bound. Let $\beta_i$ be the uniform cube probability of a witness at $i$. Then

$$
|D|=\mathbb E\left[\mathbf1_K\prod_i(1+\mathbf1_{F_i^c})\right]
\ \ge\ \mu(K)\prod_i(1+\beta_i).
$$

The identity uses fair coins. The inequality uses positive correlation of nonnegative decreasing functions under independent bits (Harris), obtained by conditioning on one bit and inducting. A witness guaranteed by requiring **all** earlier coordinates instead of $X\cap[i-1]$ already gives a lower bound on $\beta_i$.

## 2. Signs and simultaneous changes

Write $\mu$ for uniform cube measure and $\partial_i u$ for the sum of absolute differences over $i$-edges divided by $2^n$. The dual sign is

$$
t_i=2^{-n}\sum_{X\in D}W(X)(2\mathbf1_{i\in X}-1)
=2(1-p_i)\mathbb E[u\mathbf1_{F_i}]-\partial_i u. \tag{1}
$$

Indeed the generator sign equals $-\partial_i u$. At any two-way decision $X_i=1$, and conditioning on the class and the suffix gives probability $1-p_i$ of omitting that bit. Other decisions have no discrepancy.

For a union-closed family on its nonempty union, take complements. A strict counterexample has all $t_i>0$ at unit weights. We may first adjoin a missing empty member to the original family, in which case $K$ is the whole cube.

Use fair coins. For each upward edge $y\to z$ in direction $i$, let $h=|F(z)\setminus F(y)|$. We have $u(y)\ge2^h u(z)$. Define $B_{ij}$ to be the normalized sum of $u(z)$ on $i$-edges entering $F_j$, and $R_i$ the normalized sum on all $i$-edges of $(2^h-1-h)u(z)$. Then

$$
\partial_i u\ge\sum_j B_{ij}+R_i. \tag{2}
$$

Equality holds for constant weights and full shadow. This argument accounts for every edge separately. In particular the surplus $R_i$ pays at least one unit of $u(z)$ per pair of simultaneous entries.

Here is one sufficient test. Fix a nonempty coordinate set $S$. For $j\in S$ take $c_j$ to be the minimum boundary-to-volume ratio over nonempty increasing subsets of $F_j$ on any face obtained by fixing coordinates outside $S$. Use zero if there are no such sets. Then

$$
\sum_{i\in S}t_i\le
\sum_{j\in S}(1-c_j)\mathbb E[u\mathbf1_{F_j}]
-\sum_{i\in S}R_i-\sum_{i\in S,\ j\notin S}B_{ij}. \tag{3}
$$

To see this, on each face the sum of positive increments of $u\mathbf1_{F_j}$ is exactly the entry payment. It dominates $c_j$ times the mass by the compression proof in [Section 2 of Long](../../frequency/shadow-density/main.tex). Averaging decreasing pairs into equal values preserves support inside the increasing event and total mass, and cannot increase positive variation. The final increasing function has increasing superlevel sets, to which the definition of $c_j$ applies. Sum (1) and (2).

For example a strict counterexample must violate the nonpositivity test supplied by (3) for **every** order and every nonempty $S$. What is missing is a reason for the simultaneous entries and the entries into other columns to cover the deficit for some $S$ when the $c_j$ are small.

## 3. A classwise inequality between sections

Now let $D$ denote the original intersection-closed family, and retain an order ideal of rows (for instance one common weight level). The order of coordinates may be arbitrary. Section $s$ consists of retained rows with first zero at $s$, stripped of positions through $s$. Write $K_s$ for its shadow, $\tau_s=\mu K_s$, $J_s(y)$ for the size of the generator class containing $y$, and

$$
x^s_j=\mu\{y\in K_s:J_s(y)=j\},\qquad z^s_k=\sum_{j\le k}x^s_j.
$$

All local measures use their full section cube. Fix $s<r$ and set $V=\{s+1,\ldots,r-1\}$ and $d=|V|$. Write $y'$ for the suffix after $r$. In the earlier shadow consider the event $r\notin y$ and $y'\in K_r$.

**Projection.** This event consists of whole earlier classes, and each such class projects into a single later class. Indeed let $X=x_s(y)$ and $Z=x_r(y')$. Intersect the restored earlier row with the restored later row. Minimality gives $X\subseteq V\cup Z$. For any generator $w$ of $X$, every later row containing $w'$ must contain $X\setminus V$ by the same intersection argument. Thus it contains $y'$ and hence $Z$. Since $w'\subseteq Z$, its later closure is exactly $Z$. This is the class map behind Huang's (P1).

For $i\in V$, let $E_i$ be the event that some **original** row omits $i$ and contains

$$
([i-1]\setminus\{s\})\ \cup\
(y\cap\{i+1,\ldots,n\}\setminus\{r\}).
$$

It is decreasing and depends only on later bits. Put $\lambda_i=\mu E_i$. This density is at least that of the candidate shadow at step $i$ in the original order, by requiring $s$ present and restricting the downset to $r=0$. In particular it is at least $\kappa_i$ in the minimum-shadow order. A witness need not survive the weight cutoff. Intersecting it with the restored row of $X$ suffices.

**Counting lemma.** For each projecting class $G$ with later class of size $j$ and any $I\subseteq V$,

$$
\sum_{y\in G} 2^{\sum_{i\in I}\mathbf1_{E_i}(y)}
\ \le\ 2^d j . \tag{4}
$$

Fix a later generator $y'$ and read the intervening bits in decreasing order. The bit at $r$ is already zero. At a position $i\in I$ where $E_i$ holds, every completion in $G$ must agree with $X_i$. Otherwise the intersection with the witness would contain the generator while omitting a bit of its closure. At other positions allow either bit. Assign probability one at a forced step and $1/2$ to each other bit, discarding invalid completions. Each valid word gets probability $2^{-d+\sum_{i\in I}\mathbf1_{E_i}(y)}$. Their sum is at most one. Sum over at most $j$ possible suffixes. This argument needs the tests in decoding order. Tests depending on still unread bits cannot be used in the same count.
## 4. Linear inequalities for the distribution of class sizes

Fix $k\ge1$, $K=2^d k$, $a=2^{|I|}$ and $B\ge a$. Set $P_I=\prod_{i\in I}(1+\lambda_i)$. We obtain

$$
\boxed{\displaystyle
\sum_j x^s_j\big(\min(B,K/j)-1\big)_+
\ \ge\ \frac{\tau_s}{2}\sum_{j\le k} x^r_j
\big(P_I\min(B/a,k/j)-1\big).
} \tag{5}
$$

**Proof.** Restrict to the projecting classes with later size $j\le k$. Within each such class $G$, the average of

$$
Z(y)=(k/j)\,2^{\sum_{i\in I}\mathbf1_{E_i}(y)}
$$

is at most $K/|G|$ by (4). Thus $\min(B,K/|G|)$ dominates the class average of $\min(B,Z)$ by concavity. Here $Z\ge1$, and pointwise

$$
\min(B,Z)-1\ \ge\ \min(B/a,k/j)\prod_{i\in I}(1+\mathbf1_{E_i})-1 .
$$

Sum over the projecting classes. The product on the right expands into nonnegative terms after the constant term is combined with the subtraction of one. The two suffix factors needed are the indicator of $y'\in K_r$ with $J_r(y')\le k$, multiplied by either $\min(B/a,k/J_r(y'))$ or that number minus one. Extend by zero off the event. Both functions decrease because the generator counts are nondecreasing in the shadow. For nested closed rows $X\subseteq Z$, adjoining $Z\setminus X$ injects the generators of $X$ into those of $Z$.

Harris's inequality now factors each term from below against $\mathbf1_{K_s}$, the indicator of $r\notin y$, and the selected witness indicators. The first two factors give $\tau_s/2$. Reassembling the expansion gives (5).

Two consequences illustrate the scales.

* Set $B=a$, $I=V$ and $d>0$. At least $\tau_s z^r_k(P_V-1)/(2(2^d-1))$ of the early cube has class size **strictly below** $2^d k$. The unweighted projection (P1) uses a non-strict cutoff.
* Put $m_s=\sum_j x^s_j/j$. Divide by $K$ and take $k\to\infty$ with $B=K$ and $I=V$. Then
$$
m_s\ge\frac{\tau_s m_r}{2^{d+1}}\prod_{s<i<r}(1+\lambda_i).
$$
For weighted sections replace $\lambda_i$ by the same original-shadow bounds at every height. Both $\tau_s$ and $m_r$ decrease with height, so integration gives the same inequality with $m_s,m_r$ the weighted masses and $\tau_s$ the integral of shadow density over heights in $[0,1]$. This last product estimate uses positive correlation on the common height variable.

## 5. A strict separation of relaxations

Consider the following abstract profiles. All masses are in units of $1/512$. Each shadow has density $1/4$. Take $\lambda_i=1/4$ in the test.

| Section | $x_1$ | $x_2$ | $x_4$ | $x_8$ |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 14 | 112 |
| 2 | 4 | 12 | 0 | 112 |
| 3 | 16 | 0 | 0 | 112 |
| 4 | 128 | 0 | 0 | 0 |

They satisfy both of Huang's inequalities for every pair of sections and every $k$,

$$
z^s_{2^d k}\ge \tau_s z^r_k/2,\qquad
x^s_1\ge \tau_s^{d+1} x^r_1/2.
$$

For $s=1,r=4,k=1,B=4,I=\{2,3\}$, (5) would require $4\ge 16((5/4)^2-1)=9$ in the same units. Thus (5) adds a constraint even when every pair of the earlier projection tests is imposed. The numerical profiles are deliberately infeasible. This comparison does not analyze the full collection of Huang's score constraints.

## 6. Verification

Run `python3 -IBS check.py | diff -u checked.txt -` from this directory. The [diagnostic](check.py) checks mass conservation, monotonicity, the edge ratio and (1) for three coin choices with decreasing row weights. It constructs the classes directly and checks the class projection, (4) with all intervening bits, and (5) for every intervening subset, every later size present, and several clipping levels. The exhaustive part covers every nonempty labelled intersection-closed family through four points with its whole family retained. Relabelling includes every order. The additional 600 examples on five through seven points test rank cutoffs with witnesses drawn from the original family. These finite checks supplement the proofs. Independent mathematical review is pending.
