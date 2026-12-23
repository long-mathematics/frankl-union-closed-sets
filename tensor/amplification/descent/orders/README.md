# One distribution on union orders for every family

[Transport across a split](transport/) · [Product descent](../) · [Trace consequences](traces.md) · [Two-family formulation](../../../../research/full-conjecture/union-products/equivalence.md) · [Research log](../../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** Let $c$ be the infimum of the largest uniform point frequency over finite union-closed families of distinct finite sets with nonempty union. We prove that there is **one distribution on the integers $s\ge2$**, of mean at most $1/c$, under which the expected log size of a union product cannot decrease for any random union-closed family with averaged frequencies at most $c$. The same distribution works for every finite ground and every input law. The bound on the mean limits how much of the comparison can come from high orders.

## 1. A universal test

A draw $A$ is a random nonempty union-closed family of subsets of a fixed finite ground. One-row families, including $E=\{\varnothing\}$, are allowed. Put
$$
 P=\max_i\mathbb E\,p_i(A),\quad M=\mathbb E\ln|A|,\quad
 M_s=\mathbb E\ln|A_1\vee\cdots\vee A_s|,
$$
where $p_i(A)$ is the uniform frequency within $A$, the $A_j$ are iid draws, and the product consists of all distinct unions of one row from each family. Use $P=0$ for an empty ground.

**Theorem.** For $0<b\le1/2$, the following conditions are equivalent.

1. $b\le c$.
2. There exists a probability law $\alpha$ on $\{2,3,\ldots\}$ such that for **every** draw with $P\le b$,
   $$
                       \sum_{s\ge2}\alpha_s M_s\ge M .                \tag{1}
   $$

At $b=c$, every such law satisfies
$$
         \mathbb E_\alpha s\le 1/c,\qquad \alpha_2\ge 3-1/c.         \tag{2}
$$
In particular $c\ge2/5$ gives at least half of the weight to pairs. At $c=1/2$ only pairs remain. This is consistent with the [pair characterization](../../../../research/full-conjecture/union-products/equivalence.md), which gives a quantitative bound for all $P$ under Frankl's conjecture.

**Proof of necessity.** It suffices to construct the law at $b=c$. Fix this value. Initially allow an extra value $s=\infty$, with the indices topologized as the one-point compactification of the discrete integers $s\ge2$. For each draw $M_s$ extends continuously to this point. Indeed the support of the draw is finite, and each supported family appears among the first $s$ draws with probability tending to one. Repeated factors have no effect because $A\vee A=A$. Thus $M_\infty$ is the log size of the product of all supported families.

For one draw with $P\le b$, the [descent lemma](../#1-turning-a-gap-for-independent-draws-into-a-finite-family) gives
$$
               \max_{2\le s\le\infty}(M_s-M)\ge0.
$$
If the maximum were negative we would have $M>0$ and a strict uniform gap. The lemma would imply $c<P$.

For a finite list of such draws, any nonnegative integer combination of their profiles $s\mapsto M_s-M$ is itself a profile, by taking independent Cartesian products on disjoint grounds with the specified numbers of copies. The largest averaged frequency stays at most $b$. Consequently every convex combination of the profiles has nonnegative maximum, first by rational scaling and then by uniform approximation on the compact index set.

By finite-dimensional separation, some probability on the orders, including possibly infinity, gives nonnegative expectation to every profile in the list. Indeed the compact convex hull of their joint value vectors as $s$ varies must intersect the nonnegative orthant. A strict separator otherwise gives a convex combination with negative maximum. Each expectation constraint is closed in the weak topology on probabilities on the compact order space. Compactness and the finite intersection property now give one law working on **all lists**.

**Endpoint and mean.** Use the compact-space law just constructed at $b=c$. Take deterministic families of largest frequency $p\to c$ and size at least two. For fixed $0<\tau<c$ use the family with probability $r=(c-\tau)/p$, the whole-ground singleton with probability $\tau$, and $E$ otherwise. This is feasible since $r+\tau\le1$ and $P=c$. Log sizes are now normalized by the log size of the deterministic family. A product has normalized size one in logarithmic units exactly when it contains a real draw and no top singleton. Hence, passing to the limit $p\to c$,
$$
  1-\tau/c
   \le\sum_{s<\infty}\alpha_s
       \left[(1-\tau)^s-\{\tau(1/c-1)\}^s\right]
   \le\sum_{s<\infty}\alpha_s(1-\tau)^s .
$$
Letting $\tau$ decrease to zero excludes any mass at infinity. Then
$$
              \sum_{s\ge2}\alpha_s
                 \frac{1-(1-\tau)^s}{\tau}\le 1/c .
$$
Monotone convergence gives (2), since $s\ge3$ off order two. The argument applies to every law satisfying (1) at $c$. This proves necessity for $b=c$ and hence for all $b\le c$.

**Sufficiency.** If $c<b$, take a deterministic family with $p<b$. Replace it with the whole-ground singleton with a small positive probability $\tau$ so the averaged frequencies stay below $b$. Then $M=(1-\tau)\ln m$ and $M_s=(1-\tau)^s\ln m$, contradicting (1). This proves the equivalence.

## 2. Transferring to an arbitrary frequency

Fix a law $\alpha$ satisfying (1) at $c$, and let $G(z)=\sum_{s\ge2}\alpha_s z^s$. For any draw with $P\ge c$ put $r=c/P$, $u=1-r$. Replace each draw independently by $E$ with probability $u$. Given an order $s$ the number $K$ retained is binomial with parameters $s,r$. Set
$$
       B=\Pr(K\ge2)=1-G(u)-r G'(u),\qquad
       \beta_j=\Pr(K=j\mid K\ge2)
$$
for $s$ sampled from $\alpha$. Then $B\ge r^2$, and
$$
 \boxed{\displaystyle
  \sum_{j\ge2}\beta_j(M-M_j)
        \le \frac{u-G(u)}{B}M
        \le \frac{P-c}{c}M .}                                     \tag{3}
$$
Indeed (1) gives $rM\le\Pr(K=1)M+\sum_{j\ge2}\Pr(K=j)M_j$. For the last bound it suffices to prove $B\ge r(1-G(u)/u)$ at $u>0$. At each $s$, the event that the first draw and at least one other survive has probability $r(1-u^{s-1})$. The case $u=0$ is immediate.

We also have
$$
            \mathbb E_\beta(j-2)\le\frac{1/c-2}{r}.                 \tag{4}
$$
In each realization $(K-2)_+$ is at most the number of survivors after the first two positions. Take expectations and use $B\ge r^2$.

These statements keep the same order law when $P$ is the same. One may also use an upper bound $P_0\ge\max(c,P)$ throughout (3)–(4), thinning at rate $c/P_0$. In particular for any deterministic family with maximum $p$, use $P_0=p$ for **all projections at once**. [The trace argument](traces.md) uses this uniformity. Neither the existence theorem nor the mean bound proves that the law at a hypothetical $c<1/2$ can be taken to be concentrated on pairs.
