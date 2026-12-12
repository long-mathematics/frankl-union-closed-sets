# How many rows can lie in short intervals?

Research draft · 12 December 2026 · [Collision argument](collision.md) · [Height seven](trimming.md) · [Exact checks](profile_checks.txt)

At every height, the sizes of several subfamilies must satisfy a **joint** bound in a counterexample. The subfamilies may overlap. For example, the bound applies to all the families obtained by insisting that particular groups of points be absent. There is also a numerical restriction near the upper end of the remaining height-seven range.

**Five-column test.** Suppose a union-closed family has at least $2^{29}$ nonempty members, at most seven nonempty levels and no point in more than half its nonempty members. In every five distinct incidence columns, there is a pair omitted together by at least a fifth of the nonempty members. **Every** pair attaining that frequency has a complementary closure of rank at most three. Equivalently, a complementary rank-four pair closure has fewer than a fifth of the members above it, counting itself.

The averaging part is simple. The rank conclusion uses the entropy calculation in Section 3. The [size cutoff](trimming.md) leaves only sizes below $2^{32}$ under these hypotheses. The test does not resolve the remaining sizes.

## 1. The general bound

Delete the empty member and complement the remaining $m>0$ members on their union. Let $G$ be the resulting intersection-closed family. Assume each point belongs to at least half the members of $G$. Use natural logs, $L=\ln m$, and suppose $L>12/5$. Rank counts strict steps up from the bottom. Write $\bar r$ for its mean on $G$.

For any nonempty pool $A\subseteq G$, its span $d(A)$ here means the maximum number of strict steps in the family of **all nonempty intersections** of members of $A$. The empty set is included if realized as an intersection of one or more members. In particular, if every row in $A$ contains a fixed member of rank $s$ and has rank at most $t$, then $d(A)\le t-s$. One may always substitute such an upper bound for the span.

For a list of pools $A_j$, set $p_j=|A_j|/m$, $d_j=d(A_j)$. For independent uniform $X,Y$ in $G$ define
$$
 T(X,Y)=\#\{j:X,Y\in A_j\},\quad E=\mathbb E(T-1)_+,\quad
 K_d=\begin{cases}1&d\le2,\\2^d-d&d\ge3.\end{cases}
$$
Then
$$
 \boxed{\quad (L-12/5)\sum_j\frac{p_j^2}{K_{d_j}}
 \ \le\ .263\,\bar r+\sum_j p_j\,g(p_j)+L E,\qquad
 g(p)=\max_{0<x\le p} x(1-2\ln x).\quad}                         \tag{1}
$$
Here $g(p)\le2/\sqrt{\mathrm e}$, with the maximum attained at $x=1/\sqrt{\mathrm e}$ if available. The overlap term uses pairs of rows, so a small common part has a quadratic cost.
$$
 E\le\sum_{j<k}(|A_j\cap A_k|/m)^2
$$
by $(T-1)_+\le\binom T2$. In particular, the overlap of two pools in one row costs at most $L/m^2$. For disjoint pools omit $LE$ and use at most $2/\sqrt{\mathrm e}$ for the whole sum involving $g$.

**Two applications.** If $p_i$ are the probabilities of the separate ranks, their pools have spans at most $i$, giving
$$
             \sum_i p_i^2/K_i\le\frac{.263\,\bar r+2/\sqrt{\mathrm e}}{L-12/5}.
$$
For a pair of points omitted by fraction $p>0$ of the original nonempty members, let $s$ be its complementary closure rank and $R$ the maximum rank. Use just the principal filter of that closure to get
$$
      \frac{p^2(L-12/5)}{K_{R-s}}\le .263\,\bar r + p g(p).          \tag{2}
$$
This also holds for any larger group of points. Thus frequent joint omissions need room for whole chains **above their own closure**. Equation (1) uses the same rank budget once across many such groups.

## 2. Proof

