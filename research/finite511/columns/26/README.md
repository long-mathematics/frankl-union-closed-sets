# A 601-set bound from omission witnesses in a common fibre

Computer-assisted research draft for independent review, 14 December 2026

**Claim.** Let a finite union-closed family of distinct sets have nonempty union, with every point occurring in strictly fewer than half the sets. If there are at least **26 distinct nonzero incidence columns**, it has at least **601 sets** and its third largest degree among those columns is at least 300. Count the empty set if present.

Use the [thirty-column result](../30/README.md), including the [501-set calculation](https://github.com/long-mathematics/frankl-union-closed-sets/tree/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite501). As there, merge equal columns and reduce to an odd size $501\le m\le599$ with the empty set present, preserving the distinct columns. Write $n$ for their number. The previous result excludes $n\ge30$. We give two interval checks, first for $27\le n\le29$ using a dimension allowance of 30, then for $n=26$. The third-degree consequence follows by the column-preserving trimming lemma there.

## 1. Choosing the last columns in reverse order

Keep the tilted input $X$ and union $Z$ of two independent copies as in [the 401-set proof, Sections 2 to 4.1](https://github.com/long-mathematics/frankl-union-closed-sets/tree/9e1a276f876c5bf62be0746a54cedaa12193889a/research/finite401). Each input row has mass proportional to $\exp(-1.45s-3.5s^2)$ for score $s$ from nonnegative weights summing to one, supported on maximal columns under inclusion. Each positive-weight point has tilted marginal $p$, and all others have marginal at most $p$. Put $\lambda=\phi(1-p)$ for the golden ratio $\phi$.

Fix **any** initial list $I$ of one to three positive-weight points, allowing repetitions. In any reveal order starting with it, let $b,b'$ denote the next bit's conditional input and output entropies in nats, given their respective preceding histories. Let $d$ be the input probability of histories forcing this bit absent. The [conditional entropy estimate](../../../finite501/stages/425/README.md) gives
$$
 \Delta=b'-\lambda b\ \ge\ .381 d b .
$$
Write $G-G_I$ for the sum of the increments after the prefix. It is independent of the order of the remaining bits. In particular if $G-G_I<g=.004$, it stays below $g$ as we choose the suffix from last to first.

Suppose we have already chosen suffix $S$ with total weight $u$. Among the remaining columns, including the prefix, pick a minimal one $i$ outside $I$. If there is any strict containment, we can choose a minimal column with a strict superior. It has zero weight, so cannot be in $I$. Its superior is earlier, and its absence forces $i$ absent with probability at least $1-p$. Otherwise all remaining columns are incomparable, and we use the entropy selection below.

For each chosen $i$ the union $M_i$ of rows missing it contains every other point remaining at its selection. Indeed, if $M_i$ missed $j$, the column of $j$ would be contained in that of $i$. Every such $j\ne i$ has zero weight. Consequently $s(M_i)=1-w_i$, where $w_i$ is the weight of $i$. These marks are distinct and proper. **All chosen marks and the top have identical exterior trace off the final suffix**, even when the marks miss several points each.

## 2. Entropy selection in a projection

Take $.370\le p\le .460$. The prefix has entropy at least the binary entropy of $p$, greater than $.658$. After projection off $S$, the sum over remaining nonprefix points of their individual entropies conditioned on all other remaining points is at most $\log599-.658<5.740$. This follows by conditioning on more points in each term of the chain rule. If the remaining columns are incomparable, choose a point minimizing $b+kw_i$ for a positive parameter $k$. With $j=|S|$ and $N=26-3-j$,
$$
 b+ky\le(5.740+k)/N,\qquad y=w_i+u/N.
$$
Here $b$ is exactly its input entropy when placed immediately before $S$.

For scores differing by at most $t\in[0,1]$, the smaller input mass divided by the larger is at least
$$
 \rho(t)=\exp(-8.45t+3.5t^2).
$$
Put $f(t)=(1+\rho)\log(1+\rho)-\rho\log\rho$ and $\eta(t)=f(t)/(1+\rho)$, with $\rho=\rho(t)$. Both are decreasing. If $u\le W$, we have
$$
 d\ \ge\ 1-p-\frac{H(X_S\mid X_{\bar S})}{\eta(W)}
                  -\frac{b}{f(w_i+u)}.                         \tag{1}
$$
To see this, start with the absent mass of $i$. Discard histories with more than one suffix completion at $i=0$. In each such fibre given the exterior and $i=0$, the largest atom has conditional probability at most $1/(1+\rho(W))$. The entropy is at least $\eta(W)$ by comparison with the two-atom distribution at that cap. This bounds the discarded absent mass by the first quotient. In a remaining ambiguous history the sole absent row has mass $a$ and the present side has mass at least $a\rho(w_i+u)$. Its contribution to $b$ is at least $af(w_i+u)$, proving (1).

Suppose the chosen suffix bits all have $d\ge D$. Then their conditional entropies sum to $H(X_S\mid X_{\bar S})\le g/(.381D)$ under the small-gain assumption. This gives the first quotient in (1), taken as zero when the suffix is empty. There is no bound on the number of edges required.

## 3. Numerical selection bounds

The following rows give lower bounds $Q$ on $1-p$, the guaranteed $D$, the successive $k$ in reverse order and the resulting upper bounds on the individual weights. The overlap permits boxes crossing $.410$.

| Range of $p$ | $Q$ | $D$ | $k$ | Weights at most |
|---|---:|---:|---|---|
| .370–.410 | .590 | .475 | 12.300, 6.650, 2.300 | .064, .085, .167 |
| .410–.460 | .540 | .450 | 10.900, 5.350 | .067, .095 |
| .370–.432 | .568 | .475 | 10.900, 5.350 | .067, .095 |

Here is the integer check in coatom.py. Begin with $W=0$. Round $(5.740+k)/(Nk)$ and $(1-1/N)W$ up to thousandths, calling the results $a,r$. Thus $y\le a$, $w_i+u\le y+r$ and the new total weight is at most $a+r$. The same update covers the zero-weight dominated choice since $a\ge 1/N$ and $W\le1$.

Partition $[0,a]$ into thousandths $[l,t]$. Bound $b$ above by $B=(5.740+k)/N-kl$ rounded up. In (1) replace $1-p$ by $Q$, use the suffix bound just proved, and write $q_0$ for the result before the final subtraction. Bound $f(w_i+u)$ below by $F=f(t+r)$ rounded down. Let $b_0=g/(.381 D)$ rounded up. The checker verifies $q_0-b_0/F\ge D$. When $B\ge b_0$, it also verifies $.381B(q_0-B/F)>g$. Concavity gives $.381 b(q_0-b/F)\ge g$ on $[b_0,B]$, impossible under the assumption. Thus $d\ge D$ at this step, proving the induction. The checker uses the fixed-point exponential and log bounds of the earlier proof, at scale $10^{16}$.

## 4. Charging the whole fibre

For every selected bit $.85(.381)D>.15\lambda$ by the table. Combining 85 percent of the lower estimate for $\Delta$ with 15 percent of its definition gives $\Delta\ge .15 b'$. Sum over the suffix. We may therefore charge .15 times its joint output entropy given the exterior. For the common exterior of the chosen marks and the top let $a_i$ denote their output masses and $v_i=\exp(P(s_i))/m$ their reference masses from the price calculation. Discarding other rows decreases the unnormalized entropy $\mathcal E(a)=(\sum a_i)\log(\sum a_i)-\sum a_i\log a_i$. By minimization over proportions and total mass as in [the joint entropy proof](../../../finite501/stages/451/README.md),
$$
 .15\mathcal E(a)+\sum_i\{a_i\log(a_i/v_i)-a_i+v_i\}
 \ \ge\ \|v\|_1-\|v\|_{20/17}.
$$
The empty output has a different trace because the prefix is nonempty. Its divergence can be used independently. The right side is increasing in each entry by the triangle inequality. The nonnegative additions to the price $C+As-Bs^2$ can be dropped. For each weight bound $t$ use the smaller exponential price of this concave quadratic at $1-t$ and 1, using $t=0$ for the top. The checker rounds prices down and both roots for the norm up.

For every prefix the extra gain after the empty-output credit is therefore at least the minimum of $g$ and the norm difference with these reduced prices divided by 599, with prices here taken before division by $m$. The first alternative covers $G-G_I\ge g$. All bounds are uniform in $I$, so the same improvement applies before averaging the triangle comparisons. The unused price allowance remains nonnegative. No row's divergence is charged twice.

## 5. Interval checks and consequences

The tables and orientation of inequalities are inherited from the [thirty-column verification](../30/README.md). The two new trees each cover all odd sizes 501 to 599. Integer splits and simultaneous bisections use the current mesh, down to a quarter thousandth. The terms using a dimension bound use denominators 29 and 25 respectively. The first tree checks 1,927 nonempty parameter boxes and uses the suffix calculation in 519. The second checks 1,935 and uses it in 787.

There is a consequence independent of the given representation. **In a failure through 600, at most 25 proper members can each contain more than half the family as subsets.** For every such member $D$ append the bit $1_{A\not\subseteq D}$ to row $A$. These bits preserve unions and have frequency below half. Different $D$ give distinct columns because their zero sections have different maxima. The size is unchanged. All original columns are among these bits, using their omission witnesses. Apply the proved bound to this enlarged representation.

Check the earlier thirty-column result and prerequisites separately. From this directory run

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 10 | diff -u replay.txt -
python3 -IB witness.py | diff -u witness.txt -
~~~

The replay uses only the Python standard library. SciPy and HiGHS supplied candidate prices. The separate diagnostic checks omission orders and the ideal construction on four points. The proof, inherited mathematical inputs and translation to code require independent review. The unrestricted 601-set goal and the sixteen-element goal remain open.
