# A sharp closure test from the union channel

[Whole-row entropy comparison](README.md) · [Integer checker](closure.py) · [Results](closure.txt)

**Research draft, 12 December 2026.** A normalization by the probability of staying in the family strengthens the entropy test. It also characterizes union closure at an explicit choice of addition probabilities. A cyclic example shows why fitting a random mask at frequency $0.425$ alone is insufficient.

## 1. Normalize by the chance of staying

Use ordinary sets. Write $W_z$ for the law of $z\cup L$ where $L$ is a random set with any fixed law. Let $\mathcal F$ be a nonempty family on $n$ points, $b_x=W_x(\mathcal F)$, and assume $b_x>0$ on $\mathcal F$. This holds if the empty set has positive probability under the law of $L$.

**Lemma.** If $\mathcal F$ is union-closed, then for every starting set $z$,
$$
 T_z=\sum_{x\in\mathcal F}\frac{W_z(x)}{b_x}\le1. \tag{1}
$$
Indeed every term with $W_z(x)>0$ has $z\subseteq x$. Whenever $z\cup L$ belongs to $\mathcal F$, so does $x\cup L=x\cup(z\cup L)$. Hence $b_x\ge b_z$. If $b_z>0$, compare with the sum with constant denominator $b_z$. If $b_z=0$, every numerator vanishes.

For any law $\mu$ supported on $\mathcal F$ and any reference $Q=\sum_z\omega_z W_z$, this implies
$$
 D(\mu\Vert Q)\ge\mathbb E_\mu[-\log_2 b_X]. \tag{2}
$$
The masses $Q_x/b_x$ on the family sum to at most one, so their relative entropy from $\mu$ is nonnegative. In fact, if their sum is $c>0$, the slack in (2) equals $-\log_2 c$ plus the divergence from $\mu$ to their normalization.

