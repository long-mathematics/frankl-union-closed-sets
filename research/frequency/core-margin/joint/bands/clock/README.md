# Averaging additive entropy surpluses over the clock

[Improved bound above 0.40421396851](../blend/) · [Previous bound](../tail/) · [Core checker](check.py) · [Core output](checked.txt) · [Tail checker](tail.py) · [Tail output](tail.txt) · [Research log](../../../../../ongoing.md)

**Computer-assisted research draft, 23 December 2026.** For every finite union-closed family of distinct sets containing a nonempty set, we obtain the proposed lower bound
$$
                \boxed{\displaystyle p_*\ge
                     \frac{3742892}{9259699}>0.40421313910}
$$
on the largest point frequency. This is an increase of more than $0.00000125138$ over the [previous fraction](../tail/). The proof depends on [Shao and Zhou, v1](https://aixiv.online/html/2612.04396v1) (SZ), their numerical certificate and the [labelled extension](../../../#2-equalizing-and-exposing-the-coordinates). Independent mathematical review is pending. The uniform $0.425$ target and Frankl's conjecture remain open.

The goal is to prove SZ (2.3) and (2.4) with $\rho=.00004515$. At a clock node we bound the difference between the certified score and the desired score. This difference can be negative. Its expectation is positive because the entropy intervals with the weakest comparisons differ across nodes.

## 1. Moving two interval boundaries

Keep the parameters, random order and choice of core from [the posterior band argument](../). For each of the following rows, use the indicated **original** marked template including its offset, together with the original unmarked plain-s07 template and the same mixing probability $w=1-.124/.13626373627$. The second column gives the index within the marked sheet starting at zero.

| Marked sheet | Index | Entropy interval | Rate lower bound |
|---|---:|---|---:|
| M-b042 | 2 | $[.575,.5775]$ | .00004569 |
| R1-b05 | 0 | $[.58,.581266]$ | .00003629 |
| R1-b05 | 1 | $[.581266,.585]$ | .00003631 |

The template inequalities SZ (5.1) hold on their forecast rectangles independently of the ordinary entropy interval. Its role is to select a whole sheet row with fixed marks and offsets before any history is sampled, then to constrain the *mean* entropy in the comparison. Thus we can move an endpoint if we recheck that comparison. Break any ties before sampling. The R1 rows are both late nodes, and the change on M stays within M. Neither change affects the clock identity.

For clarity, put $s=.5958$, $B=.765$, $\gamma=.124$, $b_0=3B-1+\gamma(.1316)$ and $P=(xy,x(1-y),(1-x)y,(1-x)(1-y))$ for ordinary omission forecasts $x,y$. Write $L$ locally for the weighted mean of the two template vectors. Use the same SZ (4.6) price $V$ as in the selected marked row. For M it is the common mask at $.6725$. For R1 it is the maximum of the two affine prices on each side of $1/2$. These prices bound the shifted cost in expectation independently of the ordinary entropy interval. On the common grid of both templates we check at all rectangle corners
$$
 L\cdot P+\tfrac12\left[b_0(h(x)+h(y))-\gamma(V(x)+V(y))
                  -D(x,y)-D(y,x)\right]\ge z,
$$
where $h$ is binary entropy and, on the indicated interval $[l,r]$,
$$
 D(x,y)=G(x)(y-s)+A(x)(h(y)-l)+C(x)(r-h(y)).
$$
The three functions are linearly interpolated from the [integer coefficients](coefficients.txt) divided by $10^{11}$. They are nonnegative, with $A\le b_0$. The price is convex on each half, including for M since the subtracted tent is concave on the right half. Thus the expression is separately concave on each rectangle. The forecasts are independent with mean $s$ and mean entropy in $[l,r]$, so $\mathbb E D(x,y)\ge0$. By the [joint comparison](../../) the left side of SZ (3.8) is at least $z$. We use the minimum certified corner value, with entropy rounded down in terms with nonnegative net coefficient. The reported rate is $z/r$.

This handles all of M together with two earlier calculations. For $e\le .575$ use the [75 original intervals](../../checked.txt) with rate at least $.00004516119$. For $.5775\le e\le .58$ use the five [second-interval posterior groups](../checked.txt) with rate at least $.00004581646$.

## 2. Keeping the score difference on R

For every row $a$ of an R table, let $z_a$ denote its certified lower score after the prescribed mixing, $r_a$ its upper entropy endpoint. Include the two changed R1 intervals above. For table R$j$ compute
$$
                   d_j=\min_{a\in\mathrm{R}j}(z_a-\rho r_a).
$$
This lower-bounds the left side of SZ (3.8) minus $\rho e_i$ whenever the table is used. Each $d_j$ is a constant independent of the clock and the other coordinates. In particular even if the choice of ordinary index depends on other clocks, taking the lesser of its two possible surpluses is valid.

The probabilities from SZ §3 are $.80$ late, $.05$ at early zero, $.10$ at early half and $.05$ at early one. Hence the expected surplus at every coordinate in R is at least
$$
       \frac{16d_1+\min(d_2,d_3)+2\min(d_6,d_7)+\min(d_4,d_5)}{20}>0 .
$$
The [core replay](checked.txt) checks positivity using the original rational scores for all unchanged rows. This avoids any assumption about the conditional entropy as a function of clock time. The costs in SZ (3.7) and the exchange of mask costs between early and late clocks remain unchanged. Summing now proves (2.3) at the new rate.

## 3. Global conclusion

Repeat the [tail proof](../tail/#3-recovering-the-margin-inside-a-moment-band) with $\rho=.00004515$, using $\Delta=\rho-.000002$ and
$$
 C=2(1.515)s-B-1+\gamma(.1316)-\rho=.05654725 .
$$
The [replay](tail.txt) uses the same subdivisions and price functions. It accepts 198 whole bands and refines the other 439. The small-end reserve $.00005$ still suffices. This proves SZ (2.4).

Thus for uniform union-closed inputs within each label at pooled cap $.4042$, with $L$ the conditional input entropy, $Z$ the independent union entropy given both labels and $J$ the mean log product size, [cancellation of the shift terms](../tail/#6-global-conclusion) gives
$$
 (1+\delta)L\le (1-\nu)J+\nu Z,\qquad
 \delta=\frac{\rho}{1.389}=\frac{301}{9260000},
 \qquad \nu=\frac{889}{1389}.
$$
For a family of size $m>1$ use it with probability $t=\min(1,.4042/p_*)$ and the empty-set singleton otherwise. Then $L=t\ln m$ and $Z\le J=(2-t)L$, so $t\le1-\delta$. This gives the claimed bound. A single row with nonempty union has $p_*=1$.

## 4. Replay

Follow the [previous replay](../tail/#7-replay) including the pinned archive, all earlier checks and the original template comparisons. Use the same precautions for third-party code. From this directory with the same absolute archive path run

~~~sh
set -euo pipefail
python3 -IBS check.py "$archive" | diff -u checked.txt -
python3 -IBS tail.py "$archive" | diff -u tail.txt -
~~~

The three lines of the coefficient file follow the table in §1, each with the three blocks $G,A,C$. Linear programming found the coefficients. The proof checks them by rational arithmetic. The tail script reuses the earlier verifier with the new rate. Neither script verifies the mathematical reductions.
