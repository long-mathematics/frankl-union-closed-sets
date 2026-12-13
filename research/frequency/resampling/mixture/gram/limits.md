# What can a comparison at one coordinate prove?

[Gram certificate](README.md) · [Two-experiment proof](../proof.md) · [Alignment](../../alignment.md) · [Rational checks](limits.py) · [Results](limits.txt)

**Research draft, 12 December 2026.** The obstruction below concerns a local entropy inequality. It bounds the frequency guarantee obtainable by that inequality and the usual dilution step. It gives **no upper bound on the frequency in a union-closed family**. The local laws need not arise simultaneously from any set family.

[Mira's local obstruction](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/manuscripts/local-resampling-limit.md) gives a sharper test for the independent first pair. Here we let the first pair use any coupling of its two current bits with the prescribed forecasts. We also allow several experiments, arbitrary finite signals and any number of posterior repetitions. The limitation comes from allowing the two **forecasts** of the first pair to be independent at the coordinate being tested. Every positive semidefinite lower comparison with independence allows this case, with equality, regardless of rank.

The [whole-row comparison](../../whole-row/) uses a different first-pair law that charges for the dependence of an entire mask on earlier bits. It obtains growth at $0.425$ under a bound on this information.

## 1. Statements

Use bits for entropy throughout this note. In an experiment the coefficient of the first union is $\kappa$ and the total weight of the other unions is one. The test is specified in §2. Its common record can reveal the unordered forecast pair. For any nonnegative mixture of the indicated experiments the following are strict upper bounds on the resulting frequency threshold.

| Experiments | Restriction on $\kappa$ | Active forecast $a$ | Threshold below |
| --- | ---: | ---: | ---: |
| Fixed mixture of the [Gram proof](README.md), even allowing any second current-bit coupling | $0.764,0.85$ | 0.627 | **0.40244** |
| Uniform arm choices, nonnegative posterior count covariance | $\ge3/4$ | 0.672 | **0.40606** |
| Same | $\ge1/8$ | 0.640 | **0.42465** |
| Arbitrarily weighted arm choices, exchangeable coupled repetitions | $\ge3/4$ | 0.656 | **0.41277** |
| Same | $\ge2/5$ | 0.636 | **0.42481** |

Each row is a separate bound. The last two rows charge the exact conditional dependence cost. In particular, allowing unequal weights and coordinating the posterior draws still leaves a gap to $0.425$ in this test. The first row assumes the existing two-pair, uniform-arm form. A separate calculation in §6 quantifies the correlation needed to exclude the obstruction by changing the joint forecast law.

## 2. A local law with a common forecast type

Let $0<q\le a<1$. Each forecast takes values $a$ (active) and $0$ (inactive), with active probability $p=q/a$. First let the two forecasts be independent. The mean conditional entropy of a row is $e=p h(a)$, where $h$ denotes binary entropy. More generally write $r$ for the probability that both are active, so the mixed type has probability $2(p-r)$. Take the two orders of the mixed type equally often.

Denote the unordered pair of forecasts by $Z$ and its order by $O$, constant if they coincide. Given $(Z,O)$ let $S$ be a label specifying two omission bits with their prescribed marginals. Write $T$ for the event that both bits are one. A signal $M$ on $D$ symbols may depend on $Z,O,S$. Put $P=(O,S)$.

Include $Z$ in the common record along with $T,M$. Take $m\ge2$ repetitions $P_j=(O_j,S_j)$ with the prescribed posterior marginal given $(Z,T,M)$. They can always be independent conditional on the record. For the more general test let the joint law be exchangeable conditional on the record. Put
$$
 F=(Z,O_1,\ldots,O_m),\quad
 C=mH(P\mid Z,T,M)-H(P_1,\ldots,P_m\mid Z,T,M).
$$
Thus $F$ gives precisely the ordered forecasts and $C$ is the conditional total correlation. We take the one-coordinate information in the histories to be these ordered forecasts. In a proof based only on the local conditions, the rest of the common record is free to disclose the unordered type. That freedom is important. No claim is made that an actual union always reveals it.

For $L$ take any fixed convex average of the entropies conditional on $F$ of union bits using at least two distinct arms among the $2m$ arms. An output taking both arms in one repetition is the first union bit, since the repetitions share $T$. Otherwise each chosen repetition contributes exactly one arm. Uniform arm choices mean equal weights over all orientations for every chosen subset of repetitions. Use the local first-union score
$$
 R=\frac{mH(S,M\mid Z,O)-H(S_1,\ldots,S_m,M\mid F)-C}{m-1}-\log_2 D . \tag{1}
$$
The normalization follows by expanding the joint entropy of $m$ posterior draws. In the full construction the common union and signal are determined by each pair with the signal appended. Their entropy is therefore subtracted $m-1$ times. For $m=2$ and independent repetitions (1) is exactly the $R$ of [§2 of the mixture proof](../proof.md#2-entropy-estimates-and-their-transfer), in bits. For a coupled pair $C$ is the conditional mutual information. We study the stated local score with this charge. Any larger charge further decreases it.

There is an exact cancellation. With $O^m=(O_1,\ldots,O_m)$,
$$
 R=H(T,M\mid Z)-\log_2 D
       -\frac{mH(O\mid Z)-H(O^m\mid Z)}{m-1}. \tag{2}
$$
Indeed
$$
 H(P_1,\ldots,P_m,M\mid Z)
 =m H(P,M\mid Z)-(m-1)H(T,M\mid Z)-C .
$$
Subtract $H(O^m\mid Z)$ and substitute in (1). All these identities also hold at each fixed $Z$. In particular the first two terms in (2) sum to at most $H(T\mid Z)$.

For two draws the same obstruction applies to a local lower bound required to work for all admissible posteriors after charging the expected logarithm of an [alignment kernel](../../alignment.md#1-a-coupling-with-an-additive-bound-on-mutual-information). On each conditional support given $Z,T,M$ choose the symmetric matrix scaling from that lemma. The charge is at least the mutual information there. The resulting coupling matrix is positive semidefinite, so it also satisfies the count covariance assumption below. This argument uses the lemma's positivity and positive semidefinite hypotheses on the restricted kernels.

## 3. Uniform arm choices

Let $k>0$ be the common lower bound on $\kappa$. In this section assume that on the both-active type with $T=0$, the numbers of omissions in two distinct repetitions have nonnegative covariance given the record. Conditional independence suffices, as does a positive semidefinite posterior coupling matrix.

On the inactive type $L=0$ and $R\le0$. On the mixed type $R\le0$. In any selection of $j$ distinct repetitions with one arm per repetition, at most one of the $2^j$ orientations can omit the point given the ordered forecasts. Thus the contribution to $L$ on this type is at most $2^{-j}$. A selection including both arms in one repetition contributes zero.

On the both-active type put $g=\Pr(T=1\mid Z)$, so $R\le h(g)$. For a cross-union of two repetitions, the mean of its four omission probabilities over orientations is at least
$$
 f(g)=g+\frac{(a-g)^2}{1-g}.
$$
In fact on $T=0$ the conditional mean number of omissions, averaged over signals, is $2(a-g)/(1-g)$. The count covariance bound followed by Jensen bounds the expected product of two counts below by the square of this mean. Divide by four and add the common omission contribution. Concavity of $h$ now bounds this part of $L$ by $h(\max\{1/2,f(g)\})$.

Here is a convenient rational estimate uniform in the current-bit coupling. Put
$$
 t=19/40,\quad u=f'(t)=\frac{(1-a)^2}{(1-t)^2},\quad
 b=f(t)+u(1/2-t)-1/2,\quad
 \delta=\frac{2 b^2 k}{0.694(k+u^2)} .
$$
For our choices $b>0$. Convexity of $f$ gives $f(g)-1/2\ge b+u(g-1/2)$. The bound $1-h(x)\ge2(x-1/2)^2/\ln2$ follows by twice differentiating. With $z=g-1/2$, minimize $(b+uz)_+^2+kz^2$ to get $b^2k/(k+u^2)$. Since $\ln2<0.694$, the both-active contribution to $L+\kappa R$ for this selection is at most $1+\kappa-\delta$.

Write $w=r/p$ and $c=1/(2(1+k))$. Combining the types gives
$$
 \frac{L+\kappa R}{(1+\kappa)p}
 \le F(w):=\max\left\{w,\ c+(1-c-\delta/(1+k))w,\ c/2+(1-c/2)w\right\}. \tag{3}
$$
For a two-repetition cross-union the bound before maximizing over $\kappa$ is $w+((1-w)/2-\delta w)/(1+\kappa)$. The maximum is bounded by the first two lines in (3). For three or more use $L\le1$ on the both-active type and $L\le1/8$ on the mixed type, giving the last line. Taking both arms in one repetition gives at most $w$. This proves (3) also for convex averages.

## 4. Unequal weights and dependent posterior draws

We drop the count covariance hypothesis. On the mixed type code the active position in each repetition by $O_i\in\{-1,1\}$. The marginals are uniform. By exchangeability write $s=\mathbb E[O_iO_j\mid Z]$ for distinct repetitions. The probability of matching any two specified active positions is at most $(1+|s|)/4$. For any fixed cross-union, even one with more than two arms, this bounds the chance that its conditional entropy given the forecasts can be nonzero. It bounds $L$ on this type with arbitrary fixed weights.

By the chain rule and exchangeability, at this type
$$
 \frac{m H(O\mid Z)-H(O^m\mid Z)}{m-1}
 \ge I(O_1;O_2\mid Z)
 =1-h((1+s)/2)\ge\frac{s^2}{2\ln2}.
$$
Thus (2) bounds the mixed-type score $L+\kappa R$ by
$$
 (1+|s|)/4-\kappa s^2/(2\ln2)\le 1/4+\ln2/(32\kappa).
$$
Use the trivial $1+\kappa$ on the both-active type. In place of (3) we obtain
$$
 F(w)=c+(1-c)w,\qquad c=\frac{1/2+0.694/(16k)}{1+k}. \tag{4}
$$
The weights may vary between experiments. We require that they are chosen before the orientations are sampled.

## 5. From a local obstruction to a ceiling after dilution

Return to independent forecasts, so $w=p=q/a$. Bounds (3) and (4) are on each score normalized by $(1+\kappa)p$. They survive every nonnegative combination upon dividing by the corresponding sum of coefficients times $p$.

For the fixed mixture use a tighter line. On the both-active type the first experiment has $g=a^2$, so its $R$ is at most $h(a^2)$. With $s_0=11/500$, $D_*=1+\kappa_0+s_0(1+\kappa_1)$ and $c=(1+s_0)/(2D_*)$, the uniform mixed-type bound $1/4$ gives
$$
 F(w)=c+\left(\frac{1+\kappa_0h(a^2)+s_0(1+\kappa_1)}{D_*}-c\right)w . \tag{5}
$$
This estimate does not require the second experiment to use a particular coupling of the two current bits.

Suppose the desired local comparison requires normalized entropy gain $\gamma\ge1$, that is, the sum of scores must be at least $\gamma e$ times the sum of the coefficients. Its frequency threshold after dilution is $(1-q)\gamma$. For every row of the table let $q_0$ equal one minus the displayed frequency ceiling. The [fraction calculation](limits.py) verifies
$$
 F(q_0/a)<h(a),\qquad 1-a<(1-q_0)h(a).
$$
The tests use the first 24 terms of the positive series for $2\operatorname{atanh}((1-x)/(1+x))=-\ln x$ and a geometric upper bound on the remainder.

* For $q\le q_0$ even $\gamma=1$ fails since $F$ is nondecreasing and $\gamma\le F(q/a)/h(a)$.
* For $q_0<q\le a$, the product $(1-q)F(q/a)$ is nonincreasing. This holds for each affine line in the maximum because its slope and intercept are nonnegative and $q_0>1/2$. Hence $(1-q)\gamma<1-q_0$.
* For $a<q<1$ use the constant forecast $q$. Every normalized score is at most one bit, giving $(1-q)\gamma\le(1-q)/h(q)$. This ratio decreases since $h(q)+(1-q)h'(q)=-\log_2 q>0$. The second checked inequality suffices.

This proves all five ceilings, including when the gain and the omission parameter are optimized together.

## 6. A numerical requirement on the first pair

For $q=0.575$, $a=0.64$, the [same check](limits.txt) gives $F(0.5902/a)<h(a)$ in (3) at $k=3/4$. Even if forecast independence is removed, a mixture passing this test must have **at least one** experiment with $r/p>0.5902/a$. The correlation of its two active indicators must exceed
$$
 \frac{0.5902-q}{a-q}=\frac{76}{325}>0.2338 .
$$

The [controlled bit coupling](../proof.md#1-coupling-the-first-pair) with every rate $\rho\le0.22$ cannot produce that correlation. For completeness, the correlation of any two functions of the respective histories is bounded in absolute value by the maximum rate $\rho_*$, whenever the variances are positive. Induct on the history length. Decompose the two extended functions as $u+(B-x)v$ and $u'+(B'-y)v'$ as in the coupling proof. The first covariance is controlled by induction. For the increment, with amplitude $A(x)=\min(x(1-d),d(1-x))$,
$$
 \frac{A(x)^2}{d(1-d)}\le x(1-x).
$$
Cauchy–Schwarz bounds the absolute covariance of the increments by $\rho_*$ times the product of their standard deviations. The cross terms vanish by conditional centering. A second Cauchy–Schwarz and the variance decomposition finish the induction. The empty history starts with zero covariance.

This calculation isolates a choice for further work. A stronger coupling must force useful dependence where it is needed, or one must account for information across coordinates that the local test discards. Allowing more features in a comparison with independent forecasts leaves the witness admissible.
