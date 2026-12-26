# A common upward transport for arbitrary conditional laws

[Mask inequality](README.md) · [Intersection estimate](consequences.md) · [Type construction](../../../../../research/full-conjecture/union-products/product-rates.md) · [Earlier transport for a hit test](../../orders/transport/)

**Research draft, 23 December 2026.** This argument is conditional only on the preceding mathematical deductions, which await independent review. It uses the upper-bound direction of the type construction and includes the details to handle zero probabilities.

## From intersections to probability laws

For any two laws $\mu,\nu$ on $F$ let $T(\mu,\nu)$ be the maximum entropy of a row $Z\in F$ with a coupling
$$
                X\sim\mu,\qquad Y\sim\nu,\qquad X\cup Y\subseteq Z .
$$
The input rows may depend on one another. The constant top row is feasible and compactness gives attainment.

Take an arbitrary pair $(E,X)$ with a finite label and $X\in F$, with conditional laws $\mu_e$. Let $E'$ be an independent label of the same law, $L=\ln|F|>0$, $P=\max_i\Pr(i\in X)$ and $D=L-H(X\mid E)$. For every universal bound $0<d\le c$,
$$
 \boxed{\quad L-\mathbb E T(\mu_E,\mu_{E'})
       \le D+\frac{(P-d)_+L+\sqrt{LD}}{d} .\quad}                  \tag{1}
$$
No closure or monotonicity of the conditional supports is required.

**Proof.** For each $e$ and word length $k$, approximate $\mu_e$ by empirical proportions $\mu_{e,k}$ with denominator $k$, using only letters of positive probability. Given label $e$, choose a uniform word $W$ among all words of these proportions in $F^k$. Write $A_{e,k}$ for the upward closure of this type inside $F^k$. There are two useful bounds.

1. Every coordinate position has conditional law $\mu_{e,k}$. In particular the pooled maximum $P_k$ tends to $P$. By the multinomial count and Stirling's formula, $H(W\mid E)/k\to H(X\mid E)$.
2. For each pair $e,f$, choose a uniform $Z^k$ in $A_{e,k}\cap A_{f,k}$. For each such word select two witnessing words of the given types below it. Read all three words at the same independent uniform position $I$. The witnesses have laws $\mu_{e,k},\mu_{f,k}$, and $Z_I$ is above both. Consequently
$$
 \frac1k\ln|A_{e,k}\cap A_{f,k}|=\frac1k H(Z^k)
       \le H(Z_I\mid I)\le H(Z_I)\le T(\mu_{e,k},\mu_{f,k}).
$$
Taking a convergent subsequence of maximizing couplings shows that the limsup of the right side is at most $T(\mu_e,\mu_f)$.

Apply the [intersection estimate](consequences.md#1-intersections-of-upper-events) on $F^k$ with these upper families. In that proof one can use $kL-H(W\mid E)$ directly in place of $kL-H(W)+H(E)$ since only the lower bound on conditional entropy is used. Divide by $k$ and take limits using the two bounds above. This proves (1).

## Two arbitrary groups of rows

Suppose $m\to\infty$, $H(X)=L-o(L)$ and $P\to c$. Then for any labels with $I(X;E)=o(L)$ the left side of (1) is $o(L)$. The number of labels can grow. In particular take any two events $G,H$ on rows of probabilities $g,h>0$, and write $\mu_G,\mu_H$ for the respective conditional laws. Toss an independent fair coin to pick an event, using its label when it holds and a third label otherwise. The two distinct event labels occur across independent draws with probability $gh/2$. Hence
$$
 L-T(\mu_G,\mu_H)\le \frac{2}{gh}
 \left[D_*+\frac{(P-d)_+L+\sqrt{LD_*}}d\right],
 \qquad D_*=L-H(X)+\ln 3 .
$$
If $g,h$ stay bounded below, taking $d=c$ gives a **single distribution of entropy $L-o(L)$ reachable upwards from either conditional law**. This includes uniform counting on any two positive-density groups, even overlapping groups lacking union closure.

The conclusion controls the distribution of the sources as well as the number of destinations. For example, any subcollection of either group of conditional probability at least $\eta>0$ must send at least $\eta$ mass to its upper closure under this same transport. The statement allows the destination to exceed the union. The earlier hit-test result has a stronger output restriction and a sharper finite error in its own setting.

## More than two inputs and a test for the order distribution

Let $\alpha$ be any [universal distribution on union orders at $c$](../../orders/#1-a-universal-test), and $a_k=\Pr_\alpha(s\ge k)$ for $k\ge2$. Such a distribution exists. Define $T_k$ as before, now requiring the destination to contain all $k$ input rows. Let $E_1,\ldots,E_k$ be independent labels. For $0<u<1-P$, $u\le1/e$ (Euler's number $e$), put $t=c/\max(c,P+u)$. Then
$$
 a_k t^k\left(1-\frac{\mathbb E T_k(\mu_{E_1},\ldots,\mu_{E_k})}{L}\right)
             \le 1-t+\frac{tD}{euL}.                               \tag{2}
$$

First work in a single family with conditional laws supported in specified nonempty upper sets $A_E$. Put $J_k=\mathbb E\ln|\bigcap_{j=1}^k A_{E_j}|$. We prove (2) with $J_k$ in place of the mean transport entropy. Optimize conditional entropy subject to the relaxed cap $P+u$, as in [§3](README.md#3-entropy-optimization-and-random-omissions). The original law is strictly feasible, so the same dual minimizer exists, possibly with every weight zero. Let $H_*$ denote the optimal conditional entropy and $w$ the sum of the multipliers. Testing those multipliers at the original cap gives
$$
                   H(X\mid E)\le H_*-uw .
$$
The conditional uniform families after marking have mean log size $M\ge H_*-w/e$, since $z\ln(1/z)\le1/e$. Hence
$$
           L-M\le L-H_*+w/e\le D/(eu)
$$
using $eu\le1$. Their pooled frequency is at most $P+u$.

Draw such a family with probability $t$, otherwise the empty-row singleton. The universal comparison gives mean log product size at least $tM$ when the order is sampled from $\alpha$. Every product has size at most $m$ if it contains a real factor, and size one otherwise. On the event that the order is at least $k$ and its first $k$ factors are real, the product lies in the intersection of their ambient upper sets. This event has probability $a_k t^k$ and conditional mean log product size at most $J_k$. Thus
$$
             a_k t^k(L-J_k)\le L-tM ,
$$
as required. Apply this to the upward closures of types above, with word length going to infinity and $k$ fixed. The same witness argument for $k$ words gives (2).

Consequently if $D=o(L)$ and $P\to c$, each fixed $k$ with $a_k>0$ has mean transport entropy $L-o(L)$. Take limits first at fixed $u$, then as $u$ decreases to zero. For $k$ dense groups choose one uniformly at random and record its label on success as above. The probability of drawing all $k$ different group labels is bounded below. Thus the groups have a common destination of entropy $L-o(L)$.

In particular, if three dense upper events along such a sequence have intersection size at most $m^{1-\eta}$ for fixed $\eta>0$, then **every universal order distribution at $c$ must be concentrated on pairs**. Otherwise (2) forces a common destination supported on that intersection. We do not know if such a sequence exists.
