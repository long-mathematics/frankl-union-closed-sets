# Iterating posterior resampling at one coordinate

[Previous one-round test](../mixture/gram/limits.md) · [Gram lower bound](../mixture/gram/) · [Whole-row approach](../whole-row/) · [Rational checks](check.py) · [Results](checked.txt) · [Research log](../../../ongoing.md)

**Research draft, 12 December 2026.** Resampling can be iterated. Keep all the rows at each round, form any fixed union of at least two of them, draw several copies of the tree given this union and a signal, and repeat. We give the entropy accounting and a limit on a local proof with this construction.

For arbitrary finite depth, branching and mixtures in the model below, the frequency guarantee after dilution is strictly below **0.411078**. If the initial bits are independent given the histories in every experiment, it is strictly below **0.403991**. Neither bound requires a numerical lower bound on the relative price of the initial union. At omission probability $q=0.575$ the local growth factor in the first case, using $a=0.6595$ in (9), is less than $0.982582$.

These are upper bounds on a **proof method**. The examples are local laws. We do not construct a set family realizing them across coordinates. In particular, the results leave [the frequency lower bound](../mixture/gram/) and Frankl's conjecture unchanged.

## 1. The experiment

All entropies are in bits and $h$ is binary entropy. Take an input row $X$ with common omission probability $q\in(0,1)$. At one coordinate let $x$ denote the forecast of omission given its own history. Thus $\mathbb E x=q$ and $e=\mathbb E h(x)$.

Start with two rows of law $X$. At a given coordinate their current bits may have any coupling with the two prescribed forecasts given the histories. The local test must allow the two histories to be independent here. In particular every positive semidefinite lower comparison with independence, of any rank, allows this case with equality.

Write $W_0$ for the initial pair. For $j=0,\ldots,d$ take a fixed union $G_j$ of at least two distinct leaf positions of $W_j$, starting with both rows at $j=0$. At $j<d$ add a signal array $M_j$, then take $m_j\ge2$ independent repeats of $W_j$ conditional on $(G_j,M_j)$. The new tree $W_{j+1}$ consists of all the repeats and the shared signal array. Repeats include the old signals. The final output can also be a fixed average of union entropy estimates for different selections.

At the coordinate, $F_j$ is the history of the tree, $S_j$ its current symbols, and $T_j$ the omission bit of $G_j$, the product of the selected omission bits. Signals are drawn independently across coordinates given the tree, each from the current history and symbols. Suppress the index $j$ on the right, denote the current signal symbol by $M$, and set
$$
 R_j=\frac{mH(S,M\mid F)-H(S_{j+1}\mid F_{j+1})}{m-1}
      -H(M\mid T),\qquad
 L_d=H(T_d\mid F_d).
 \tag{1}
$$
For the actual experiment, summing $R_j$ over coordinates gives a lower bound on $H(G_j)$. Indeed
$$
 H(W_{j+1})=m H(W_j,M_j)-(m-1)H(G_j,M_j)
$$
and $H(M_j\mid G_j)$ is at most the sum of the symbol entropies given their respective omission bits. Also $H(G_d)$ is at least the sum of $L_d$. The charge $H(M\mid T)$ gives a stronger test than charging log alphabet size.

The **local relaxation** keeps the prescribed history and symbol marginals at each resampling. The common record contains $T,M$ and can disclose extra information. Given this record take independent copies of $(F,S)$ from the posterior. The next symbols are the $m$ copies of $S$ together with $M$. The next history contains the $m$ histories and may include an extra past from the record. The test must work when this extra past is constant. We do not enforce compatibility of the disclosures with other coordinates. This freedom is central to the result.

We allow fixed permutation symmetries of the leaves at each step. More precisely, choose a group $K_0$ preserving the first law, then $K_{j+1}$ a subgroup of the transformations permuting copies and applying $K_j$ within each copy. Each $K_j$ at a nonterminal step preserves the selected positions as a set, and the signal law is invariant under it. The disclosures below respect the same symmetries. This includes the usual independent swaps of the two arms in two posterior copies when forming the four cross-unions. Trivial groups are allowed.

