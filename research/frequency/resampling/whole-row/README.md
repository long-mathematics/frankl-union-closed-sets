# A whole-row Gram comparison for unions

[Exact checks](check.py) · [Output](checked.txt) · [Local entropy limits](../mixture/gram/limits.md) · [Ongoing research](../../../ongoing.md)

**Research draft, 12 December 2026.** Here is a sufficient condition for entropy growth that works at point frequency $0.425$ and up to any frequency strictly below half. The condition is quantitative and concerns the entire row distribution. We do not know how to establish it for all possible counterexamples.

All logarithms are base two. Let $\mu$ be the law of a set $X$ on $n$ points. Represent a set by its **omissions**, so union is bitwise AND. Write $q_i$ for the probability of omitting point $i$, $h$ for binary entropy and $D$ for relative entropy.

Choose a nonempty set $S$ of points with $q_i>1/2$. Define a channel $W$ that retains each omission independently with probability
$$
 \rho_i=\frac1{2q_i}\quad(i\in S),\qquad \rho_i=1\quad(i\notin S).
$$
It cannot create omissions. A reference distribution $Q=\omega W$ is obtained by choosing an arbitrary random omission mask with law $\omega$ and applying this channel. The mask may have arbitrary internal dependence. Set
$$
 R_S=\sum_{i\in S}(1-h(q_i)),\qquad \delta=D(\mu\Vert Q).
$$

**Theorem.** For every such reference with $\delta<\infty$ there is a symmetric coupling of two rows $A,B$ of law $\mu$ such that the joint probability matrix is positive semidefinite and
$$
 \boxed{H(A\cup B)-H(X)\ \ge\ R_S-\delta.} \tag{1}
$$
The coupling agrees on every point outside $S$. A further nonnegative term is given in §2. If $X$ is uniform on a union-closed family, then for **every** such $S,\omega$ one must have $\delta\ge R_S$.

For $q_i=23/40$ on $S$ the channel retains omissions with probability $20/23$. The gain before paying for the reference exceeds **0.016291 bits per point**. Section 4 exhibits a uniform law with every point frequency exactly $17/40$ for which the total certified gain exceeds **4.848632 bits**. This law is a test of the coupling and fails union closure.

The [normalized channel test](closure.md) strengthens (4) below, gives a sharp criterion for detecting failure of union closure, and exhibits an obstruction to certifying growth via (1) on all coordinate subsets of a cyclic law.

## 1. Scaling a reference coupling

Let $P$ be a symmetric positive semidefinite joint probability matrix with marginal $Q$. For any $\mu$ supported on the support of $Q$ there is a symmetric scaling $V$ of $P$ with both marginals $\mu$ such that
$$
 D(V\Vert P)\le2D(\mu\Vert Q). \tag{2}
$$
Here is a direct proof that allows zero entries. Restrict the optimization to $I=\operatorname{supp}\mu$. Each $P_{xx}$ there is positive since a zero diagonal in a positive semidefinite matrix forces a zero row. For $x\in I$ choose positive factors $a_x$ by minimizing
$$
 \tfrac12 a^\top P a-\sum_{x\in I}\mu_x\ln a_x
$$
with $a_x=0$ off $I$. The positive diagonal and nonnegative entries force growth at infinity, and the logarithms force growth at the finite boundary. Differentiating at a minimizer yields $V_{xy}=a_xP_{xy}a_y$ with row sums $\mu_x$. It is still positive semidefinite. Since $\mathbf1^\top P\mathbf1=1$ and $a^\top Pa=1$, Cauchy–Schwarz gives $\sum Q_xa_x\le1$. Jensen now gives
$$
 \tfrac12D(V\Vert P)-D(\mu\Vert Q)
 =\sum_{x\in I}\mu_x\log\frac{a_xQ_x}{\mu_x}\le0 .
