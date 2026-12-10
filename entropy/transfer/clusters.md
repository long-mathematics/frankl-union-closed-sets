# Cartesian powers and the probability of a small change on taking a union

Here we give a further consequence of (T'). The first part gives a general formula for diluting a law on a Cartesian power. The main point of the argument is the larger asymptotic correction from counting clusters of sets that agree on almost all of the weight. We retain the external assumptions of the preceding transfer proof.

## Tensorization with the empty set

Write $b=900$ and keep $P,A,\lambda$ from (T'). Let $`e_*`$ be the smaller root of
```math
(A+b)e-b-\lambda e^2=0,\qquad
 p_*=P/(1-e_*)=0.38509156313119169901\ldots .
```
Throughout this section $`p_*`$ denotes this constant. For a random set $X$ supported on a finite union-closed $\mathcal G$ containing the empty set, let $p$ be its maximum marginal. Write $U$ for the uniform law, $J=\ln |\mathcal G|$, and $Z=X\cup X'$ for an independent copy $X'$. When $p\ge P$ write $a=P/p$, $e=1-a$. Then
```math
\begin{aligned}
 \lambda a^2 D(Z\Vert U)&\le C(p)J+K(p)D(X\Vert U),\\[0pt]
 C(p)&=(A+b)e-b-\lambda e^2,\\[0pt]
 K(p)&=(A+b)a-2\lambda ae.
\end{aligned} \tag{1}
```
Here and below, divergence applied to a random variable means divergence of its law.

Indeed on $j$ disjoint copies of the ground set take the product law of $X$ with probability $a$ and the all-empty tuple otherwise. Each marginal is at most $P$. The entropy of this mixture is at least $aj\mathcal H(X)$. Its independent union is a mixture of products of $Z$, products of $X$, and the empty tuple with respective weights $a^2,2ae,e^2$. Its entropy is at most the weighted sum of the three entropies plus $\ln 3$, the cost of revealing the component. Apply (T') on $\mathcal G^j$, divide by $j$, and let $j$ tend to infinity. This gives (1). The single random choice governing the whole tuple makes the entropy cost per copy vanish.

For $X$ uniform, (T') itself rules out $p\le P$ when $J>0$. On $`P\lt p\le p_*`$ the right side of (1) is nonpositive, and the left side is positive because $`2p-p^2>p`$. Adjoin the empty set first if necessary, which only reduces the uniform frequencies. This proves **the maximum frequency fraction is strictly greater than $`p_*`$ for every finite union-closed family with nonempty union**.

## A six-cluster estimate

Consider any sequence of random subsets $X$, with a probability vector $w$ on their respective ground sets. Write $S(B)=\sum_{i\in B}w_i$ and $d_w(B,B')=S(B\mathbin{\triangle} B')$. Assume that each positive-weight coordinate has the same marginal $p$, that $p\to p_*$, and that $S(X)-p\to0$ in probability. If $X'$ is an independent copy, then for any $r\to0$ with $r>0$,
```math
\limsup\Pr(d_w(X,X')\le r)\le .237117 . \tag{2}
```

Restrict to rows with $|S-p|\le o(1)$, choosing the tolerance slowly enough to discard $o(1)$ probability. Keep their original masses. Repeatedly choose a remaining center whose closed ball of radius $r$ has largest remaining mass. For $k=1,\ldots,\lfloor r^{-1/2}\rfloor$ the disjoint rings of distances in $(kr,(k+1)r]$ have total mass at most one. Choose one with mass $o(1)$, retain its inner closed ball as a cluster, and discard the ring. Remove both from further consideration. Stop after six clusters or when no mass remains.

Each cluster has diameter $o(1)$, and its distance from later rows exceeds $r$. Sort the six cluster masses in decreasing order, padding by zeros, and take a subsequence on which they converge to $x_1,\ldots,x_6$. Every final remaining ball of radius $r$ has mass at most the smallest cluster mass, by the six maximizing choices. Hence the probability in (2) is bounded in the limit by
```math
F(x)=\sum_{i=1}^6 x_i^2+x_6\left(1-\sum_{i=1}^6 x_i\right).
```

The incidence patterns of the centers give the following linear constraints,
```math
\begin{array}{rlrl}
 x_1&\le p_*, &x_1+x_2&\le 1-p_*,\\[0pt]
 x_2+x_3&\le p_*, &x_1+x_3+x_4&\le 1-p_*,\\[0pt]
 x_4+x_5+x_6&\le p_*, &x_2+x_3+x_4+x_5&\le 1-p_*,\\[0pt]
 &&x_3+x_4+x_5+x_6&\le 1-p_*.
\end{array} \tag{3}
```
To justify using centers, sample a coordinate with law $w$. The expected mass of rows in clusters disagreeing with their center at that coordinate is $o(1)$. Thus any pattern event of probability bounded below contains a positive-weight coordinate with disagreement mass $o(1)$. The masses of clusters whose centers contain it sum to at most $p+o(1)$ and those omitting it to at most $1-p+o(1)$. If needed, use repeated centers of zero cluster mass.

Among the first $j$ centers, membership of the sampled coordinate has expected count $`jp_*+o(1)`$. For $`j=1,3,6`$ the count is at least $`1,2,3`$ respectively with probability bounded below. For $`j=2,5,6`$ it is at most $`0,1,2`$ respectively with probability bounded below. Taking the lightest possible clusters gives six of the inequalities. For the remaining one, the expected count in centers $`2,3,4`$ is $`3p_*+o(1)<2(1-p_*)`$. Thus with probability bounded below the coordinate is absent from center 1 and at most one of the other three contains it. This proves (3).

Apply the original incidence constraints to the first six centers. Two further constraints are disjunctions. Give the six membership bits weights $(3,2,1,1,1,0)$. Their expected weighted sum is $`8p_*+o(1)>3`$, so with probability bounded below the sum reaches four. A coordinate in this event gives
```math
x_1+x_5\le p_*\quad\text{or}\quad x_2+x_4+x_5\le p_*.
```
Indeed a hit on the first center needs one more among the next four, and without it a hit on the second and two more among the next three are needed. Similarly the weights $`(5,3,2,1,1,1)`$ have expected sum $`13p_*+o(1)>5`$. Reaching six gives
```math
x_1+x_6\le p_*\quad\text{or}\quad x_2+x_3+x_6\le p_*\quad\text{or}\quad x_2+x_4+x_5+x_6\le p_* .
```

Since the first alternative involving $x_1+x_5$ implies the one involving $x_1+x_6$, four branches suffice. The exact arithmetic in **verify_clusters.py** gives $F\le355675381067/1500000000000<.237117$ even with $`p_*`$ rounded up to $`.385092`$ and $`1-p_*`$ up to $.614909$ on the right. The other constraints are $x_1\ge\cdots\ge x_6\ge0$ and $\sum x_i\le1$. To see that the verification suffices, on a face of dimension at least two there is a nonzero tangent direction with sixth component zero. Along that direction $F$ is strictly convex, so its maximum cannot be in the relative interior. Intersect every five independent facet hyperplanes with the polytope. The resulting segments include every edge and all vertices. Check both endpoints and any interior maximum of the restricted quadratic. This proves (2).

## The logarithmic correction

For either the full family or the residual family $E$ of a counterexample as in the transfer argument, write $N=|E|$, $H=\ln N$ and $M$ for the largest uniform frequency fraction in $E$. In the full-family case no counterexample assumption is needed. For every sequence with $H\to\infty$ we obtain
```math
\liminf \frac{H}{\ln H}(M-p_*)>.23888 . \tag{4}
```
Consequently, for any sequence of separating counterexamples with $`n\to\infty`$, putting $`H=\ln(m-n-1)`$,
```math
\liminf \frac{H}{\ln H}
 \left(\frac{m-1}{n}-1-\frac{1}{1-2p_*}\right)>9.0458 . \tag{5}
```
Unlike the explicit $.075$ estimate in the transfer argument, (4) does not give an effective starting size.

**Proof.** It suffices to consider a subsequence with $`M\le p_*+O(\ell/H)`$, where $`\ell=\ln H`$. Put $`\mathcal G=\mathcal F\cup\{\varnothing\}`$, so $`J=H+O(1)`$, since $`N\ge(m-1)/2`$ in the residual case. Use the minimizing exponential tilt on $`E`$ from the transfer argument with $`L=H/\ell`$. For this law $`X`$ write $`p=\mathbb E S(X)`$ and $`d=D(X\Vert U_E)`$. Then
```math
p\le M,\qquad d\le L(M-p),\qquad D(X\Vert U)=d+J-H=o(H).
```
The case $`p\le P`$ is impossible for large $`H`$ by (T'). For $`P\lt p\lt p_*`$ we have $`-C(p)\ge c_0(p_*-p)`$ for an absolute $`c_0>0`$ by differentiation. Discarding the nonnegative left side in (1) gives
```math
H(p_*-p)\le O(1)+O(H/\ell)(p_*-p).
```
Hence $`(p_*-p)_+=O(1/H)`$ in all cases, $`p=p_*+O(\ell/H)`$, and $d=O(1)$.

Put $x=S-p$. The tilt identities give $\mathbb E_X e^{Lx}=e^d$ and $\mathbb E_{U_E} e^{-Lx}=e^{-d}$. Since $\mathbb E_X x=0$ and $\mathbb E_{U_E}x\le M-p$, the inequality $u_+\le e^{u-1}$ gives
```math
\mathbb E_X |x|=O(\ell/H),\qquad
 \mathbb E_{U_E}x_+=O(\ell/H).
```
Consider the event $`B=\{p+1/\ell\lt S\le.95\}`$. Under $U$ this has probability $O(\ell^2/H)$. Indeed Markov's inequality handles $E$ and at most 21 extra rows have score at most $.95$, since each removed $M_i$ has score $1-w_i$. On the other hand,
```math
S(Z)=p+\tfrac12(x(X)+x(X')+d_w(X,X')) .
```
With probability $1-o(1)$ both absolute deviations are below $1/\ell$ and $S(Z)\le.95$. Applying (2) with $r=4/\ell$ yields $\Pr(Z\in B)\ge1-.237117-o(1)$. Relative entropy after projection to this event now gives
```math
D(Z\Vert U)\ge(1-.237117-o(1))(\ell-2\ln\ell-O(1))-\ln 2 .
```
This compares two distributions on the same family by a single event on the weighted size.

Since $`C(p_*)=0`$ and $`C'(p_*)=K(p_*)/p_*>0`$, (1) gives
```math
\liminf\frac{H}{\ell}(M-p_*)\ge
 \frac{(1-.237117)\lambda(1-e_*)^2}{C'(p_*)}>.23888.
```
The Taylor error is $`O(\ell^2/H)=o(1)`$ before dividing by $`\ell`$. Finally $`M\le (N-n)/(2N)`$ in the residual case. The derivative of $`1+1/(1-2M)`$ at $`p_*`$ is $2/(1-2p_*)^2$, giving (5) by convexity. The verifier checks the strict numerical comparisons by rational arithmetic.

## Keeping the entropy deficit of the spectral protocol

Let $\lambda_s=9997917658$ and $\theta=.53$. One can retain an extra nonnegative term in (T′). For each law $\rho$ as in (T′) there is a coupling $(Y,Y')$ of two copies of $\rho$ that is controlled at $\theta$ in the sense of [A, §2], with
```math
\lambda D_0+\lambda_s D(Y\cup Y'\Vert U)+b\,\mathcal H(\rho)\le A\Delta .
 \tag{S}
```
Indeed in the full spectral protocol the histories start independently, each spectral transition preserves control at $.53$ by [A, Lemma 2.1], and the same holds for the low transitions of the modified proof. Averaging over reading orders or kernel choices made independently of the sampled input preserves control, since each coupling has the same marginal law. The sum of conditional output entropy lower bounds is at most the entropy of the actual output, using concavity for the averaging. Consequently its output minus input is bounded above by $\Delta-D(Y\cup Y'\Vert U)$ in place of $\Delta$. Its price is $\lambda_s$ and no other price changes. This reasoning concerns the full spectral protocol alone, with no shared prefix.

For the tensor construction let $`\rho_j=a\,\mathcal L(X)^{\otimes j}+e\delta_{\varnothing^j}`$ and write $W$ for the output from (S) on $\mathcal G^j$. Relative entropy with respect to a product reference satisfies
```math
D(W\Vert U^{\otimes j})\ge\sum_{i=1}^j D(W_i\Vert U).
```
For each $i$, $W_i=Y_i\cup Y_i'$ where the two inputs are coupled with marginal $`\tau=a\,\mathcal L(X)+e\delta_\varnothing`$ and control at $\theta$. This follows by considering test functions depending on just block $i$. Thus in (1) the left side can be increased by $\lambda_s$ times any common lower bound for $D(Y_i\cup Y_i'\Vert U)$ in all such couplings. This does not require choosing one tensor coupling consistently for different $j$.

Use this observation after obtaining $`p=p_*+O(\ell/H)`$ and the score estimates in the proof of (4). In particular $`a\to1-e_*`$ and $`e\to e_*`$. For $`t>0`$ the kernel
```math
k_t(B,C)=e^{-t d_w(B,C)}
```
is positive semidefinite with unit diagonal. For example, it is the product over coordinates of the two-state kernels with diagonal $`1`$ and off-diagonal $`e^{-tw_i}`$, hence a Gram matrix of tensor products. Write $`k_t(B,C)=\sum_r f_r(B)f_r(C)`$. For any controlled coupling $`(V,V')`$ of marginal $`\tau`$, summing the covariance inequalities over $`f_r`$ gives
```math
\mathbb E k_t(V,V')\le \theta+(1-\theta)\mathbb E_{\tau\otimes\tau}k_t.
```
Take $`t=\sqrt{\ell}`$. For independent copies of $`X`$, the expectation of the kernel is at most $`\chi+o(1)`$ by (2) at radius $`t^{-1/2}`$, with $`\chi=.237117`$. The kernel expectation for $`X`$ against the empty set tends to zero since $`S(X)\to p_*>0`$ in probability. Thus
```math
\Pr(d_w(V,V')\le4/\ell)
 \le e^{4t/\ell}\mathbb E k_t(V,V')
 \le \theta+(1-\theta)(a^2\chi+e^2)+o(1).
```
The chance either of the two scores is outside $[p-1/\ell,p+1/\ell]$ is at most $2e+o(1)$. The same weighted-size event $B$ as before therefore satisfies
```math
\Pr(V\cup V'\in B)\ge \sigma-o(1),\qquad
 \sigma=(1-\theta)(1-\chi-e_*^2)-2e_*.
```
All errors are uniform in the coupling and $j$. The entropy projection to $B$ gives the lower bound $(\sigma-o(1))\ell$ for every block. The strengthened final comparison is
```math
\liminf \frac{H}{\ell}(M-p_*)\ge
 \frac{(1-\chi)\lambda(1-e_*)^2+\lambda_s\sigma}{C'(p_*)}>.25135 .
```
It gives a corresponding linear correction strictly greater than $9.518$.

## Interpreting the correction

The calculation is a general implication of a transfer inequality of the form (S). The derivative and the collision bound give a coefficient for any such input whose resulting threshold lies in the small interval used in the arithmetic and satisfies the stated sign conditions. In this numerical example the transfer constants are rounded conservatively. In fact the proof of (T') already permits replacing 900 by 950 since the smallest high-column floor exceeds $950\cdot.694$. This gives a slightly larger constant threshold, so the liminf around the rounded threshold is itself infinite. The point of keeping the collision calculation is that it applies even at a limiting threshold with no slack. The explicit finite-size inequality in the transfer argument is the quantitative bound available without an unspecified asymptotic cutoff.

## An optional eight-cluster refinement

Using eight clusters retains the same six-variable enumeration. For the following check take the first six centers of the eight, and use all the incidence conditions above.
Extract eight clusters, writing their sorted limiting masses $x_1,\ldots,x_8$. Let $T=1-\sum_{i=1}^6 x_i$. The resulting collision upper bound is
```math
\sum_{i=1}^6 x_i^2+x_7^2+x_8(T-x_7).
```
The last two terms are at most $x_7 T\le x_6 T$ and also at most $T^2$. When $x_6\le T\le 2x_6$, improve their bound to $x_6^2+(T-x_6)^2$. Indeed if $x_7\le T/2$ then $x_7T\le T^2/2$, and otherwise $x_8\le T-x_7$ and the function $z^2+(T-z)^2$ increases for $z\ge T/2$.

Apply the original incidence constraints to the first six centers. Two further constraints are disjunctions. Give the six membership bits weights $(3,2,1,1,1,0)$. Their expected weighted sum is $`8p_*+o(1)>3`$, so with probability bounded below the sum reaches four. A coordinate in this event gives
```math
x_1+x_5\le p_*\quad\text{or}\quad x_2+x_4+x_5\le p_*.
```
Indeed a hit on the first center needs one more among the next four, and without it a hit on the second and two more among the next three are needed. Similarly the weights $`(5,3,2,1,1,1)`$ have expected sum $`13p_*+o(1)>5`$. Reaching six gives
```math
x_1+x_6\le p_*\quad\text{or}\quad x_2+x_3+x_6\le p_*\quad\text{or}\quad x_2+x_4+x_5+x_6\le p_* .
```

In the verification, $`x_1+x_5\le p_*`$ already implies $`x_1+x_6\le p_*`$. This leaves four branches. In the first three use the bound $x_6 T$. In the last, subdivide according to $T\le x_6$, $x_6\le T\le 2x_6$ and $T\ge 2x_6$, using respectively $T^2$, $x_6^2+(T-x_6)^2$ and $x_6T$. Each resulting quadratic is strictly convex along nonzero directions with sixth component zero, as needed in the edge enumeration. The checked maximum is $118417429459/500000000000=.236834858918<.236835$.

With $\chi=.236835$ the spectral estimate gives a frequency coefficient above $.25144$ and a ratio coefficient above $9.5215$. These optional arithmetic checks are in `verify_eight.py`. The same qualification about the rounded threshold applies.
