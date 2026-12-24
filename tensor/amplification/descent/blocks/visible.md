# Entropy on named columns near the frequency infimum

[Distinct columns](README.md) · [Order law](../orders/) · [Scalar checks](visible.py) · [Output](visible.txt) · [Research log](../../../../research/ongoing.md)

**Research draft, 23 December 2026.** The near-independence result in [§2 of the block argument](README.md#near-the-infimum) hides the names of the sampled points. Here we prove a positive entropy rate even when the points are fixed and known. The proof uses an entropy constraint on the point weights and a bound for all columns predictable from the same information.

Write $c$ for the infimum of maximum point frequencies over finite union-closed families with nonempty union. Suppose $.4\le c<1/2$. For a union-closed family $F$ of $m>1$ distinct rows let $X$ be uniform, $L=\ln m$, $p_i=\Pr(i\in X)$ and $p=\max_i p_i$. Write $X_i$ for the bit and $X_R$ for the trace on a set $R$ of points.

**Theorem.** Along any sequence with $p\to c$ and $L\to\infty$, let $k\to\infty$ with $k=o(L)$. There is $\tau>0$ depending only on $c$ such that eventually there are $k$ fixed distinct columns $i_1,\dots,i_k$ with
$$
 \begin{aligned}
 \max_{j\le k}|p_{i_j}-c|&=o(1),\\
 H(X_{i_j}\mid X_{i_1},\ldots,X_{i_{j-1}})&>\tau \quad(1\le j\le k),\\
 \mathbb E\left|k^{-1}\sum_{j=1}^k X_{i_j}-c\right|&=o(1).
 \end{aligned}                                                       \tag{1}
$$
In particular their joint entropy exceeds $k\tau$. For $c<.405$ one may take $\tau=.0007$. This is a necessary condition under the hypothesis $c<1/2$. It does not imply independence of these named bits.

## 1. Weights with a constraint on every trace

Fix $0<a\le1$. There is one probability vector $w$ on the points such that, for $S=\sum_i w_i X_i$,
$$
 \begin{aligned}
 aL w(R)&\le H(X_R)\qquad\text{for every }R,\\
 \mathbb E_{U_A}S &\ge c-\frac{\ln(m/|A|)}L-a\frac m{|A|}
       \qquad\text{for every nonempty union-closed } A\subseteq F .
 \end{aligned}                                                       \tag{2}
$$
Here $w(R)=\sum_{i\in R} w_i$ and $U_A$ is uniform on $A$.

To see this, choose an arbitrary mixture of the $A$ and let $Y$ be uniform within each chosen $A$. Sort the points in decreasing order of $\Pr(i\in Y)$, with ties broken arbitrarily. In that order allocate to point $i$ its conditional entropy under **$X$** given preceding bits. Stop at total $aL$, truncating the final increment, and divide by $aL$ to get weights. The chain rule and conditioning give the first line of (2) for every $R$ by retaining just its terms. Let $T$ be the prefix strictly before the last allocated point. We have $H(X_T)<aL$.

Reveal $Y_T$ within each $A$ and erase $T$. The resulting label cells are uniform and union-closed, with projection injective inside each cell. Their mean log size is
$$
 M=\mathbb E_A[\ln|A|-H_{U_A}(X_T)].
$$
For each $A$, conditioning a uniform $F$-row on whether it belongs to $A$ shows $H_{U_A}(X_T)\le(m/|A|)H(X_T)$. The [independent-label argument](README.md#1-choosing-after-some-columns-have-been-used) gives
$$
 \max_{i\notin T}\Pr(i\in Y)
 \ \ge\ c-(1-M/L)
 \ \ge\ \mathbb E_A\left[c-\frac{\ln(m/|A|)}L-a\frac m{|A|}\right].
$$
Every allocated point is at least as frequent in $Y$ as the maximum off $T$. Thus for each tested mixture there are admissible weights with the required average score. Finite minimax on the compact polytope of weights satisfying the first line of (2) now gives a common choice for every $A$.

In particular, writing $\delta=p-c$,
$$
 \sum_i w_i|p_i-c|\le 2\delta+a,\qquad
 \mathbb E(S-c)^2\le (1-c)\delta+1/(\mathrm e L)+a.                 \tag{3}
$$
The first follows by taking $A=F$. For the second, take each subfamily omitting $i$ with multiplier $w_i(1-p_i)$ and sum (2), omitting empty subfamilies. This gives $\mathbb E[(1-S)(S-c)]\ge-1/(\mathrm e L)-a$ by $x\ln(1/x)\le1/\mathrm e$. Expand and use $\mathbb E S\le p$.

## 2. Columns predictable from arbitrary information

For any finite signal $B$ jointly distributed with $X$, put
$$
 R(B)=\{i:H(X_i\mid B)\le\tau\}.
$$
For some $\tau,\eta>0$ depending only on $c$, for all $p$ sufficiently close to $c$ and all $B$ we have
$$
       \eta H(X_{R(B)})\le(1+\eta) I(X;B)+(\delta/c)L .            \tag{4}
$$
In particular $B$ may encode information chosen after seeing the row.

Use the [universal order law and its transfer](../orders/#2-transferring-to-an-arbitrary-frequency). Its distribution $\beta$ on integers $s\ge2$ satisfies $\mathbb E_\beta(s-2)\le p(1-2c)/c^2$. For the union $W_s$ of $s$ independent rows, the [trace inequality (3)](../orders/traces.md#1-the-entropy-of-all-points-of-frequency-at-most-one-third) gives for every $R$
$$
 \mathbb E_\beta H((W_s)_R)\le H(X_R)+(\delta/c)L.
$$
Indeed the trace argument there applies to every list before any restriction on point frequencies. It uses the product of the input trace cells lying in the output trace cell.

Take $R=R(B)$ and read it in any fixed order. To lower-bound each union entropy increment, condition further on the individual preceding bits and independent copies of the signal paired with their respective inputs. The resulting omission forecasts are iid copies of a variable $Z$ with mean $q_i=1-p_i$. Put $e=\mathbb E h(Z)\le\tau$, with $h$ binary entropy. By the [fixed entropy calculation](../orders/counts/covariance/verification.md#1-a-linear-comparison-at-fixed-mean), for $g(t)=e^t h(e^{-t})$ and $q_i g(t)=e$, the output entropy increment is at least
$$
                           q_i^s g(st).
$$
Here $g$ is increasing and $g(st)/g(t)\to s$ as $t\downarrow0$ for each fixed $s$. We will obtain an average increment at least $(1+\eta)e$. Summing gives at least $(1+\eta)H(X_R\mid B)$, which proves (4) since $I(X_R;B)\le I(X;B)$.

### The small-entropy estimate

Put $r=1-p$. For $1/2\le r\le .6$ we have
$$
 s r^{s-1}\ge 2r-(s-2)/4\qquad(2\le s\le6).
$$
For $s=2$ there is equality. For $s=3,4$ the difference $2r-sr^{s-1}$ decreases from its value at $1/2$. For $s=5$ its maximum on the interval is at $1/2$ since $2-20r^3<0$. For $s=6$ the maximum is at $(1/15)^{1/4}$ and equals $(8/5)(1/15)^{1/4}<1$. At $s\ge7$ the right side is negative, so we can drop all these terms.

For $e>0$ divide the lower bound on the increment by $e$. Since $q_i\ge r\ge1/2$ the ratio is at least $r^{s-1}g(st)/g(t)$, with $g(t)\le2\tau$. By the finite set of limits for $2\le s\le6$, the averaged ratio is therefore at least
$$
             2r-\frac{p(1-2c)}{4c^2}-o_{\tau\downarrow0}(1).
$$
At $p=c$ the main term is $1+(1-2c)(1-1/(4c))>1$. Choose $\eta,\tau$ small enough and then take $p$ sufficiently close to $c$. Zero increments need no estimate.

### An explicit choice for $.4\le c\le p\le .405$

We can take $\eta=.005,\ \tau=.0007$. Indeed $g(t)\ge t(1-\ln t)$ for $0<t\le1$, by writing $g(t)=t-(e^t-1)\ln(1-e^{-t})$. Thus $.595g(e^{-9})>.0007$ forces $t<e^{-9}$ when $q_i g(t)\le\tau$. Also
$$
 g''(t)=g'(t)-1/(1-e^{-t})\ge-1/t
$$
since $g'(t)\ge1$ and $e^t-1\ge t$. Hence $g'(su)\ge g'(u)-\ln s$. Integrating from $0$ to $t$ gives $g(st)\ge s g(t)-st\ln s$. For $2\le s\le7$ our [rational checks](visible.txt) give
$$
 r^{s-1}g(st)/g(t)\ge s(.595)^{s-1}(1-\ln s/10)
                            \ge1.107-(s-2)/5.
$$
The affine bound is negative from $s=8$ onwards. Its average exceeds $1.005$ by the excess-mean bound.

## 3. Fixing the names

The first line of (2) and (4) imply
$$
            w(R(B))\le\frac{(1+\eta) I(X;B)/L+\delta/c}{a\eta}.    \tag{5}
$$
Choose $a=\sqrt{\delta+k/L}$, eventually less than one. Draw $2k$ names independently from $w$, independently of $X$. At each step, for **every** fixed preceding list, its trace $B$ has $I(X;B)\le 2k\ln 2$. The chance of choosing a bit with conditional entropy at most $\tau$ is therefore $o(1)$ uniformly, by (5). Repetitions are among these bad choices. Also mark names with $|p_i-c|>\sqrt{2\delta+a}$ as bad. By (3) their probability is $o(1)$.

For the first $k$ names, the expected absolute deviation in (1), averaged over lists, is at most $1/(2\sqrt k)+\sqrt{\mathbb E(S-c)^2}=o(1)$ by conditioning on $X$. Choose a deterministic list where the sum of this deviation and the bad fraction among all $2k$ names is $o(1)$, by averaging. Retain the first $k$ good names. At most $o(k)$ replacements were needed, so the absolute deviation remains $o(1)$. Conditioning on fewer preceding bits cannot reduce conditional entropy. This proves (1).

For a further consequence, (5) gives $\sum_i w_i H(X_i\mid B)\ge\tau(1-w(R(B)))$. For **any** prescribed information budget $b_L=o(L)$, choosing $a=\sqrt{\delta+(b_L+1)/L}$ makes this at least $\tau-o(1)$ simultaneously for all $I(X;B)\le b_L$. Thus every prediction $\widehat X$ from such a signal has expected weighted disagreement bounded away from zero. Indeed, by conditioning on the prediction and then using concavity, the binary entropy of the mean weighted error is at least the weighted conditional entropy. This includes randomized predictions made from $B$ alone.

## 4. Verification

Run the [order checks](../orders/scalar.md#rational-verification-of-3) and [block tests](README.md#5-converse-and-checks). Then from this directory run

~~~sh
python3 -IBS visible.py | diff -u visible.txt -
~~~

The script uses positive sums for the exponential to certify upper bounds for $\ln s$ and a geometric remainder for $\mathrm e$. It checks the numerical specialization only. Independent mathematical review of the proof and the order-law input is pending.