Fix one order of the points. For $Z=X\cap Y$ set $P_i=(X_{<i},Y_{<i})$ and $B=\sum_i H(Z_i\mid P_i)$. The [bit calculation](collision.md#1-entropy-accounting), in complementary notation, gives $L-B\le .263\,\bar r$. Label the ordered input pair by any deterministic rule. For the corresponding conditional sums $B_j$ and label probabilities $\pi_j$,
$$
                 \sum_j \pi_j(L-B_j)\le L-B+H(\text{label}).       \tag{3}
$$
Indeed the label decreases the sum of conditional entropies by at most its own entropy, by applying the chain rule to the two input histories. Each $B_j$ is at most $L$, since the output stays inside $G$.

**Inside one pool.** Partition it into classes of masses $u$ measured against all $m$ rows. For a class $C$ write $B(C)$ for the sum on two independent uniform inputs from that class. We can achieve
$$
                  \sum_C u^2(L-B(C))\ge p^2(L-12/5)/K_d           \tag{4}
$$
for pool mass $p$ and span $d$. At span at most two take the entire pool. The [two-step bound](adaptive.md#2-the-last-two-levels-above-a-row) gives $B(C)\le12/5$, since its proof only uses intersections of the class rows. For clarity, distinct varying column patterns share at most one row, or their defining intersections and two shared rows would give three strict steps. Keeping one copy per pattern, weight the points by their conditional bit entropies. If the class size is $N$, the mean total weight $S$ on a class row satisfies $S^2\le(\ln2) S+(\ln N)^2/N$ by the second moment. Thus $B(C)\le2S<12/5$.

For $d\ge3$, put $K=K_d$ and start at $\rho_0=1$. Take
$$
 \rho_{j+1}=\frac{(K+1)\rho_j-2}{2K}\qquad(0\le j<d-2).
$$
These are positive, each less than half the previous one, and $(K+1)\rho_{d-2}\ge2$. Indeed the final inequality, by unrolling the recursion, is
$$
 \frac2{K+1}\sum_{i=0}^{d-2}\left(\frac{2K}{K+1}\right)^i\le1,
 \qquad\text{equivalently}\qquad K(1+1/K)^d\ge2^d.
$$
This follows by keeping the first two terms of the binomial expansion. Positivity follows backwards.

Start a class from the remaining pool, of mass $v$. At depth $j<d-2$ restrict to rows containing a varying point present on at least fraction $\rho_{j+1}/\rho_j$ of the candidates, stopping when there is none. Stop in any event at depth $d-2$. Remove the stopped class and repeat. Its mass $u$ satisfies $u\ge v\rho_j$. At an early stop $B(C)\le2(\rho_{j+1}/\rho_j)L$ by the binary entropy inequality $f(st)\le t f(s)+s f(t)$, as in [the threshold argument](adaptive.md#3-thresholds-that-depend-on-depth). At the last depth the class has span at most two. Indeed the intersections of the candidate pools increased strictly at each restriction within the intersection closure of the starting pool. Consequently at either kind of stop,
$$
          u^2(L-B(C))\ge (L-12/5)(2v-u)u/K .
$$
For the early stops use $K(\rho_j-2\rho_{j+1})=2-\rho_j$ and for the last use $K\rho_j\ge2-\rho_j$. The right side telescopes since $(2v-u)u=v^2-(v-u)^2$. This proves (4).


**Overlap.** For each class consider the square event that both inputs lie in it. Give each ordered pair the first applicable square label, or a default if there is none. Removing the already assigned pairs from a square cannot increase its conditional entropy sum multiplied by its mass. This follows by conditioning further on the removal indicator under the square law, using nonnegativity on the removed part. Thus the loss in $u^2(L-B(C))$ is at most $L$ times the removed mass. Each pool was partitioned, so the total removed mass is at most $E$. The default label contributes nonnegatively.

A square of original mass $u^2$ receives final mass $\pi\le u^2$. Charging the default-label entropy to the other labels gives
$$
 H(\text{label})\le\sum_{\text{squares}}\pi(1-\ln\pi)
     \le\sum_{\text{squares}}u^2(1-2\ln u)
     \le\sum_j p_j g(p_j).
$$
The middle inequality uses monotonicity on $[0,1]$. Combine (3) and (4) to prove (1).

## 3. The five-column test at height seven

Assume now $m\ge2^{29}$ and rank at most six. We prove that **any** pool of mass $p\ge1/5$ with a common member of rank at least four underneath it is impossible. In fact this proof works for any span-two pool whose pairwise intersections have rank at least four.

Use the [rank-weighted collision inequality](trimming.md#4-using-the-distribution-of-ranks) on the full law, with just this pool as a class. No rows are removed. Use the earlier weights
$$
               c=(2859,2596,2236,1824,1358,799,1)/1000 .
$$
We record the error terms at this smaller size.

* With no initial bits, the [32-position code](trimming.md#3-coding-the-input) has at most $\sum_{j=0}^6\binom{32}j$ exceptional inputs. Hence $L-B\le .263(\bar r-1)+.001$.
* The rank exception probability is at most $3/m+2/\sqrt m$. Multiplying by $\ln(c_0/c_6)<8$ costs less than $.001$.
* The [49 rank comparisons](collision_checks.txt) bound
$$
 .263\left((i+j)/2-1\right)+(c_i+c_j)/2-1-
    \ln c_{\max(0,\min(i,j)-{\bf1}_{|i-j|\le1})}
$$
by $.546$ for every pair of ranks.

Therefore (5) of the rank-weighted argument has right side less than $.548$. The pool has span at most two and size at least $10^5$, so $B(C)<1.42$ by the same second moment as in (4). On the label event the intersection has rank at least four. Hence the left side is at least
$$
         p^2(L-1.42-1-\ln 1.358+2\ln p)>.566 ,
$$
a contradiction.

For five distinct columns the number $k$ of their points present in a uniform row of $G$ has mean at least $5/2$. As $\binom k2\ge 2k-3$ for integer $k$, the expected number of pairs present is at least two. One of the ten pairs therefore occurs with probability at least $1/5$. Take its closure and apply the pool bound to its supersets. This proves the test.

## Verification

Run `python3 -IB check_profiles.py | diff -u profile_checks.txt -` here. The [checker](check_profiles.py) tests the overlap count, all 4,013 pools of span at most two on a labelled four-point ground, example recursions through span 100 and the height-seven numerical constants. The rank comparisons and scalar entropy coefficient use the earlier [collision checker](check_collision.py). These local checks do not verify the proof itself. This draft and code were prepared with AI assistance and need independent review.
