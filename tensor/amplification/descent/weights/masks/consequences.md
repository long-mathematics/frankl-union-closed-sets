# Intersections and the exact asymptotic dependence on the number of columns

[Entropy inequality](README.md) · [Earlier split transports](../../orders/transport/) · [Column deletion](../../../../../sparse/Slim.md) · [Related padding with faces](../../../../../entropy/face-compression/recursive.md)

**Research draft, 23 December 2026.** All claims here depend on the [mask argument](README.md) and its independent-label input. They await independent review.

## 1. Intersections of upper events

Keep the notation of the labelled inequality (2). Let $L=\ln m$, $\Delta=L-H(X)$ and $T=\Delta+H(E)$. Then
$$
 \boxed{\quad L-J\le T+\frac{(P-d)_+ L+\sqrt{LT}}{d}.\quad}
$$
Indeed $H(X\mid E)\ge L-T$, so both $L-L_0$ and $L_0-H(X\mid E)$ are at most $T$. By (2),
$$
                 d(L_0-J)\le(P-d)L_0+\sqrt{L_0 T}.
$$
The estimate also holds for $L_0=0$ since then $T\ge L$.

Suppose $m\to\infty$, $\Delta=o(L)$ and $P\to c$. Use $d=c$. If $H(E)=o(L)$ the mean log size of the intersection of two independently labelled upper families is $L-o(L)$. In particular **any two upper events of probabilities bounded away from zero have at least $m^{1-o(1)}$ common rows**. To see this, toss a fair coin independently of $X$ to select one of the two events. Give its label if it occurs, and a third label for all of $F$ otherwise. Then $H(E)\le\ln3$. Independent labels give the two different event labels in either order with probability equal to half the product of their probabilities. On these outcomes $L-\ln|A_E\cap A_{E'}|$ is precisely the desired log loss. This argument counts rows and makes no lower bound claim for the probability mass of their intersection under $X$.

## 2. A sharp asymptotic tradeoff

Let $p$ be the maximum **uniform** frequency and $n$ the number of distinct nonzero incidence columns. For any sequence of such families with $m\to\infty$ and $n/m\to\theta$,
$$
             \boxed{\quad \liminf p\ \ge\ c+(1-c)\theta .\quad}      \tag{3}
$$
Every $\theta\in[0,1]$ admits a sequence with equality and converging $p$.

For the lower bound keep one representative per column. If $p<1$ delete the top and the $n$ largest rows $M_i$ omitting point $i$. In fact $M_i$ exists by union closure, and misses $j$ exactly when column $j$ is contained in column $i$. Thus the deleted rows are distinct. A maximal column is present on exactly $n$ deleted rows, and every column is dominated by a maximal one. Hence $pm\ge n$ and the maximum residual frequency when $N=m-n-1>0$ is $P_0=(pm-n)/N$. For $p=1$ there is at most one universal column and the other columns still have distinct $M_i$, so $n\le m$.

For $p<1$, $N>0$, applying (1) to uniform counting on the remaining rows gives
$$
 B(1-d,1-P_0)\le\frac{\ln(m/N)}{\ln m},\qquad
 p\ge\frac nm+\frac Nm\left(d-\sqrt{\frac{\ln(m/N)}{\ln m}}\right).
$$
Use $d=c$. For $\theta<1$ the square root tends to zero. The case $\theta=1$ follows from $p\ge n/m$ alone.

For sharpness start with separating families with $p_0\to c$. Take disjoint Cartesian powers so their sizes $m_0$ tend to infinity and $n_0=o(m_0)$. Frequencies are unchanged, and we can start with $p_0<1$ so separation persists across copies. This gives $\theta=0$. For $0<\theta<1$ add $k\sim m_0\theta/(1-\theta)$ new points. Retain the original rows unchanged and add all rows containing every old point and missing at most one new point. For $k\ge2$ these $k+1$ rows are new, absorb unions with old rows, and are closed under union. New columns are distinguished by their individual omissions and have no old occurrences. Thus
$$
        n=n_0+k,\qquad m=m_0+k+1,\qquad pm=p_0m_0+k+1.
$$
This realizes equality. Take $k/m_0\to\infty$ for $\theta=1$.

## 3. An equivalent target for every frequency bound

If $c<1/2$, among sequences of strict counterexamples with $m\to\infty$ the smallest possible $\liminf m/n$ is
$$
                         R(c)=1+\frac1{1-2c}.
$$
Indeed take a subsequence maximizing the limiting $n/m$ in (3) and use $p<1/2$. Conversely in the construction above take $p_0<1/2$ tending to $c$ and choose $k+1$ the largest integer strictly below $(1-2p_0)m_0$. This ensures $p<1/2$ throughout for sufficiently large indices and gives $m/n\to R(c)$.

Consequently for any fixed $R>2$ the statement that every growing sequence of counterexamples satisfies $\liminf m/n\ge R$ is **equivalent** to $c\ge(R-2)/(2(R-1))$. If $c=1/2$ the sequence assertion is vacuous. For example,

* $c\ge0.425$ is equivalent to the limiting ratio bound $23/3$.
* The [posterior bands draft](../../../../../research/frequency/core-margin/joint/bands/) would give $\liminf m/n>6.21975694$, subject to review of its additional inputs.

The converse uses arbitrary counterexamples, so restricting the ratio claim to minimal families would lose this implication. These asymptotic estimates supply no specific cutoff at the limiting coefficient.
