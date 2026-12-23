# An entropy test for the equality case

Research note for independent review, 23 December 2026.

Let $\mathcal F$ be a finite union-closed family of distinct sets with nonempty union $V$, $n=|V|$, $m=|\mathcal F|$. Assume each frequency is **at most** half. A family is separating if all incidence columns are distinct.

**Claim.** If the family is separating and is not a power set, then
$$
 m<\frac{17}{48}2^n,\qquad
 \sum_i H_2(X_i)-H_2(X)>\log_2(48/17)
 \quad\text{when all frequencies are exactly half}.
$$
The size bound holds throughout the at-most-half case. The entropy statement concerns the exact-half case, with $X$ a uniform row and entropy in bits. Without separation the only extra possibility at or above this density is a power set with one column duplicated.

This uses the Boolean theorem of the [density manuscript](../../../density/frankl_density.tex) and the component argument in [Karpas, Section 4](https://arxiv.org/pdf/1708.01434#page=9). The [equality paper](https://github.com/long-mathematics/frankl-union-closed-sets/blob/90bfc79a71705db9ce75c5de3a17670b3801c7b9/research/equality/main.tex) makes the all-half test relevant to the universal conjecture. Its reduction can increase size and dimension. No finite cutoff transfers through that equivalence here.

## A strict shadow bound

Let $S$ be the external upper shadow, consisting of missing sets with a one-point deletion in the family. Let $J$ be the vertices outside $S$ having no cube neighbour in $S$. In any facet $P$ of the cube,
$$
 |S|+|J\cap P|\le 2^{n-1}. \tag{1}
$$
Indeed, each $Y\in S$ has a unique root $i$ with $Y-i\in\mathcal F$. No row inside $Y$ covers $i$, by union closure. Adjacent shadow vertices $Y,Y+j$ have the same root since the larger one's root can only be $i$ or $j$, and $j$ would imply $Y\in\mathcal F$. Each component of $S$ therefore misses some edge direction. Adding $J\cap P$ preserves this property since the added components are confined to one facet and have no edges into $S$. Kotlov's theorem as stated in Karpas, Theorem 4.1, proves (1).

In the separating all-half case the columns are incomparable. For $n\ge2$, unioning all rows missing $i$ gives $V-i$, because every other point occurs in one such row. Thus $V\in J$ and $|S|\le 2^{n-1}-1$. The one-point case is immediate.

## Applying the Boolean estimate

Write $N=2^n$, $\beta=m/N$. For $f=2\mathbf1_{\mathcal F}-1$ write $I$ for total influence and $B$ for the sum of the absolute singleton Fourier coefficients. As in the [signed identity](../../../density/b-correction/shadow/README.md), count directed exits $u_i$ from rows to missing sets on adding $i$, and reverse crossings $v_i$. Then $u_i-v_i=m-2d_i\ge0$, where $d_i$ is the degree of $i$. Consequently
$$
 I+B=4|S|/N\le\min(2,4(1-\beta)).
$$
For $17/48\le\beta<1/2$ the Boolean theorem forces $B=0$ and $I=2$. This gives exact half and contradicts (1) with the full set added.

For $1/2\le\beta<1$, Parseval gives
$$
 I+B\ge 8\beta(1-\beta)+\sum_i a_i(1-a_i),\qquad a_i=|\widehat f(\{i\})|.
$$
This excludes $\beta>1/2$. At equality every $a_i$ is zero or one. A coefficient of absolute value one makes $f$ a signed coordinate, excluded by the full union and the frequency hypothesis. Thus again all frequencies are half and $I=2$, impossible. Entropy now follows from $H_2(X)=\log_2 m$ and the $n$ fair bits. Compressing identical columns preserves size, closure and frequencies, and increases density by a factor of two per deletion. This proves the classification without separation.

## Local consequence after removing singleton factors

Whenever $\{i\}\in\mathcal F$, adjoining $i$ injects omissions into occurrences. Equality is forced, so this is a product with the full one-bit cube. Strip these factors to obtain $\mathcal G$. The total correlation is unchanged. Every nonempty $J$ of remaining points satisfies
$$
 |\mathcal G\cap 2^J|<(199/300)2^{|J|}.
$$
Otherwise maximize this density on nonempty $T\subseteq J$. The maximizer has at least two points since there are no singletons. Each point lies in at least half the pure rows on $T$ by comparison with its deletion. The [marked-set theorem](../../../density/marked/README.md) gives mean at least $|T|/2$ on every occupied exterior fibre for this same $T$. The global upper bound forces equality in each fibre, including the pure one, which is occupied. So every pure frequency there equals half. The classification above forces a power set since its density exceeds half. That contradicts the absence of singletons.

Thus the [quarter-bit improvement](README.md) applies to every union-closed subfamily of $\mathcal G$ with at least two rows, with the actual rows retained. Erasing an arbitrary fixed trace needs a separate justification.

## Checks

Run `python3 -IB equality.py | diff -u equality.txt -` here. The script enumerates all labelled union-closed families through five points by scanning in decreasing mask order, including the empty family. A newly included mask must already have all required unions with larger included masks. It checks (1) in each facet and the size, factor and local conclusions under their respective hypotheses. These finite checks are consistency tests. The argument in arbitrary dimension relies on the cited theorems.
