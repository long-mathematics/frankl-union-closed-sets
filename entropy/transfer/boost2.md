# A stronger transfer by pricing marginal changes one stage at a time

This note strengthens Section 1 of the [transfer argument](transfer.md) and updates its constants. It uses the same external numerical input [A], including the componentwise comparisons in [A, Lemma 5.1] and the one-variable estimate [A, (8)]. For the change of the marginal threshold compare [A, §5.1]. The new price envelopes and parameter choices are checked in `verify_boost2.py`. Its input is the unmodified `certificate/clock0905.json.gz` at [the pinned revision](https://github.com/Asaka-Astronage/frankl-3850905/tree/67375c795007517d947ea4bf97e092bfc8dc4fb9). It does not verify the original componentwise comparisons or replay Lean.

Take
```math
p_0=.3850905,\qquad \xi=.00000106,\qquad P=p_0+\xi=.38509156,
 \qquad s=1-P,\qquad s_0=1-p_0.
```
Keep the input law, protocol budgets and notation $D_0,\Delta,n_H,n_M,E_L$ from the transfer argument, now assuming every occurrence probability at most $P$. Use
```math
\begin{gathered}
 \lambda_0=90002082342,\quad A_0=110686260904,\quad K=800000,\\[0pt]
 \lambda=\lambda_0+K=90002882342,\quad A=A_0+K=110687060904.
 \end{gathered}
```
The strengthened transfer inequality is
```math
\lambda D_0+900\,\mathcal H(\rho)\le A\Delta. \tag{T'}
```
The larger admissible frequency cap compensates for the smaller entropy coefficient.

## Cost of changing the marginal threshold in each column

The certificate's local upper-bound multiplier for the first of [A, (11)] at stage $b$ and node $x$ is $u_{b0}(x)$, from prices keyed by $(\mathrm{row},b,i,0)$ where node $i$ is $x$. Missing prices are zero. Leave the kernel tables and their local inequalities in [A, (15)] at the original parameter $s_0$. For each one-sided rounded rate distribution $\mu$ of mean at least $s$, the symmetrized term for that local test integrates under $\mu\otimes\mu$ to
```math
(s_0-\mathbb E_\mu x)\mathbb E_\mu u_{b0}(x)
 \le \xi\mathbb E_\mu u_{b0}(x).
```
All the other local inequalities and moment cancellations remain unchanged.

For each of the 122 high stages put
```math
W_b=\min_{j=0,1,\ldots,200}\max_{x\text{ a node}}
 \{u_{b0}(x)+10^9 j(x-s)\}.
```
Every inner maximum is at least $\mathbb E_\mu u_{b0}(x)$ because $j\ge0$ and $\mathbb E_\mu x\ge s$. The integer sum is
```math
\sum_{b<122} W_b=13424770800501<122\cdot110040000000.
```
Each high column has mass $n_H/122$. For the middle column, direct nodewise checks give $u_{122,0}(x)\le10^9(20+500x(1-x))$. Binary entropy satisfies $h(x)\ge2.5x(1-x)$, since $-\ln x\ge2(1-x)/(1+x)$ and $1/(1+x)+1/(2-x)\ge4/3$. Rounding to neighboring nodes preserves the mean and cannot increase expected entropy by concavity. Thus $\mathbb E_\mu h(x)\le.38$ in this column, which has mass $n_M$. The total cost is at most
```math
\xi(110040000000 n_H+96000000000 n_M).
```
As in [A, §5.1], this addresses the only threshold-dependent local term in the high and middle calculations.

## A common guarantee in the low group

In the proof of [A, Lemma 4.1], use $t=3.2$, $r=1.2$ for both covariance control levels $\theta=1,.53$. To justify this choice, keep all pointwise functions and $a=.115,b=.37,M=2.03,C=2.46,w=.09$ fixed. The only steps involving the selected parameters and the marginal bound are the estimates for $\beta=(s-Cw)/M$, the use of $0\le t\mathbb E f\le tMw\le1$ and the completion of the square in [A, p. 8]. Here $s>Cw$, $tMw<1$, and
```math
r^2<1+2t(s-Cw)/M-t^2\theta/(4M^2)
```
for both $\theta$. Thus [A, (6)] follows with the same $L=(a/r+b)^{-2}$ for both levels. The guarantees are applied after recombining shared-prefix fibres. If $U_L=\sum_{i\text{ low}}U_i$ is the independent output lower bound from [A, Lemma 4.1], both the spectral and all cut protocols therefore have low output lower bound
```math
V=\sum_{i\text{ low}}\max\{0,L(2s e_i-U_i)\}\ge\max\{0,L(2sE_L-U_L)\}.
```

For clarity, the terms corresponding to the low part of [A, (14)] are now obtained directly from the budgets. They are
```math
S=\lambda_0 U_L+ (9997917658+10260782439)V-A_0 E_L.
```
The independent, spectral and cut comparisons subtract their respective input prices times $E_L$, and insertion charges another $425478465 E_L$. The low-only blend comparison can be omitted, as it has no high or middle contribution. In particular $S$ follows by pricing the actual lower bounds even though [A, (14)] uses a different spectral guarantee. The unchanged high and middle comparisons, allowing the marginal cost above, give
```math
\left(\frac{14658525}{122}-110040000000\xi\right)n_H
 +(120712-96000000000\xi)n_M+ S+\lambda_0 D_0
 \le A_0\Delta. \tag{1}
```

## Combining with the independent comparison

Write $`H_*=\mathcal H(\rho)-E_L`$. By the scalar inequality of Chase and Lovett and the chain rule, the independent output entropy is at least $`.9949 H_*+U_L`$ because $s/.61804>.9949$. This gives
```math
D_0-.0051 H_*+U_L-E_L\le\Delta.
```
Multiply by $`K`$ and add to (1). Since $`(9997917658+10260782439)L\ge\lambda`$, the low contribution satisfies
```math
S+K(U_L-E_L)
 \ge (2s\lambda-A)E_L\ge900 E_L.
```
The last comparison is strict for $`E_L>0`$, with equality when $`E_L=0`$. In fact $`2s\lambda-A=3048.84553296`$. For the two remaining coefficients use $`H_*\le.694(n_H+n_M)`$. After subtracting $.0051K\cdot.694$ the coefficients are at least $2067669/3050$ and $403012/25$, respectively. Both exceed $900\cdot.694$. This proves (T').

## Consequences

Use $\eta=900/(A+900)$ and
```math
Q=\frac{P}{1-\eta}=\frac{12685908720809159}{32942577650000000}
 =.38509156313119\ldots.
```
The dilution, tilt and test-function proofs are unchanged after substituting $900$ for the old floor, since $(A+900)/\lambda<1.23$, $\eta<.000002$, $P>.3850905$ and $Q<.385092$. In particular, the unconditional-in-size linear coefficient under these external numerical assumptions becomes
```math
1+\frac1{1-2Q}=\frac{20256668929190841}{3785380104190841}=5.3512905894878\ldots.
```

The rounding of the floors permits $950$ in place of $900$ throughout (T'), since $.694\cdot950<2067669/3050$ and the other two comparisons have larger margins. The same proof gives the still stronger
```math
Q_{950}=\frac{76115452359238129}{197655465900000000}>.3850915633,
 \qquad 1+\frac1{1-2Q_{950}}>5.351290596 .
```
The finite correction $.075\ln H/H$ remains valid with $Q_{950}$ because the same three strict comparisons for $\eta,Q,(A+950)/\lambda$ continue to hold. We use the more conservative floor 900 in the separate Cartesian-power calculation below to illustrate a general method.
