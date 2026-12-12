# Four positions suffice in the permutation comparison

[Two-family equivalence](../equivalence.md) · [Ongoing research](../../../ongoing.md) · [Explicit design](check.py) · [Output](checked.txt)

Research draft for independent review · 12 December 2026

The [two-family reduction](../equivalence.md#3-from-the-list-to-one-union-closed-family) takes one copy of the ground per permutation of a list of $t$ families. We reduce its $t!$ copies to **at most $80t^2(t-1)$** for a suitably prepared list of power-of-two length. This is an existence bound. There is also a deterministic construction in polynomial time in $t$, with a larger bound. For $t=16$ and nine active entries we give **5,760 explicit blocks**.

The counts refer to a single product before the final repetition that makes the largest layers dominate. They do not bound the number of rows, the initial list length, or the repetition count by a universal constant. The comparison is conditional on finding a strict violation of the averaged inequality. We have no such violation.

## 1. The block comparison

Let $A_1,\ldots,A_t$ be a list of nonempty union-closed families on a common nonempty finite ground $U$. Designate $a$ entries active. Every other entry is the singleton family $\{U\}$, which absorbs every union product. Write $A\vee B$ for the family of distinct unions of one row from each. Use bits. Define
$$
 b_1=\frac1t\sum_i\log_2|A_i|,\qquad
 b_2=\frac1{t(t-1)}\sum_{i\ne j}\log_2|A_i\vee A_j|.
$$
An assignment $\pi$ permutes the list among the $t$ positions. For a nonempty set $S$ of positions let
$$
 f_S(\pi)=\log_2\left|\bigvee_{i\in S}A_{\pi(i)}\right|.
$$

We seek a multiset of $D$ assignments with uniform average denoted by $\mathbb E_\pi$, such that
$$
 \mathbb E_\pi f_{\{i\}}=b_1,\qquad
 \mathbb E_\pi f_{\{i,j\}}=b_2\quad(i\ne j),\qquad
 \mathbb E_\pi f_S\le b_2\quad(|S|\ge3). \tag{1}
$$

Indeed, take $P_i=\prod_\pi A_{\pi(i)}$ on $D$ disjoint copies of $U$. Then $\log_2|P_i|=Db_1$, and every product of unions using at least two distinct positions has log size at most $Db_2$. Each block is still a permutation of the given list, so the point frequencies averaged over the $P_i$ are unchanged.

If $b_2<b_1$ and each list-average frequency is at most $\rho<1/2$, choose any positive integer $m$ satisfying
$$
 (2^{t+1}+\tbinom t2)2^{-mD(b_1-b_2)}<(1-2\rho)t .
$$
Take the union of the families $\bigvee_{i\in S}P_i^{\times m}$ over nonempty $S$. Union closure follows because each $P_i$ is union-closed. A pairwise intersection of singleton layers lies in their union product. Thus the row count is at least $t2^{mDb_1}-\binom t2 2^{mDb_2}$ and each degree is at most $\rho t2^{mDb_1}+2^t2^{mDb_2}$. This would be a counterexample on $mD|U|$ points.

## 2. A criterion using four positions

Suppose every position gets each active entry with probability $1/t$ and every ordered pair of distinct positions gets each ordered pair of distinct active entries with probability $1/(t(t-1))$. We may ignore permutations of identical absorbing entries. This proves the two equalities in (1).

Fix $S$, $s=|S|\ge3$, two distinct positions $i,j\in S$ and two distinct active entries $u,v$. It suffices that
$$
 \Pr(\pi(S)\text{ all active}\mid\pi(i)=u,\pi(j)=v)\le 2/s . \tag{2}
$$
In fact $f_S$ vanishes unless every position in $S$ is active. Use the [pair projection inequality](../equivalence.md#1-controlling-higher-products-by-pairs) on the event they all are. It gives
$$
 \mathbb E f_S\le\frac1{s-1}\sum_{\{i,j\}\subseteq S}
 \mathbb E\!\left[\mathbf1_{\pi(S)\text{ all active}} f_{\{i,j\}}\right]
 \le\frac{\binom s2}{s-1}\frac2s\, b_2=b_2 .
$$
The pair projection inequality follows by keeping the first input tuple in lexicographic order for each output. Each pair of entries in such a tuple is the first for its pairwise union. The entropy chain rule on a uniform kept tuple gives the claimed factor $1/(s-1)$.

**Four-position theorem.** If $t\ge4$, $a/t\le2/3$ and the images of every four distinct positions have the uniform ordered law without replacement, then (1) holds.

To see this, condition on the pair in (2). In the other $r=s-2$ positions let $Z$ count absorbing entries. Their indicators have common mean $\nu=(t-a)/(t-2)\ge1/3$ and pairwise nonpositive covariance, by sampling without replacement. Thus $\mathbb E Z=r\nu$ and $\operatorname{Var}Z\le r\nu(1-\nu)$. Cauchy–Schwarz on $Z\mathbf1_{Z>0}$ gives
$$
 \Pr(Z=0)\le\frac{\operatorname{Var}Z}{\operatorname{Var}Z+(\mathbb EZ)^2}
 \le\frac{1-\nu}{1-\nu+r\nu}\le\frac2{r+2}.
$$
If $a<2$ the product of any two distinct entries is already absorbing. This suffices without any additional condition.

## 3. A cubic bound from affine maps

Now let $t=2^k\ge4$ and $a/t\le3/5$. Use the $t(t-1)$ affine permutations $h(x)=cx+d$ of the field $\mathbb F_t$, with $c\ne0$. Given two distinct inputs and two distinct outputs, exactly one $h$ maps the first pair to the second. A batch consists of $\pi=\sigma\circ h$ over all these $h$, for one fixed permutation $\sigma$ of the field. Every batch has the required singleton and pair averages exactly.

Take $80t$ independent batches with uniform random $\sigma$. For $s=|S|\ge3$ let $X$ be the batch average of $f_S$ divided by $b_2$. If $b_2=0$, all pair costs vanish and (1) follows directly. Otherwise
$$
 0\le X\le s/2,\qquad
 \mathbb E X\le (s/2)(3/5)^{s-2}.
$$
For the first inequality use the pair projection bound and exact pair averages. For the second, a uniform $\sigma$ gives a uniform permutation for each $h$. After exposing two active entries, each successive conditional active fraction is at most $3/5$. Use the same indicator estimate as in Section 2.

With $z=11/10$, convexity bounds $z^{2X}$ by the chord on $[0,s/2]$. Thus
$$
 \mathbb E z^{2X}\le1+(3/5)^{s-2}(z^s-1)
 \le 1+(3/5)(z^3-1).
$$
The second term decreases with $s$ since $(1-3z/5)z^3\ge2/5$. Markov's inequality for the product over batches bounds the probability that the overall average of $f_S$ exceeds $b_2$ by
$$
 \left(\frac{1+(3/5)(z^3-1)}{z^2}\right)^{80t}
 =(5993/6050)^{80t}<2^{-t}.
$$
A union bound over all subsets gives (1) simultaneously with positive probability. This proves the stated cubic bound. The assignments here can depend on the input families. Section 4 gives a uniform construction depending only on the active positions.

**Why the list format is sufficient.** Start with a hypothetical strict failure $J<2(1-p)L$ of [the averaged inequality](../equivalence.md), with $L>0$. Keep the original draw with probability $\delta=1/8$ and otherwise take $\{\varnothing\}$. For the new law,
$$
 L'=\delta L,\quad J'=\delta^2 J+2\delta(1-\delta)L,\quad p'=\delta p.
$$
The strict failure persists. Take a proportion $\lambda$ of active draws from this new law and fill the rest with $\{U\}$, where
$$
 1/(2(1-p'))<\lambda<3/5,\qquad \lambda J'< L'.
$$
Such a choice exists by strict failure and $1/(2(1-p'))\le4/7$. Its maximum mean frequency is below half and its with-replacement pair cost $\lambda^2J'$ is less than its singleton cost $\lambda L'$. Approximate the probabilities, keeping the active designation, by integer multiples of $1/t$ for sufficiently large powers of two $t$. All strict inequalities persist. The with-replacement pair average of this list equals $(1-1/t)b_2+b_1/t$ by union closure, giving $b_2<b_1$ as needed.

## 4. Deterministic polynomial construction

Keep the parameters of Section 3 and use $R=40000kt^2$ batches. We describe how to choose the permutations in time polynomial in $t$. The procedure can be large even for moderate $t$.

For each ordered pair of positions $i,j$ and active entries $u,v$ as in (2), exactly one assignment in each batch gives those images. Look at that assignment. For every third position record the indicator of getting an absorbing entry. For every pair of other positions record the indicator of both getting absorbing entries. Require every recorded mean over batches to be within $\epsilon=1/(100t)$ of its exact expectation for uniform permutations conditioned on the pair. The targets are $\nu$ and
$$
 \frac{(t-a)(t-a-1)}{(t-2)(t-3)}
$$
respectively. A uniform random batch has these expectations. Indeed, first sample the batch and then a uniform assignment in it. This gives a uniform permutation, and the conditioning event has the same probability in each batch.

If these targets hold to the stated tolerance, then on the conditional sample each indicator has mean at least $0.39$. Two different indicators have covariance at most $3\epsilon$, since their exact covariance is nonpositive and their product of means changes by at most $2\epsilon$. Hence the count $Z$ of Section 2 has mean at least $0.39r$ and variance at most $r/4+3\epsilon r(r-1)\le0.28r$. Since $0.28<2(0.39)^2$, the same Cauchy–Schwarz bound proves (2).

There are at most $2t^6$ recorded means. For independent uniform batches each fails with probability at most $2\exp(-2R\epsilon^2)=2\exp(-8k)$. For completeness, the log moment generating function of a centered Bernoulli variable has second derivative at most $1/4$, the variance under exponential tilting. Its value and derivative vanish at zero, giving the bound $z^2/8$ in natural logs. Apply Markov at $z=\pm4\epsilon$ to the sum. The expected number of failures is at most $4t^6\exp(-8k)<1$.

Fix each $\sigma$ one image at a time, always choosing an available value that does not increase the conditional expected number of failures. The average over choices equals the current expectation, so this is possible. For each recorded indicator, the probability of failure is a binomial tail calculation for the unstarted batches with a possible additional Bernoulli trial for the current batch. To compute that trial's probability, enumerate the possible preimages of $u,v$ under the partially fixed $\sigma$. Each pair determines $h$ uniquely. Then expose the images under $\sigma$ of the one or two other specified $h$-values. At most four new assignments are needed, with uniform probabilities among unused options. The resulting counts and binomial tails have polynomial bit length and all comparisons can use rational arithmetic. The final number of failures is an integer below one. The resulting $R t(t-1)$ assignments work for every choice of the active families.

## 5. Explicit example with 16 positions

Use nine active slots and seven absorbing slots. Identify the 16 positions with binary polynomials modulo $X^4+X+1$, encoded by coefficient bits in increasing degree. Start with the ordered tuple
$$
 (0,1,2,3,4,5,8,10,13).
$$
Send its entries to $cx+d$ for each $c\in\{1,8,12,10,15\}$ and all 16 translations $d$. This yields 80 different nine-element subsets. Within each ordered subset assign the nine active slots by all 72 invertible affine maps of $\mathbb F_9$, using $i^2=-1$ over $\mathbb F_3$ and coding $a+bi$ by $a+3b$. Fill the other positions with the absorbing family.

Each active slot occurs 360 times at a specified position. Each ordered active pair occurs 24 times at any specified pair of distinct positions. For $s=2,\ldots,9$ the maximum number of the 80 subsets containing a specified $s$-set is, in order,
$$
 24,\ 13,\ 8,\ 5,\ 5,\ 2,\ 1,\ 1 .
$$
In each containing subset a prescribed active pair has exactly one assignment. Multiplying each maximum by $s$ gives at most 48, proving (2). Larger sets cannot be wholly active.

The [checker](check.py) generates all 5,760 assignments, verifies the counts and checks all $2^{16}$ subsets. This is a design for arbitrary input entries, with no assumption that a violating list of this length exists. It also checks the constants in Sections 3 and 4. Run with standard Python 3.10 or later.

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~
