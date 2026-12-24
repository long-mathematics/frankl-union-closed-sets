# Posterior bands and random order in the frequency bound

Computer-assisted research draft · 23 December 2026 · [Improved bound above 0.40421188772](tail/) · [Joint comparison](../README.md) · [Moment argument](../../README.md) · [Research log](../../../../ongoing.md)

We obtain the following proposed global bound for the largest point frequency in any finite union-closed family of distinct sets with nonempty union.
$$
 \boxed{\displaystyle p_*\ge\frac{319461404097}{790335037970}>0.40421009919.}
$$
This gains more than $0.00000321131$ over the [preceding fraction](../README.md). The numerical checks are reproducible. The argument, including the labelled extension of [Shao and Zhou, v1](https://aixiv.online/html/2612.04396v1) (SZ), needs independent review. The unrestricted $0.425$ goal and Frankl's conjecture remain open.

Two choices matter here. First, we choose the comparison of ordinary forecasts according to the average uncertainty *after* the tail has been shifted. This allows different estimates in cases that previously shared a single bound. Second, the earliest coordinates in the random order have more conditional entropy on average. This allows us to use much of the excess in the early comparisons.

Use the [earlier notation and equalization](../../README.md). Entropies are in nats. In particular $p=.4042$, $s=.5958$, $B=.765$, $\gamma=.124$ and $w=1-\gamma/.13626373627$. We retain the original SZ resampling weights and the verified ten-atom comparisons throughout.

## 1. A choice before sampling

Fix a middle coordinate $i$ and the order. Let $Q$ denote the ordinary forecast of omission and $y$ the forecast after also conditioning on the shift label. With $u(y)=\min(y,1-y)$, use
$$
 e=\mathbb E h(Q),\qquad b=\mathbb E u(y).
$$
Both are numbers determined before any row is sampled. In particular the comparison may depend on $b$ without revealing any actual shift label to the resampling experiment.

For $.57544\le e\le .58$ we use two entropy intervals cut at $.5775$, with marked sheet M-b05 and unmarked sheet plain-s07. For each entropy interval take five cases in $b$ with endpoints
$$
 0,\quad .30,\quad .305,\quad .31,\quad .315,\quad p.
$$
At a tie take the earlier applicable interval. In each case we give a piecewise linear function $W$ on knots $0,1/2,t,1$ with $t=.67$. We verify two shape conditions.

* $W$ is concave on $[0,t]$ and affine on $[t,1]$.
* $W$ is convex on each side of $1/2$.

These conditions serve different purposes in passing between the two forecast laws. In particular we need no sign assumption on $W$.

### Shifted forecasts

We spell out the changes to the common-mask argument of SZ §4. Use their $\theta=.42,\lambda=.3102026,\eta=.03$ and common-mask coefficient $a=.255$. Round $y$ to the SZ posterior grid with its mean preserved. Given the ordinary second-row prefix including its initial label, let $\pi$ be the law of the rounded value $\zeta$. Then $q=\mathbb E_\pi\zeta=Q$ and $u_\pi=\mathbb E_\pi u(\zeta)$ has mean $b$. Let $\bar h$ be the upper entropy values from the midpoint tangents of SZ.

Keep the 30 original posterior bands, taking the upper end of the last to be $p$, except that $[.30,.315]$ is split into the three displayed subintervals. In these three use the tangent
$$
 T_z(b)=-p\ln z-b\ln(1-z),\qquad z=p/(p+b_*)
$$
with $b_*$ the midpoint of the subinterval. For the first entropy interval and $[.30,.305]$ use its left endpoint instead. These are upper bounds on $J(p,b)$ by the variational definition in SZ.

For each band $[l,r]$ split the simplex of laws at $q=t$. Its vertices are point masses and two-point laws straddling $t$ with mean $t$. Indeed, three positive weights admit a perturbation preserving both mass and mean, and away from the dividing plane two positive weights suffice to perturb. At each vertex choose one verified plane
$$
 \mathbb E_\pi\Psi_\zeta(v,\beta)\ge k+Dv-L\beta,\qquad D\ge0,
$$
using SZ (4.1) with no exchange term. For a two-point law use the weighted single-node planes if they suffice at both ends, and otherwise check the mixed plane from the original M.cm. The same plane is used at both ends. With $r_0(b)=2s-2\eta-\theta-\lambda-a(s-b)$ the endpoint tests at $d=l,r$ are
$$
 k+Ds-Ld-\lambda T_z(d)-r_0(d)\mathbb E_\pi\bar h(\zeta)+W(q)
 \ \ge\ n_d(u_\pi-d)+w_d(q-s),
 \qquad n_l\ge n_r,\quad w_d\ge0 .
$$
Here $r_0\ge0$ is also checked. For the unsplit bands $T_z$ uses the original parameter.

To see why this gives $\widehat K_i\le\mathbb E W(Q)$, interpolate the endpoint tests at the true $b$. Against the conditional law in SZ (3.3) the plane expectation is $k+Ds-Lb$. That law is common to all rounded second-row values given the ordinary prefix. Replacing the plane by the expectation of $\Psi$ therefore makes its contribution linear in $\pi$. The resulting left side less the right side is concave on either piece of the simplex by the first shape condition. The tests extend to the actual $\pi$. Averaging leaves a nonnegative contribution $(b-l)(r-b)(n_l-n_r)/(r-l)$ from the two $n$ terms. The $w_d$ terms have mean zero by equalization. Now use the rounding and tangent bounds of SZ (4.2). This proves the claimed cost bound.

### Ordinary forecasts

Apply the [joint comparison](../README.md) with $T=\gamma W$, using the price just proved in each case. The second shape condition makes the negative price concave separately within every cell. The common refinement has 108 knots. Each of the ten cases checks all 23,112 corners with the original vectors and offsets. The smallest resulting rate exceeds $.00004099$. We use $.00004085$.

### The preceding interval

The [previous replay](../checked.txt) gives more than $.00004516$ on the 75 middle intervals up to $.575$. For the extension from $.575$ to $h_* = .57544$, keep the last marked row of M-b042, including its original common mask. The mark is chosen by this extended interval before sampling. In the notation of the joint comparison the original multiplier
$$
 D(x,y)=g(x)(y-s)+A(x)(h(y)-l)+C(x)(.575-h(y))
$$
can have negative expectation. Its expectation is still at least $-(h_*-.575)\mathbb E C(Q)$ by independence. We check
$$
 C(x)\le .032(1-x)+.075h(x)
$$
at all 58 knots. Linear interpolation and concavity give the same inequality between knots. Hence if $z$ is the original marked corner lower bound, the comparison after mixing is at least
$$
 (1-w)\{z-(h_*-.575)(.032p+.075h_*)\}+w v_0 ,
$$
where $v_0$ is the minimum original plain price on the extension. The cost coefficient is unchanged because $(1-w)\gamma_m=\gamma$. This gives a rate above $.00004649$. Thus all middle coordinates now have rate at least $.00004085$.

## 2. Using the order on the remaining core

For late coordinates of $R$ the first interval $[.58,.5825]$ uses the same joint calculation with sheets R1-b05 and plain-s07. Keep the original SZ (4.6) price on this interval, a maximum of affine functions on each half, with no $G$ term. The [new multipliers](late.txt) yield a rate above $.00003147$. The other 30 late intervals give more than $.00003984$ in the original tests.

The table below gives lower bounds in units of $10^{-6}$ for the rate in SZ (3.8). At each early node use the lower of its two [certified table rates](../../margins.txt), regardless of which ordinary index minimizes the cost.

| Node | Table | Probability | Lower rate |
|---|---|---:|---:|
| Late | R1 | .80 | 31.46 |
| Early 0 | R2, R3 | .05 | 148.31 |
| Early 1/2 | R6, R7 | .10 | 42.05 |
| Early 1 | R4, R5 | .05 | 81.29 |

For a fixed $i\in R$ let $f(t)$ be the mean ordinary entropy $e_i$ conditional on its own clock reading $t$. Couple the other clocks identically as $t$ varies. The conditioning set can only grow, so $f$ is nonincreasing. Let $r(t)$ be the mean table lower rate conditional on this clock. Interpolation between early nodes uses probabilities determined by $t$ alone. Consequently the expected local contribution from the rates is at least $\int_0^1 r(t) f(t)\,dt$.

The mean rate $\bar r$ is $40.853$ in the table units, using the integrated probabilities of SZ §3. Every early entry exceeds it and the late entry is smaller. Thus
$$
 \int_0^1(r(t)-\bar r)f(t)\,dt
 =\int_0^1(r(t)-\bar r)(f(t)-f(1/5))\,dt\ge0.
$$
This argument requires no ordering among the early rates. More generally the same conclusion holds whenever the cumulative integral of the centered rate is nonnegative at every cutoff, by integrating against the decreasing function. We use the weaker common rate $.00004085$ after averaging. The original SZ clock costs and their cancellations are unchanged.

## 3. Final constants

In the [moment argument](../../README.md) take $r_M=r_R=.00004085$. For the tail use the same 637 bands, with reserve $\rho=.000002$. Below them increase the small-end reserve to $.00005$. The verifier repeats the two tests on $C_*$ and the remaining small-end inequalities. Use the common product bound $u_i\ge .964024e_i$ and put
$$
 \alpha=\frac{.00004085-\rho}{.1916+.035976}
        =\frac{777}{4551520}<.000332 .
$$
Then $\rho+.1916\alpha=.00004085-.035976\alpha$. This is also smaller than $.00005-.035976\alpha$, so the small end covers the required moment term. The labelled conclusion at pooled cap $.4042$ is
$$
 (1+\delta)L\le(1-\nu)J+\nu Z,\qquad
 \delta=\frac{1974703}{79035478500},\qquad \nu=\frac{101176957}{158070957}.
$$
Indeed $\delta=(\rho+.1916\alpha)/(1.389+\alpha)$ and $\nu=1-.5/(1.389+\alpha)$. Here $L$ is mean log family size, $J$ mean log size of the pairwise union product, and $Z$ the independent union entropy given both labels. The [empty-label argument](../README.md) gives $p_*\ge .4042/(1-\delta)$, as claimed.

## 4. Verification

Run the [parent replay](../README.md#replay), including the [earlier tests](../../replay.md) of the pinned SZ archive. In this directory use the same archive and precautions.

~~~sh
set -eu
out=$(mktemp)
python3 -IBS check.py "$archive" > "$out"
diff -u checked.txt "$out"
~~~

The [supplementary checker](check.py) uses the parent's sheet reader and the same SHA-256 guard. Each line of [witness.txt](witness.txt) contains, in units of $10^{-11}$, four price values, then $(n_l,w_l,n_r,w_r)$ for each band in its group, then the three blocks of 108 ordinary multipliers $g,A,C$. The lines run through the five groups in order for each successive entropy interval. The [late witness](late.txt) contains just the three ordinary blocks. Linear programming was used to find the witnesses. Only the checks of the resulting rational inequalities matter.

The [recorded output](checked.txt) includes the extension, ten middle comparisons and the first late comparison. The latter eleven comparisons cover $11\cdot23112=254232$ corners. The posterior checks include both endpoints of every band with a common plane at each vertex. The other middle rates, early rates, tail bands and ten-atom tests are inputs from the parent replays. The mathematical deductions are separate from the numerical verification.