For uniform $\mu$ and the channel of the [whole-row proof](README.md#2-entropy-recovery-and-a-restriction-on-actual-families), (2) strengthens (4) there by an explicit nonnegative term. Put $N=|\mathcal F|$, let $\pi_S$ be the product of the input marginals on $S$, and set
$$
 d_x=2^{|S|}\pi_S(x\cap S)b_x,\qquad
 \lambda_x=\frac{d_x}{\sum_{y\in\mathcal F}d_y}.
$$
Bayes' rule for the reverse law $R_u$ in that proof gives
$\sum_{u\in\mathcal F} R_u(x)=d_x$ for $x\in\mathcal F$, since the part outside $S$ is unchanged. Also $\mathbb E_\mu\log_2(2^{|S|}\pi_S(X\cap S))=R_S$. Consequently
$$
 \mathbb E_\mu[-\log_2 b_X]=
 R_S-\log_2\left(\frac{1}{N}\sum_{u\in\mathcal F} R_u(\mathcal F)\right)
 +D(\mu\Vert\lambda).
$$
This version uses the individual probabilities $b_x$ before taking logarithms.

## 2. Exactly how much noise detects every failure?

Fix $n\ge2$ and $0<t<1$. For each interval $z\subseteq C$ of the Boolean lattice, start at $z$ and add each point of $C$ independently with probability $t$. All other points have addition probability zero. Use this same law of $L$ throughout (1), including in its denominators. Denote the result by $T_{z,C}$.

**Theorem.** The inequalities $T_{z,C}\le1$ for all $z\subseteq C$ characterize union closure on $n$ points precisely for
$$
 t^{\lfloor n/2\rfloor}+t^{\lceil n/2\rceil}>1 . \tag{3}
$$

For a failure choose $C$ equal to a missing union of two members. Extend those members to maximal members $A,B$ of $\mathcal F\cap 2^C$. They are distinct, and $A\cup B=C$. Take $z=A\cap B$. The only successful output starting at $A$ is $A$ itself, of probability $(1-t)^{|C\setminus A|}$. This factor cancels in (1). The same applies to $B$, so
$$
 T_{z,C}\ge t^{|A\setminus B|}+t^{|B\setminus A|}.
$$
For fixed total exponent the sum is minimized at the most balanced split by convexity. Increasing the total up to $n$ can only decrease this minimum. This proves detection under (3). It also detects a violation at smaller $t$ whenever the two maximal members have sufficiently small symmetric difference.

Conversely, partition the ground into two disjoint sets of sizes $\lfloor n/2\rfloor,\lceil n/2\rceil$ and take just these two members. If at most one is reachable the test passes by direct cancellation, since its one contribution is at most one. Reaching both requires $z=\varnothing$ and $C$ equal to the full ground. The sum in that case is the left side of (3). Thus equality in (3) with the right side fails to detect this family.

For unequal parameters $0<t_i<1$ on $C$, the same proof gives the exact criterion
$$
 \min_{\varnothing\ne A\subsetneq[n]}
 \left(\prod_{i\in A} t_i+\prod_{i\notin A}t_i\right)>1 .
$$
Extend any two nonempty disjoint differences to a partition by distributing the unused points. This can only reduce the two products. The partition attaining the minimum again gives sharpness.

## 3. An obstruction at 0.425 on every coordinate subset

Take $n=40m$, $k=17m$, $m\ge1$, and $\mathcal F$ the $n$ cyclic intervals of length $k$ on $n$ points. The uniform law $\mu$ has point frequencies $17/40$. The family is separating and point-transitive, and fails union closure.

Allow arbitrary independent addition probabilities $0\le t_i\le1/2$ with no constraint on the latent starting mask $z$. For this family
$$
 \boxed{\displaystyle
 \min_\omega D(\mu\Vert\omega W)
   =\frac{23}{40}\sum_i -\log_2(1-t_i).} \tag{4}
$$

Indeed for $z\subseteq x\in\mathcal F$ the contribution to (1) is $\prod_{i\in x\setminus z}t_i$ since the family is an antichain. If $z$ is nonempty and lies in a length-$k$ interval, there are at most $k-|z|+1$ such intervals containing it. To see this, cut at a point of $z$ and lift the intervals through that point to the integer line. Since $2k<n$, each other point of $z$ has at most one possible lift within distance $k-1$. The span of the lifted points is at least $|z|-1$. With $d=k-|z|$, the sum is therefore at most $(d+1)2^{-d}\le1$. For $z=\varnothing$ it is at most $40m\,2^{-17m}<1$. Thus (1) holds for these channels, and the argument for (2) applies. Equality is attained by $\omega=\mu$, since each row can reach only itself in the family. Averaging its negative log retention probability gives (4).

For a nonempty subset $S$ in [the entropy test](README.md), take $t_i=3/23$ there and zero elsewhere. With $q=23/40$ the best possible guarantee $R_S-\delta$ in (1) of that proof is exactly
$$
 |S|\big(1-h(q)-q\log_2(2q)\big)
 =|S|(1-q)\log_2(2(1-q))<0.
$$
Nevertheless, couple a uniform interval with itself half the time and otherwise with a uniformly chosen immediate neighbor. Both marginals remain uniform. The union is uniform on the $2n$ intervals of lengths $k$ and $k+1$, gaining **one bit**. Even the joint probability matrix of this coupling is positive semidefinite, since it is $(I+P)(I+P)^\top/(4n)$ for the cyclic shift matrix $P$.

This separates the loss in the independent thinning test from the ability of a positive semidefinite coupling to increase entropy. Nothing here rules out an approximation theorem that uses additional structure of a hypothetical union-closed counterexample.

For finite search, the [rank inequalities](ranks.md) use upper bounds on the number of comparable pairs and give linear constraints in the counts at each rank.

## Checks

Run with Python 3.10 or newer

~~~sh
python3 -IB closure.py | diff -u closure.txt -
~~~

At $t=3/4$ on four points (3) holds. The [integer test](closure.py) compares the channel criterion against direct union closure on every nonempty family, with all 81 intervals available and early exit on a violation. It also checks the span estimate on every nonempty subset of a fixed length-17 interval and the scalar inequalities through 1,280 points.