$$
The use of $\ln$ in the minimizing function just fixes its derivative. The entropy calculation is in bits. Compare the [posterior scaling argument](../alignment.md#1-a-coupling-with-an-additive-bound-on-mutual-information). This time we scale the first pair, before forming any union.

For our application use the Gram matrix
$$
 P_{xy}=\sum_z\omega_z W(x\mid z)W(y\mid z).
$$
In the reference pair, the distribution of the union given the first row $x$ is exactly $W(\cdot\mid x)$. Indeed, each omission surviving in $x$ was present in $z$, so its retention in the other draw is a fresh coin. Its law is independent of which compatible mask was used. This property holds also if $W$ intersects the mask with an independent random set whose bits may be dependent, provided each of the two draws uses its own independent copy of that random set.

Scale $P$ by (2) and use $V$ as the law of $A,B$. Put $U=A\cup B$ and let $\Gamma$ be the law of $(A,U)$. Write $\sigma\ltimes W$ for the joint law with first marginal $\sigma$ and conditional kernel $W$. Mapping the pair to the first row and the union gives
$$
 \underbrace{D(\mu\Vert Q)}_{\delta}
 +\underbrace{D(\Gamma\Vert\mu\ltimes W)}_{d}
 =D(\Gamma\Vert Q\ltimes W)\le D(V\Vert P)\le2\delta .
$$
Consequently **$d\le\delta$**. One copy of the input divergence is credited back because we retain the first row in this comparison. This step alone applies to arbitrary random-set intersections as just described.

## 2. Entropy recovery and a restriction on actual families

Take $\pi$ equal to the product of the prescribed omission marginals on $S$ and the actual joint marginal on its complement, independently. The output $\pi W$ is uniform on $S$ and preserves the complementary law. Denote by $R_u$ the law of the first row given the output $u$ under $\pi\ltimes W$. It is explicit in ordinary set notation. Keep the part of $u$ outside $S$. For $i\in u\cap S$ retain $i$ in the first row independently with probability $2(1-q_i)$. All other points of $S$ are absent from the first row.

Let $\eta$ be the distribution of $U$ and $J=\mathbb E_\eta D(\Gamma_{A\mid U}\Vert R_U)$. Two expansions of the same divergence give
$$
 D(\mu\Vert\pi)+d=D(\Gamma\Vert\pi\ltimes W)=D(\eta\Vert\pi W)+J .
$$
The two marginal divergences are respectively
$$
 \sum_{i\in S}h(q_i)+H(X_{S^c})-H(X),\qquad
 |S|+H(X_{S^c})-H(U).
$$
Thus in fact
$$
 H(U)-H(X)=R_S-d+J\ge R_S-\delta+J .\tag{3}
$$
This proves (1). The argument retains exact whole-row marginals even for inputs with many zero probabilities.

If $\mu$ is uniform on a union-closed family $\mathcal F$ of size $N$, then $H(X)-H(U)=D(\eta\Vert\mu)$ and $J\ge\mathbb E_\eta[-\log R_U(\mathcal F)]$ by restriction to the support. Hence
$$
 \boxed{\displaystyle
 \delta\ \ge\ R_S-\log\left(\frac1N\sum_{u\in\mathcal F}R_u(\mathcal F)\right) .} \tag{4}
$$
Indeed $D(\eta\Vert\mu)+\mathbb E_\eta[-\log R_U(\mathcal F)]$ is at least the negative logarithm on the right by normalizing the weights $\mu_uR_u(\mathcal F)$. One can check (4) without finding the scaling. A missing smaller row is charged whenever its conditional probability is positive.

There is also a simple way to optimize the left side. Minimizing $\delta$ over $\omega$ is a convex problem. A candidate with $Q>0$ on the support of $\mu$ is optimal precisely when
$$
 \sum_{x:\mu_x>0}\frac{\mu_x W(x\mid z)}{Q_x}\le1
 \quad\text{for every mask }z .
$$
These are the directional derivative conditions toward the vertices. For proving growth, any single feasible reference suffices.

## 3. What if the mask depends on earlier bits?

Let $S$ be the full ground. Generate a binary signal $Z_i$ from the past $Z_{<i},X_{<i}$, then emit the omission bit $X_i$ with a prescribed kernel $K_i(\cdot\mid Z_i)$, independently of that past given the signal. Suppose the two possible probabilities of omission are $0$ and $a_i\le\rho_i$. This gives a useful bound even when the sequence $Z$ feeds back information from the input.

Draw instead the entire sequence $Z$ from its original marginal law and then use fresh independent emissions with the same kernels. The resulting row law $Q$ is of the required form. On active sites first retain each permission to omit with probability $a_i/\rho_i$, then use $W$. By the chain rule for the original interleaved process versus this alternative law,
$$
 D(\mu\Vert Q)
 \le D\left(\mathcal L(Z,X)\ \middle\Vert\
                 \mathcal L(Z)\prod_i K_i(\cdot\mid Z_i)\right)
 =\sum_i I(Z_i;X_{<i}\mid Z_{<i}). \tag{5}
$$
The emission terms cancel. Each remaining term compares the signal predicted with and without the past row. In particular a mask sampled in advance with fresh emission coins has zero cost. If every signal is determined by the past, the sum in (5) is $H(Z)$.

At the difficult two forecasts $0,0.64$ with mean $0.575$, take $Z_i$ to indicate the active forecast. Then $a_i=0.64<20/23$. For rows generated as above, (1) gives strict entropy growth whenever the information sum in (5) is below $0.016291n$ bits. A deterministic forecast indicator at every step need not be possible, for instance at the first step with no past. The same argument allows a constant active signal with emission probability $0.575$ at such steps. More generally one may use any finite signals with all emission probabilities at most $\rho_i$.

This is a sufficient condition on a joint process. The [local obstruction](../mixture/gram/limits.md) leaves the joint process unspecified and allows the common record to reveal the forecast type freely. The scaling above uses an entire mask and generally changes the conditional first-pair law at a given history. It is outside that local comparison. We have no universal upper bound of the needed size on (5) or on the optimized divergence in (4).

## 4. A uniform example at 0.425 with overlapping descriptions

Divide 640 positions into 128 blocks of five. Take the uniform row among all sets of size 272 that contain **at least 13 full blocks**. Every point has frequency $272/640=0.425$ by transitivity. The union of different rows has larger size and is outside this family. We use it only to test entropy expansion.

As a reference choose 13 blocks uniformly and force them present, leaving 575 available positions. On those positions omit independently with probability $16/25=368/575$. This is a valid reference by §3. For a row with exactly $j$ full blocks, the reference assigns mass
$$
 Q_x=\frac{\binom j{13}}{\binom{128}{13}}
       (16/25)^{368}(9/25)^{207}.
$$
If $N_j$ counts such rows in the input family, then
$$
 N_j=\binom{128}j [t^{368}]\big((1+t)^5-1\big)^{128-j},\qquad
 N=\sum_{j\ge13}N_j .
$$
Counting the same row under every valid choice of forced blocks contributes a favorable term to the divergence,
$$
 \delta=575h(16/25)+\log\binom{128}{13}
        -\log N-\sum_{j\ge13}\frac{N_j}{N}\log\binom j{13}.
$$
The [rational check](checked.txt) gives $\log N>593.819973$, $\delta<5.5781$ and $R_S>10.426711$. Retaining the unrounded intervals gives
$$
 H(U)-H(X)>4.848632,\qquad H(U)>598.668606 .
$$
The last sum in the formula for $\delta$ recovers more than $0.199643$ bits. A lower bound that keeps only the conditional entropy of the union given the 13 designated blocks can never exceed 575 bits. Here the unconditional output comparison captures part of the information in the block choices. See also the [shared-label identity](../../../../tensor/tensor_capacity/tensor_capacity_note.md) and the [latent pool construction](../../../../above-two-fifths/kernel_strengthening/latent_pool_coupling.md).

## Verification

Run from this directory with Python 3.10 or newer

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The [checker](check.py) enumerates all nonempty supports of a uniform latent mask on two coordinates and all diagonal factors in $\{0,1,2\}$ producing positive total mass. It checks the conditional channel and the two divergence inequalities by integer powers on 1,138 scalings. For the 640-point example it counts the rows by polynomial multiplication and inclusion-exclusion, then checks the number of descriptions by double counting. It bounds logarithms by range reduction to $[1,2)$ and 13 terms of the positive series for $2\operatorname{atanh}((x-1)/(x+1))$, with a geometric bound on the tail. The finite tests check the calculations. The general argument still needs independent review.