Take a fixed finite collection of experiments with a separate allowed common record in each experiment and nonnegative weights $w_j$ on their scores $R_j$ and $w_d$ on $L_d$, totaling one across all experiments. Trees, selections, symmetries and weights are fixed across coordinates. Couplings of the first bits and signal laws may vary. Assume initially all nonterminal weights are positive. Section 6 treats zero weights and an extension to dependent repeats.

The local goal is a lower bound $\gamma e$ on the weighted score for every permitted law. We bound $(1-q)\gamma$ for $\gamma\ge1$, the threshold in the [usual dilution argument](../proof.md#1-the-entropy-statement-and-its-consequence). The proof uses two input laws of the **same mean** which force opposite requirements on the selections.

## 2. A cancellation and a pattern

Choose a class $Z$ determined by $F$, and use exactly $Z,T,M$ as common record. Write $F^m$ for the list of repeated histories, with no extra past. On a class, after replacing the aggregate signal charge by $H(M\mid T,Z)$, the score in (1) becomes
$$
 H(T\mid Z)-\frac{\operatorname{TC}(F^m\mid Z)}{m-1},\qquad
 \operatorname{TC}(F^m\mid Z)=mH(F\mid Z)-H(F^m\mid Z).
 \tag{2}
$$
Here and below a conditional expression can be evaluated at a fixed class and then averaged. The replacement increases the aggregate score by $I(M;Z\mid T)$. To verify (2), expand
$$
 H((F,S)^m,M\mid Z)
   =mH(F,S,M\mid Z)-(m-1)H(T,M\mid Z)
$$
and subtract $H(F^m\mid Z)$. In particular the contribution is at most one, and at most zero if the class determines $T$. It is also at most
$$
 \frac{m}{m-1}H(T\mid F,Z).
 \tag{3}
$$
Indeed $\operatorname{TC}(F^m\mid Z)=\operatorname{TC}(F^m\mid Z,T)+mI(F;T\mid Z)-I(F^m;T\mid Z)$.

Consider an initial pair with one marked position, equally likely to be either one. At each round share the orbit of the current marking under $K_j$. Conditional on this orbit make $m$ independent uniform choices in the orbit, concatenating the resulting markings. This is the actual marking law under (2) if the marks are read from histories and we include their orbit in $Z$, with any other class data invariant. Invariance makes the marking uniform within the orbit even given $T,M$. Induction gives invariance under the next group. In particular this process depends only on the fixed design.

Let $s_j$ be the probability that the selected union meets the marks at round $j$ in this process, including any terminal averaging. Write
$$
 s=\sum w_j s_j,\qquad W=\sum w_0
$$
over all experiments and rounds for $s$, and over the initial scores for $W$. A depth-zero experiment contributes its terminal weight to $W$. We have $s_0=1$.

## 3. Forecasts with a rare fair bit

Take independent initial histories with forecasts $0,1/2,1$ of probabilities $1-q-\delta/2,\delta,q-\delta/2$ for small $\delta>0$. Thus $e=\delta$. Share the initial unordered type and keep the initial classes separate at later steps, with the one pooling exception below. The class is always recoverable from histories.

* On type $\{1/2,1\}$ mark the fair bit and share the orbit of the marks. A selection missing the marks has $T=1$ surely. Thus (2) and the terminal bound give a weighted contribution at most $2\delta(q-\delta/2)s$.
* The two-fair type has mass $\delta^2$, with score at most one per unit mass. Types with only deterministic bits can be kept together within each unordered type, disclosing the orbit of the current deterministic bit pattern at each round. Their score is at most zero, since the orbit determines $T$.
* Pool types $\{0,0\}$ and $\{0,1/2\}$ into one class $B$. Their total weighted contribution is at most $O(\delta^2)$ as proved next.

Within $B$ distinguish at each step the histories with at most one fair position (good) from the rest (bad). Share only this distinction besides $B,T,M$. Bad trees stay bad. On good trees $T=0$ because every selection has at least two distinct positions. The unconditional expected number of fair positions in a tree is $O(\delta)$ since each copy has the right marginal. Hence the good class has mass bounded away from zero and its conditional probability of a fair position is $O(\delta)$.

At a nonterminal good class let $P$ be the law of $F^m$ on this class, $Q$ the product of its marginals, and $E$ the event that the next tree is bad. Then $Q(E)=O(\delta^2)$ and the loss in (2), weighted by the current price, is $c D(P\Vert Q)$ for $c=w_j/(m-1)>0$. Each newly bad tree can contribute at most one in total in all subsequent rounds. Its mass persists because classes are shared. The net contribution per unit mass of this good class is therefore bounded by
$$
 P(E)-cD(P\Vert Q)
 \le c\log_2(1+(2^{1/c}-1)Q(E))=O(\delta^2).
 \tag{4}
$$
This follows by nonnegativity of divergence from the law proportional to $2^{\mathbf1_E/c}Q$. Summing over finitely many rounds proves the assertion, uniformly in the signal laws. There are no bad trees initially in $B$.

Divide the weighted score by $\delta$ and send $\delta$ to zero. Necessarily
$$
 \gamma\le 2qs. \tag{5}
$$

## 4. Active and inactive forecasts

Take forecasts $0,a$ with active probability $p=q/a$, where $q\le a<1$, so $e=p h(a)$. Share the unordered type. On the mixed type mark the **inactive** position, and share the orbit of the marks at every subsequent step. This is exactly the same marking process as in §3. Now any selection **meeting** the marks has $T=0$ surely. On two active forecasts the score is at most one. On two inactive forecasts it is at most zero. This gives
$$
 \gamma h(a)\le p+2(1-p)(1-s)
       =2-p-2(1-p)s. \tag{6}
$$
If the two initial bits in every experiment are independent given their histories, the initial active-active score is at most $h(a^2)$, so we can subtract $pW(1-h(a^2))$ on the right. For the general case (6) already yields the first claimed obstruction.

## 5. The cost of disclosing a fair bit

To use the improvement to (6), we show $\gamma\le4qW$. Return to §3 with an independent uniform tag from $1,\ldots,N$ on each initial history. Keep the same construction except on $\{1/2,1\}$. There $T$ is the fair bit. At the first resampling only, add to the record a variable $C$ equal to the fair position's tag when $T=1$ and a fixed symbol otherwise. It is invariant under swaps. In this class $C$ is a function of $F,T$.

Adding $C$ to (2) adds $H(C\mid T,M,Z)$ to its right side, since each copy with $T$ determines $C$. Conditional on $T$ the copies share $C$, so
$$
 \operatorname{TC}(F^m\mid Z,T)
 =(m-1)H(C\mid Z,T)+\operatorname{TC}(F^m\mid Z,T,C).
$$
The same expansion as for (3) now bounds the score on this class by
$$
 2-\frac{\operatorname{TC}(F^m\mid Z,T,C)}{m-1}. \tag{7}
$$
If the subtracted term is bounded as $N$ grows, the two first tags agree with probability $o(1)$ given $T=0$. In fact under the conditional product law that probability is $1/N$, so if the actual probability is $b$ the conditional total correlation is at least $b\log_2 N-1$ on $T=0$. When $T=1$ agreement is certain. The new history therefore recovers the bit with error $o(1)$ and conditional entropy $o(1)$. It then recovers all current **leaf bits** to the same accuracy since every first repeat has that same fair bit. The old signal symbols need not be recovered.

Use ordinary records as in (2) thereafter. The conditional entropy of the leaf bits given the histories grows by at most the branching factor at each step, by subadditivity and the posterior marginals. Thus by (3) the later scores on the class are at most $o(1)$. If the subtracted term in (7) is larger than $1/w_0$, its weighted cost already covers all later scores. This proves a total bound $2w_0+o(1)$ on this class in each experiment. The bound is immediate at depth zero.

Send $N$ to infinity, then $\delta$ to zero as in §3. We obtain
$$
 \gamma\le 4qW. \tag{8}
$$
The tags describe information in the local histories. They do not assert that a union of actual sets can disclose these data.

## 6. Scope of the argument

* **Free rounds.** One can allow zero weights at nonterminal rounds if at each such round the signal alphabet is bounded independently of the number $N$ of history tags, for fixed $\delta$. Use independent posterior copies there. At the first free round in the good part of $B$, disclose whether there is a fair position. If there is one, disclose its bit $V$ and, only when $V=1$, its tag. Then the next history recovers all the leaf bits with vanishing conditional entropy in this class, in the mass-weighted sense. Indeed with $V=0$ the mass of false agreements of the first two tags is at most
  $$
  \sum_b\max_u\Pr(\text{good in }B,\ \text{one fair position with tag }u,\ V=0,\ M=b)
   \le |\mathcal M|\,n_j\delta/N,
  $$
  where $n_j$ is the number of leaves at that step. This uses independent repetitions given the record and the marginal probability $\delta/N$ at each leaf. The no-fair case is deterministic. Keep this class separate from earlier bad trees and apply (3) to all its descendants. The same tag estimate for $\{1/2,1\}$ applies in §5 if $w_0=0$. All other uses of positive weights are covered by (4) before the first free round. For (5) take the same tagged input, using ordinary records on $\{1/2,1\}$.
* **Coupled repeats.** The same bounds hold at positive prices if a local test uses dependent posterior copies with the prescribed conditional marginals and subtracts their conditional total correlation for $(F,S)$ given the record divided by $m-1$ in (1). Require invariance under separate $K_j$ actions in each copy and the permutations used by the next group. Then (2) still holds by cancellation of the charge, and the uniform choices of markings within the shared orbit are still independent. No independence of tags was used in (7). This extension concerns the specified local charge.
* **What is missing.** A proof can exploit relations between coordinates, restrictions on what the union can reveal about the histories, or a forced joint forecast law stronger than the comparison with independence. The marking test does not cover those possibilities. It also does not constrain a proof that changes its output weights across coordinates and supplies a valid global entropy bound for those changes.

## 7. Thresholds

Set $B=0$ in general and $B=1-h(a^2)$ under conditional independence of the first bits. Combining (5), (6) with its stated improvement, and (8) gives
$$
 \gamma\le\frac{q(2-q/a)}{1+d_a q},\qquad
 d_a=h(a)-1/a+B/(4a).
 \tag{9}
$$
The denominator is positive on $0<q\le a$. The [rational check](check.py) verifies $d_a<0$, $1+2a d_a>0$ and that (9) is strictly below one at $q_*$ in each row.

| First bits | $a$ | $q_*$ | Frequency below |
| --- | ---: | ---: | ---: |
| Arbitrary coupling | 0.65858 | 0.588922 | 0.411078 |
| Conditionally independent | 0.616 | 0.596009 | 0.403991 |

The right side of (9) increases up to $a$, so $\gamma\ge1$ requires $q>q_*$. On $[q_*,a]$, multiplying by $1-q$ gives a decreasing function since both $q(1-q)$ and $(2-q/a)/(1+d_a q)$ decrease. For $q\ge a$, constant forecasts $q$ and ordinary records give $\gamma h(q)\le1$. Concavity gives $(1-q)/h(q)\le(1-a)/h(a)<1-q_*$. This finishes the comparison after dilution.

Run the checker with Python 3. It uses rational bounds on logarithms and separately enumerates the mixed marking process for the binary cross-union up to eight rounds. In that design $s_j=(1+2^{-j})/2$ since a mixed pair stays mixed with probability $1/2$ and otherwise becomes all marked or all unmarked with equal probability. The proof of (9) needs no enumeration.
