# A sharp fractional packing bound for restrictions

Research draft for independent review · 11 December 2026 · [All restriction profiles](restriction-profiles.md) · [Rank comparison](support-rank.md) · [Checks](support_checks.txt)

Let $F$ be a finite union-closed family on a nonempty ground $U$ with $\varnothing\in F$. Write $F[S]=\{X\in F:X\subseteq S\}$ and $L=\ln|F|$. Let $S_1,\ldots,S_t$ be any list of subgrounds in which each point occurs at most $a$ times, $1\le a\le t$.

**Sharp finite bound.** Define
$$
 R(t,a)=\max_{1\le k\le t}\ k
 \frac{\binom{t-a}{k-1}}{\binom{t-1}{k-1}},
$$
taking an out-of-range numerator as zero. Then
$$
 \boxed{\quad
 \frac1t\sum_{j=1}^t \ln |F[S_j]|\ \le\ \frac{L}{R(t,a)}.
 \quad} \tag{1}
$$
For every $t,a$ the coefficient of $L$ cannot be decreased. In particular if $a\le t/2$, taking $k=2$ gives a coefficient at most $(t-1)/t$.

**Sharp universal bound.** For nonnegative weights $\theta_S$ on subgrounds with $\sum_{S\ni i}\theta_S\le1$ at each point,
$$
 \boxed{\quad \sum_S\theta_S\ln |F[S]|\le \mathrm e\,L.\quad} \tag{2}
$$
Here $\mathrm e=\exp(1)$ is best possible over finite grounds. Equivalently there are nonnegative weights $v_i$ of total at most $\mathrm e\,L$ satisfying $v(S)\ge\ln|F[S]|$ for all $S$. This follows by finite linear programming duality, minimizing total point weight subject to those lower bounds.

In contrast to [projection weights](equivalence.md#4-an-equivalent-condition-on-the-projections-of-one-family), these are **lower** bounds on sums over subgrounds keeping all rows contained there. The stronger total $L$ fails even with three subgrounds. The example below does not contradict the projection condition or Frankl.

## 1. Private projections

For each index read a uniform row of $F[S_j]$ in a fixed order. Assign to each point the conditional entropy of its bit given preceding bits, in nats. The weights sum to $\ln|F[S_j]|$ and vanish outside $S_j$.

Sample $k$ distinct indices uniformly without replacement. In each selected subground take the projection onto its points belonging to none of the other selected subgrounds. The product of these projection counts is at most $|F|$, since the union of representatives recovers all the chosen projections. The conditional entropy charges on each projection sum to at most its log count.

Each index is selected with probability $k/t$. Given its selection, each of its points remains private with probability at least $\binom{t-a}{k-1}/\binom{t-1}{k-1}$. Taking expectations and maximizing over $k$ proves (1).

For (2) put $T=\sum_S\theta_S$. If $T\le1$ the conclusion is immediate. Otherwise take independent subgrounds with probabilities $\theta_S/T$ and let $c=1/T$. The same argument gives
$$
 k c(1-c)^{k-1}\sum_S\theta_S\ln |F[S]|\le L .
$$
Repeated labels present no difficulty, since they have no private points in that draw. Take $k=\lfloor1/c\rfloor$. The coefficient $kc(1-c)^{k-1}$ increases on $[1/(k+1),1/k]$ and at the left end is $(k/(k+1))^k>\mathrm e^{-1}$. This proves (2).

## 2. Extremal families

Index the blocks by all $a$-subsets of $[t]$. Let $S_j$ be the union of the blocks whose labels contain $j$. Every point lies in exactly $a$ subgrounds. Each subground uses $D=\binom{t-1}{a-1}$ blocks.

For a positive integer $M$, put in block $I$ a fixed point and disjoint groups of $M$ points for $j\in I$. The family $A_j$ meets precisely $S_j$'s blocks. It fills each such block except for an arbitrary subset of the group for $j$, independently across blocks. Include the empty set and all unions of any of these families to form $F$. One row per selected family suffices because $A_j$ is itself union-closed.

Each $|F[S_j]|\ge 2^{MD}$. A specified selection of $k$ families gives exactly $2^{M k\binom{t-k}{a-1}}$ outputs. Only blocks covered exactly once allow variation and each of the $k$ indices has $\binom{t-k}{a-1}$ such blocks. The exponent divided by $MD$ is precisely the $k$th expression in $R(t,a)$ by cancellation of factorials. Thus
$$
 MD R(t,a)\le\log_2 |F|\le MD R(t,a)+t.
$$
Sending $M$ to infinity proves sharpness of (1).

Give each listed subground weight $1/a$, adding weights in the event of repetition. The ratio of the left side of (2) to $L$ approaches $t/(a R(t,a))$ for fixed $t,a$. Now fix an integer $s\ge2$ and let $t=sa$ with $a$ tending to infinity. Then
$$
 R(sa,a)\ \longrightarrow\
 \max_{k\ge1} k(1-1/s)^{k-1}=s(1-1/s)^{s-1}.
$$
Indeed each fixed term converges by writing the binomial ratio as a product. Uniformly for $a\ge2$ the terms are bounded by $k(1-1/(2s))^{k-1}$, which tends to zero. This justifies taking the limit of the maxima. Compare consecutive terms to locate the maximum at $s-1,s$. The limiting packing ratio is $(1-1/s)^{-(s-1)}$, tending to $\mathrm e$ as $s$ grows. This proves sharpness of (2).

## 3. A finite obstruction

Take $t=3$, $a=2$, $M=3$. Each of the three blocks has seven points and the family has **383 members**. Each $S_j$ retains **65 members**. Indeed each one-family selection gives 64 rows of its own support. The three two-family selections give 64 each on the full support and share just the full row, also obtained by selecting all three. Include the empty set. The [checker](check_support.py) constructs the rows and tests these counts directly.

If weights of total $\ln383$ dominated the three log restriction sizes, summing them would give $2\ln383\ge3\ln65$, whereas $383^2<65^3$. The three fixed points of this example are abundant. The obstruction concerns the proposed weights only.

Run `python3 -IB check_support.py | diff -u support_checks.txt -` with Python 3.10 or later. This draft and software were prepared with AI assistance for independent review.
