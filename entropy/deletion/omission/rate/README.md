# Two trace lengths and the rate above the frequency bound

[Omission argument](../) · [Labelled inequality](../../../../research/frequency/core-margin/joint/bands/tail/) · [Arithmetic](check.py) · [Output](checked.txt) · [Research log](../../../../research/ongoing.md)

**Research draft for independent review, 23 December 2026.** This is a deduction from the proposed labelled inequality. Use natural logarithms. Put
$$
 b=\frac{11228676}{27779183},\qquad \nu=\frac{889}{1389},
 \qquad L=\ln m,\qquad J=\ln L.
$$
For a finite union-closed family of $m$ distinct sets with nonempty union let $p$ be the largest uniform point frequency. Along any sequence with $m\to\infty$ we obtain
$$
 \boxed{\displaystyle \liminf (p-b)\frac L J\ \ge\ .70 b>.28294832 .}       \tag{1}
$$
The same holds with $p$ replaced by the largest residual frequency $P$ after [deleting the top and the largest avoiding sets](../#4-applying-it-at-every-size) when $p\le1/2$. Consequently in any growing sequence of strict counterexamples, with $n$ distinct nonzero columns,
$$
 \boxed{\displaystyle
 \liminf\left(\frac{m-1}n-\frac{33101014}{5321831}\right)\frac L J
 \ \ge\ \frac{1.4b}{(1-2b)^2}>15.41891 .}                              \tag{2}
$$
Indeed $(m-1)/n\ge 1+1/(1-2P)$, so use the tangent at $b$. These are asymptotic corrections with no explicit cutoff. They give no increase in the constant $b$ and would be automatic if the true infimum were strictly larger.

The argument joins [clusters of similar rows](../../../transfer/clusters.md), [counts on random traces](../../../../tensor/amplification/descent/orders/counts/) and [transport between cells](../../../../tensor/amplification/descent/orders/transport/simultaneous.md). A long trace detects a change in the number of points present. When many input rows come in tight clusters, a short trace identifies the clusters. Even a coupling chosen separately for each pair of labels must then pay an entropy cost for crossing between clusters.

## 1. A common experiment

For (1) we can restrict to $p\le1/2$. Write $E$ for the whole family or the residual family and $P$ for its largest frequency. In either case $N=|E|\ge(m-1)/2$ and each maximal point is absent from at most one discarded row. If the liminf is finite, pass to a subsequence realizing it. Then $P-b=O(J/L)$, since [the deletion result](../) gives $P>b$ for large $m$.

Use the minimizing weights $w$, score $S$, row law $\mu$, omitted point $I$ and tilted frequency $R$ of [§1 of that proof](../#1-robustness-under-deletion). Thus $X$ given $I$ is uniform on the rows omitting $I$, and every point with positive weight has $\mu$-frequency $R$. We have
$$
 b-O(1/L)\le R\le P+2/N,\qquad
 \mathbb E_\mu(S-b)^2+\mathbb E_{U_E}(S-b)^2=O(J/L).                    \tag{3}
$$
Indeed the labelled comparison gives $f(R)(L-\ln 2)\le L$, and $f(b)=1$ with slopes bounded away from zero. Apply the variance calculation of [§2](../#2-variance-from-the-choice-of-label) with $\varepsilon=1/N$ and $r=P+2/N$, keeping the error $2\varepsilon/(1-r)$ before rounding. Here $U_E$ is uniform on $E$ and $f$ is the function in [equation (3) of the omission proof](../#1-robustness-under-deletion). In particular $f(R)=2-R/b$ eventually.

Choose a list of $k$ points independently from $w$ with replacement. Fix it for both inputs, and include the input trace $A$ in the label $D=(I,A)$. Each cell $F_D$ is union-closed and its conditional law is uniform. For two independent draws write $W=X\cup Y$, $C$ for its trace, and $U$ for uniform counting on the original family. Define
$$
 M=H(X\mid D),\qquad Z=H(W\mid D,D'),\qquad
 T=\mathbb E_{D,D'}\max H(V).
$$
For each label pair maximize over couplings of the two conditional input laws with an output $V$ containing both inputs and belonging to $F_D\vee F_{D'}$. Denote the coupled inputs by $\widetilde X,\widetilde Y$. Their marginals given **both** labels must equal the respective conditional laws.

The [arbitrary-cap comparison](../../../../research/frequency/core-margin/projections.md#1-arbitrary-pooled-frequency) with the [updated constants](../../../../research/frequency/core-margin/joint/bands/tail/#6-global-conclusion) gives the stronger form
$$
               f(R)M\le (1-\nu)T+\nu Z .                               \tag{4}
$$
To verify this strengthening, for each label replace the cell by the upward closure inside its $a$-fold power of a type approaching uniform counting. Keep the label probabilities fixed. By [the type argument, §§2.1 and 3](../../../../research/full-conjecture/union-products/product-rates.md), normalized conditional entropy tends to $M$ and each position has its limiting single-copy marginals by symmetry. The frequency cap thus tends to $R$. The normalized mean log product size has limsup at most $T$ by taking one uniformly random position of the witnessing types below a product word. Indeed every limiting empirical output law is feasible for the conditional maximum, and the polynomial number of types costs $o(a)$ in log size. The normalized independent union entropy has limsup at most $Z$ by subadditivity, since at each position the two inputs given both labels are independent with the limiting conditional laws. First let $a\to\infty$ for this fixed finite instance.

Rearrange (4), using $L-M\le\ln 2+H(A)$ and (3), to get
$$
 \frac{(P-b)L}b\ \ge\ (1-\nu)(L-T)+\nu(L-Z)-H(A)-O(1).               \tag{5}
$$
Here $(R-b)M\le(P-b)L+O(1)$ since $P\ge b$. All subsequent bounds on this expression are averaged over the common list.

## 2. The probability of a small change

Use the distance $d(x,y)=S(x\triangle y)$, scale $r=J^{-1/8}$ and $\eta=.0001$. While some closed ball of radius $r$ has remaining $\mu$-mass at least $\eta$, choose such a center. Among the remaining rows, one of the disjoint rings of distances in $(jr,(j+1)r]$ for $1\le j\le\lfloor r^{-1/2}\rfloor$ has mass $o(1)$. Keep the inner ball through radius $jr$ as a cluster, discard the ring and remove both from further consideration. There are at most $1/\eta$ steps. Distinct clusters and the final remainder are separated from one another by more than $r$, and the total discarded mass is $o(1)$.

Pass to a subsequence with convergent cluster masses, sorted and padded by zeros. Write $x_i$ for the limits, $t=\sum x_i$ and $\chi=\sum x_i^2$. For independent $X,Y$,
$$
                  \Pr(d(X,Y)\le r)\le\chi+\eta+o(1)                     \tag{6}
$$
by the stopping rule. Each center of a positive limiting cluster has score $b+o(1)$ by (3) and the vanishing diameter. We have
$$
                    x_1\le .405,\qquad x_1+x_2\le .596 .                \tag{7}
$$
In fact a random weighted point belongs to the first center with probability tending to $b$, and misses both of the first two with probability at least $1-2b-o(1)$ when both clusters exist. The expected mass in these clusters disagreeing with the respective center at a random point is $o(1)$. Hence each of the two events permits a positive-weight point with disagreement mass $o(1)$. Use its $\mu$-frequency $R\to b$ to give the bounds $b,1-b$ respectively. Fewer clusters give (7) directly.

Let $B$ be the event $S>b+r/4$. By (3), $U_E(B)=O(J^{5/4}/L)$. Also $S(W)=(S(X)+S(Y)+d(X,Y))/2$, so (3) and (6) give $\Pr(W\in B)\ge 1-\chi-\eta-o(1)$. With probability $1-o(1)$ the independent union misses at least one sampled point for either list length used below. Indeed $S(W)\le S(X)+S(Y)\le .82$ with probability $1-o(1)$ and $k\to\infty$. For a fixed list, at most $k$ discarded rows have any zero since every sampled point is maximal. Thus the event $B$ with at least one zero has $U$-mass $O(J^{5/4}/L+k/m)$. Binary relative entropy on this event, with $k=O(J)$, gives
$$
           \mathbb E_{\rm list}[L-H(W)]\ge (1-\chi-\eta-o(1))J .        \tag{8}
$$

## 3. A short trace when $t\ge .11$

Take $k=\lfloor\sqrt J\rfloor$, so $H(A)=o(J)$. The list and trace identify the cluster or remainder of a random $\mu$-row with error probability $o(1)$. In the original order of selection, estimate distances to the centers by the fraction of sampled disagreements. At each step compare with $(j+1/2)r$. Apart from the discarded rings this gives the right first match, or no match, whenever every estimate has error less than $r/2$. This holds with probability $1-o(1)$ by Chebyshev and $kr^2\to\infty$.

The two predicted names are independent for a given list. More precisely their joint law averaged over lists is within $o(1)$ in total variation of two independent true names, by applying the prediction guarantee to independent rows. These predictions are fixed by the labels and list, so remain the same for the coupled inputs in (4). Each coupled input separately has law $\mu$ given the list, so its own prediction is also correct with probability $1-o(1)$. With probability at least
$$
                     1-(1-t)^2-\chi-o(1)
$$
the coupled inputs have distinct names and distance greater than $r$. Their scores concentrate by (3), so on this event up to $o(1)$ probability the output $V$ lies in $B$. Its trace must be $C$ by the product support constraint, even though $V$ may exceed the actual union. Hence it also misses a sampled point with probability $1-o(1)$. Apply the binary divergence estimate of (8) to the mixture of the optimizing output laws, whose entropy is at least $T$. This gives
$$
       \mathbb E_{\rm list}(L-T)\ge (t(2-t)-\chi-o(1))J .
$$
By (5), (8) and $Z\le H(W)$,
$$
 \liminf\frac{(P-b)L}{bJ}\ge \nu+(1-\nu)t(2-t)-\chi-\nu\eta>.70.       \tag{9}
$$
Here $\chi\le t^2$ up to $t=.405$. Above that point (7) gives
$$
           \chi\le\max\{.298t,\ .405^2+.191(t-.405)\}.
$$
Indeed if $x_1\le .298$ the first bound applies. Otherwise use $\chi\le x_1^2+(.596-x_1)(t-x_1)$ and convexity in $x_1$ on $[.298,.405]$. The right side of (9) after substitution is concave on each of the two intervals, so the three endpoints suffice.

## 4. A long trace when $t\le .11$

Take $a=.247$, $k=\lfloor J/a\rfloor$. Write $U_C$ for the trace of a uniform row of the original family. Since the output must have trace $C$ and $C$ is determined by the labels,
$$
 L-T\ge H(C)+D_{\rm KL}(\mathcal L(C)\Vert U_C),\qquad
 L-Z\ge L-H(W)+H(C).
$$
The first inequality counts the rows in each output fibre and the second conditions $W$ just on $C$. We need two estimates.

**Trace entropy.** Put $z=2b-b^2$. For each fixed list
$$
                  H(C)-H(A)\ge k(h(z)-h(b)-o(1)) .
$$
Here $h$ is binary entropy. At each position condition on the preceding bits of both inputs, using that their conditional omission forecasts are independent copies of a variable of mean $q=1-R$. Apply the [linear comparison at fixed mean](../../../../tensor/amplification/descent/orders/counts/covariance/verification.md#1-a-linear-comparison-at-fixed-mean) at order two. Its slope is at most one, since $2\ln(1/(1-q^2))<\ln(1/(1-q))$ and $h(q^2)<h(q)$ at $q=1-b$ and hence nearby. The output entropy increment minus the input increment is therefore at least $h(q^2)-h(q)$. Sum and use (3).

**Trace divergence.** Let $u=\ln(9/4)$ and $v=\ln(1+5b/4)$. For a trace with fraction $y$ of ones take the test
$$
 g(y)=k\min\{uy-v,a\}\quad(y<1),\qquad g(1)=0.
$$
Under the original uniform law, average also over the list. On retained rows of score at most $b+1/k$, the untruncated exponential has list mean
$$
             \exp\{k(\ln(1+5S/4)-v)\}=O(1).
$$
Resetting the all-ones value adds at most one. The remaining retained rows have mass $O(k^2 J/L)$ by (3) and the exponential is at most $e^{ka}\le L$. For each fixed list all but at most $k$ discarded rows give the reset value. Thus $\ln \mathbb E_{\rm list,U}\exp(g)=o(k)$.

For the independent union the expected fraction of ones tends to $z$ and the fraction is at most $2b+o(1)$ in probability by (3), $S(W)\le S(X)+S(Y)$ and conditional binomial sampling. As $2bu-v<a$, the truncation and reset change the expectation by $o(k)$. The variational inequality for the joint law of list and trace, with the same list distribution under both laws, gives
$$
       \mathbb E_{\rm list} D_{\rm KL}(\mathcal L(C)\Vert U_C)
                         \ge k(uz-v-o(1)).
$$
Use $uz-v>.1141$, $h(z)-h(b)>-.02422$ and $\chi\le t^2$. Substitution in (5) with (8) gives
$$
 \liminf\frac{(P-b)L}{bJ}\ge
 \nu(1-.11^2-\eta)+\frac{(1-\nu).1141-.02422}{.247}>.70.
$$
Together with (9) this proves (1) and (2).

## Verification and scope

Run the [omission checks and prerequisites](../#verification) and then from this directory run

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The checker encloses natural logarithms by rational sums with a geometric bound on the tail and checks the endpoints in (9). The transport, limiting arguments and inherited entropy comparisons need mathematical review. The long trace loses control of the exceptional rows if its length grows much faster than $J$. The short trace incurs little entropy cost but only identifies groups that have appreciable mass. A uniform improvement in $b$ would require a further argument.
