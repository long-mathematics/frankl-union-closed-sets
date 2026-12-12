# Finite frequency by retaining both union entropies

Research draft for independent review · 12 December 2026

Let $m$ count the distinct sets of a finite union-closed family with nonempty union, and $p_*$ be its maximum point frequency divided by $m$. The following are proposed bounds. The larger two cutoffs use the [resampling draft at 62d5593](https://github.com/long-mathematics/frankl-union-closed-sets/tree/62d5593e19d0b20367ea43753314adff1bd528ea/research/frequency/resampling) including its analytic inputs. The smaller ranges use a different, earlier argument with new parameters.

| Range | Strict lower bound for $p_*$ | Calculation |
|---|---:|---|
| $m\le1000$ | 0.460 | Weighted pairs and the earlier small-size theorem |
| $493\le m\le1000$ | 0.464 | Weighted pairs |
| $m\le e^{90}$ | 0.4102 | Both resampling outputs |
| $m\le10^{100}$ | 0.40565 | Both resampling outputs |

Consequently at 201 sets the bound gives at least **93** occurrences, and at 1,000 at least **465**. These are lower bounds, with no claim of sharpness. For comparison, the [repository frequency table](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/entropy/README.md#strict-frequency-guarantees) gives 0.455, 0.403 and 0.390 for the first, third and fourth cutoffs respectively.

## 1. What is retained from the four rows

Adjoin the empty member when needed. This does not increase any frequency. Let the enlarged family have $N$ rows, let $H=\log N$, and use natural logarithms and $\mathsf H$ for entropy. Set
$$
 P=.4015,\qquad \kappa=.765,\qquad A=1+\kappa+10^{-5}.
$$
We use the entropy comparison in Sections 1 and 2 of the linked draft. For a bit-vector law with all occurrence probabilities $P$ it supplies two pairs of inputs. Within each pair the inputs are independent copies. The pairs may be dependent. The entropy of the union within the first pair, multiplied by $\kappa$, plus the average entropy of the four unions across pairs is at least $A$ times the input entropy. The average version follows directly from the four terms in $L$ there. No exchangeability of the four outputs is needed.

**Transfer.** Let $\rho$ be any law on the family with all marginals at most $P$, and let the active coordinates be a subset having marginal exactly $P$. There exist laws $G,U$ on family members such that
$$
 A\mathsf H(\rho)\le\kappa\mathsf H(G)+\mathsf H(U). \tag{1}
$$
Here $G$ is the independent union of two $\rho$ samples. $U$ is a mixture of unions of two possibly dependent $\rho$ samples. Each active point has occurrence probabilities $P+s$ in $G$ and at least $P+s/2$ in $U$, where $s=P(1-P)$.

To see this, use the draft's common mask on $b$ independent rows, with $k$ bits per point shared across rows. If an input bit has occurrence probability $p_i$, take independent mask bits with zero probability $(1-P)/(1-p_i)$ and OR each row bit with each corresponding mask bit. Every resulting coordinate has occurrence probability $P$. Conditional on the mask, all $b$ rows are recoverable whenever each point has some zero mask bit. With $v$ points the new entropy is at least $(1-vP^k)b\mathsf H(\rho)$.

Apply the comparison and lift each of the four masked inputs independently conditional on its value, using the actual conditional law of its original rows and mask. Each pair then still consists of independent inputs. Each output is a function of the original rowwise unions and the OR of two masks. Its entropy is at most $vk\log 2$ plus the sum of the entropies of the rowwise unions. Average the cross unions over both the row index and the four orientations. By entropy concavity their average entropy per row is at most the entropy of the mixture $U$. The independent output costs at most $b\mathsf H(G)+vk\log2$. Send $b$ to infinity and then $k$ to infinity, using compactness of the finite coupling simplex and entropy continuity.

For a fixed point and row let $a,b'$ be the averages of the two bits in each respective pair. The average intersection of a cross pair is $ab'\le(a^2+b'^2)/2$. Both second moments equal $(P+P^2)/2$ at active points, by independence within each pair. The average union is therefore at least $2P-(P+P^2)/2=P+s/2$. This proves the transfer. Keeping this second output is important for the finite gain.

## 2. Choosing a law

Suppose all uniform marginals are at most $q$, the claimed threshold. Write $V$ for the uniform law on the enlarged family. For $L>0$ minimize $\mathbb E_V e^{-LS}$ over scores $S(B)=\sum_{i\in B}w_i$, where the point weights are nonnegative and sum to one. Tilt $V$ in proportion to $e^{-LS}$ to give $\nu$. Write $p=\mathbb E_\nu S$, $x=S-p$ and $d=D(\nu\Vert V)$. Differentiating towards each simplex vertex shows each marginal is at most $p$ and equals $p$ wherever $w_i>0$. Strict convexity gives a unique minimizing vector of row scores. Compactness gives continuity of this vector at positive $L$, and the maximum marginal tends to its uniform value as $L$ decreases to zero. We have
$$
 \nu/V=e^{d-Lx},\quad 0\le d\le L\mathbb E_V x\le L(q-p),\quad
 \mathbb E_V e^{-Lx}=e^{-d},\quad \mathbb E_\nu e^{Lx}=e^d .
$$
The bound on $d$ is reverse divergence. These tilt and clipping arguments adapt [the earlier change-of-law argument, Sections 3–4](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/entropy/transfer/transfer.md).

The uniform maximum must exceed $P$ by applying the mask argument to the uniform law and bounding both outputs by $H$. Increase $L$ until $p=P$ or the chosen final tilt $L_*$ is reached. In either case $P\le p\le q$. Set $r=P/p$ and $\rho=r\nu+(1-r)\delta_\varnothing$. Its positive-weight marginals equal $P$. By concavity $\mathsf H(\rho)\ge r(H-d)$. Consequently (1) implies
$$
 \kappa D(G\Vert V)+D(U\Vert V)\le A[d+(1-r)H]. \tag{2}
$$
This drops the favorable term $-10^{-5}H$ and bounds $rd$ by $d$.

## 3. Output tests

If $L\le6$ at the crossing, choose any positive-weight point. Data processing to its indicator and the binary divergence bound $D(a\Vert b)\ge2(a-b)^2$ give a lower bound
$$
 2\kappa(P+s-q)^2+2(P+s/2-q)^2.
$$
The binary inequality follows by twice differentiating in $a$, since $1/(a(1-a))\ge4$. The lower bound exceeds $6A(q-P)$, contradicting (2).

For $L\ge6$ and $t\ge0$ put $f=t\min(x,p)$. With $Z=G$ or $U$, set $y=1$ or $1/2$ respectively. Nonnegativity of divergence to the law proportional to $V e^f$ gives
$$
 D(Z\Vert V)\ge t(P+ys-p-J)-\log B,\quad
 J=\frac2L\min\{e^{d-1},\sqrt{2(e^d-1)}\},
$$
$$
 B=1+t(q-p)+\left(q-p-\frac{1-e^{-d}}L\right)
       \frac{e^{tp}-1-tp}{p-1/L}. \tag{3}
$$
Indeed the clipping loss $(S(Z)-2p)_+$ is at most the sum of the input positive deviations. For $z=Lx$ use $z_+\le e^{z-1}$ and $z_+^2\le 2(e^z-1-z)$ under $\nu$, and then Cauchy–Schwarz. Dilution only reduces this loss.

For the upper bound $\mathbb E_V e^f\le B$, the ratio
$$
 \frac{e^{tx}-1-tx}{e^{-Lx}-1+Lx}
$$
is nondecreasing by the integral Taylor remainders after canceling $x^2$. At $x=p$ bound the denominator below by $Lp-1$. For $x>p$ the resulting majorant $1+tx+C(e^{-Lx}-1+Lx)$ continues to increase while $e^f$ stays constant. Average and use the tilt identities. This proves (3).

## 4. Exact verification

| $q$ | upper bound on $H$ | $L_*$ | final prices for $G,U$ |
|---:|---:|---:|---:|
| .4102 | 90.001 | 90 | 14, 11 |
| .40565 | 231 | 180 | 16, 13 |

The small allowances cover the possible extra empty row. At a crossing $p=P$ with $6\le L\le L_*$, split $L$ into intervals of length $1/4$. In (3) drop the subtraction $(1-e^{-d})/L$, use the lower tilt endpoint in denominators, and use $d\le L_{\rm high}(q-P)$. Choose the best of four price pairs in each interval.

At the final tilt split $p\in[a,b]$ and $d\in[l,h]$ jointly. Truncate $h$ to $L_*(q-a)$ and skip empty boxes. Use $p=b$ in the linear output loss, in $1-P/p$ and in the exponential numerator, $p=a$ in $q-p$ and the denominator, $d=h$ in $J$ and the entropy cost, and $1-e^{-d}\ge l-l^2/2$. In every retained box the weighted lower bound exceeds the right side of (2). The script uses integer rounding outward, Taylor remainders for the exponential, the positive odd-power series for twice the inverse hyperbolic tangent for logarithms, and integer square roots. The two checks require 1,180 and 195 final boxes. These are scalar evaluations of fixed formulas, with no optimization per box.

## 5. Small sizes and the counterexample goals

The short-range test uses the unchanged [weighted-pair verifier](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/entropy/frequency/verify.py) and its [mathematical inputs](https://github.com/long-mathematics/frankl-union-closed-sets/blob/62d5593e19d0b20367ea43753314adff1bd528ea/entropy/frankl_entropy.tex). The [179-member draft](https://github.com/long-mathematics/frankl-union-closed-sets/tree/62d5593e19d0b20367ea43753314adff1bd528ea/research/finite179) suffices below 178. The new intervals in log size are $[5.18,5.6]$, $[5.6,6.2]$ and $[6.2,6.908]$. Their tilts are 3.6, 3.6 and 3.8. The parameter lists are in `short/run.py`. The last interval alone includes every integer size from 493 through 1,000. No resampling estimate is needed here.

A separate diagnostic considers odd sizes 183 through 199 on 16–26 distinct columns. Suppose a smallest failure at $m=2D+1$ has a column of degree $D$. Remove the top and the maximal row avoiding each point. A maximum-degree column is maximal and appears in exactly $n$ of the $n+1$ removed rows. Every column is dominated by a maximal one. Thus the remaining $N=m-n-1$ rows have maximum degree $D-n$. Dilute their uniform law with the empty row just enough to meet $P$. For this diagnostic the input entropy is computed exactly as a formula but evaluated numerically. Compare the cost $(1+\kappa)\log m-A\mathsf H(\rho)$ with the two binary divergence lower bounds at one maximum-degree column. At $m=183,n=22$ the cost is about 0.4480 nats and these tests supply only 0.0336. The one-point test fails throughout the diagnostic. This is no evidence that the families exist. Closing either counterexample goal will require additional constraints.

## Replay

The extraction contains the [resampling proof and checker](https://github.com/long-mathematics/frankl-union-closed-sets/tree/62d5593e19d0b20367ea43753314adff1bd528ea/research/frequency/resampling) as well as the new checks. From the extracted directory run

~~~sh
sha256sum -c SHA256SUMS
python3 -IB check.py
python3 -IB short/run.py
python3 -IB small.py
g++ -std=c++20 -O3 -Wall -Wextra -fopenmp -fsanitize=undefined,float-cast-overflow -fno-sanitize-recover=all base/check.cpp -o check-base
OMP_NUM_THREADS=6 ./check-base <base/weights.txt
~~~

Only the diagnostic uses floating point for reported margins. The base checker may propose trial data in floating point and checks them with integer bounds. The recorded base replay agreed with the pinned output. Independent review of the entropy comparisons, their cited analytic inputs, and the numerical encodings remains necessary.
