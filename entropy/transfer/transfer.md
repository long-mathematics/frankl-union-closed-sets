# A change of input law for the 122-stage entropy certificate

This argument uses the componentwise numerical comparisons in [Asaka Astronage, *A strict 38.50905% frequency bound for union-closed families*, v1, 4 December 2026](https://hexagonmath.org/pdf/2612.00374v1), especially Lemma 5.1. We denote this paper by [A]. Its theorem for the uniform law alone would be insufficient. The transfer to other laws and the consequences below are research arguments and have no Lean verification here. All logarithms are natural.

Let $\mathcal F$ be a finite union-closed family with a nonempty member. Let $m=|\mathcal F|$, and let $n$ count distinct nonzero incidence columns. We may keep just one representative of each, without changing the number of members or the largest frequency. Put
```math
\begin{gathered} P=.3850905,\qquad \lambda_0=90002082342,\quad A_0=110686260904,\quad K=725000,\\[0pt]
 \lambda=\lambda_0+K,\quad A=A_0+K,\quad \eta=\frac{176400}{A+176400},\quad
 Q=\frac P{1-\eta}=.385091113712295\ldots.\end{gathered}
```

Subject to the external numerical inputs stated below, we obtain the following consequences.

* The largest frequency is strictly greater than $Q$.
* For $H=\ln m\ge90$, it is strictly greater than $Q+.075\ln H/H$.
* In a counterexample let $E$ be the residual family obtained by deleting the full union and the $n$ maximal avoiding rows. For $H=\ln|E|\ge90$, the largest frequency in $E$ exceeds $Q+.075\ln H/H$. Therefore
```math
m>\left(1+\frac{1}{1-2Q-.15\ln H/H}\right)n+1 .
```
Combining with the finite residual bound $m>6n+1$ for $\ln|E|\le90$ in the [coordinate deletion paper](../deletion/frankl_general.pdf) gives, for every counterexample,
```math
m>\left(1+\frac1{1-2Q}\right)n+1
 = (5.351273571202\ldots)n+1 .
```
These statements need no conditions on the numbers of edges in individual directions.

## 1. Transfer

Let $\mathcal G$ be any nonempty finite union-closed family. Let $U$ be uniform on $\mathcal G$ and let $\rho$ be any law supported in $\mathcal G$ with largest occurrence marginal at most $P$. Write $\Delta=D(\rho\Vert U)=\ln|\mathcal G|-\mathcal H(\rho)$, using $\mathcal H$ for entropy, and let $D_0=D(\rho\vee\rho\Vert U)$, where the two inputs are independent.

**Transfer inequality.**
```math
\lambda D_0+176400\,\mathcal H(\rho)\le A\Delta. \tag{T}
```

To derive this, apply the construction of [A, §§2–5] with the one-sided input law $\rho$. In [A] the bits are absences except in the insertion argument. Here $n_H,n_M,E_L$ denote the numbers of high and middle bits and total entropy of low bits. The three groups are determined anew by conditional entropies under $\rho$. We detail the dependence on the law, since several protocols are summed with different prices.

1. For a fixed reading order and any coupling of $\rho$ with itself, the sum of expected binary output entropies conditional on the two histories is at most the entropy of the actual union. Thus output minus input in [A, (1)] is at most $\Delta$ for a full protocol. For the independent protocol it is at most $\Delta-D_0$. These bounds use union closure of $\mathcal G$. The right side in the entropy identity [A, (2)] becomes $\mathcal H(\rho)$.
2. For each fixed cut, sample a common prefix $K$ according to $\rho$ and couple the two continuations with the required conditional marginals. The output has exactly the same prefix. Adding $\mathcal H(K)$ to the expected conditional output entropy gives the full output entropy, at most $\ln|\mathcal G|$. Adding the same amount to the expected input suffix entropy gives $\mathcal H(\rho)$. Thus the averaged suffix budget increases by at most $\Delta$ per cut, including cuts averaged over a stage. This does not require a common upper bound on the individual fibre deficits.
3. In [A, §3.1], take $S$ to be the full projection of $\mathcal G$ and $T$ the projection of the $\rho$ sample. One may insert into an absent position whenever a positive-probability trace differs there alone. The simultaneous insertion proof in [A, Lemma 3.1] still works because every union of such traces belongs to $S$, including when the union has zero probability under the original input. Equivalently one can use all positions addable in $S$, which can only increase the gain for nonnegative biases. For the smaller collection the conditional addability formula $Q_u-\mathbb E[\mathbf1_{Q_t=1}\mid K_u]$ remains exact. Now
```math
\ln |S|-\mathcal H(T)
 \le \mathcal H(\rho)-\mathcal H(T)+\Delta.
```
The first difference is the unread entropy. Consequently [A, (5)] and each averaged capped insertion inequality acquire at most one additive $\Delta$.
4. All remaining inequalities apply to the new one-sided laws without extra cost. In detail, the group input ranges follow from monotonicity under conditioning. The transition construction and [A, Lemma 2.1] preserve the chosen marginals and covariance bounds by conditional expectation. Only positive-mass histories are needed. Independent rounding, conditional Jensen, the martingale property and same-stage monotonicities use the conditional rates under this law. The auxiliary products still have the same first and product moments in every high stage for each coordinate. The mean absence bound is $1-P$, so [A, (11)] and the low comparison [A, Lemma 4.1] hold, including after recombination of the prefix fibres. The identity for the sum of the three input entropies is used with $\mathcal H(\rho)$ throughout. The final column argument [A, (13)–(15)] is unnormalized and has no separate cost for the input-file equality named “entropy”.

The only multipliers charged for these changes are the following raw sums from [A, Table 2 and (14)].

| Protocol | JSON identifiers | Total price | Increase in upper bound |
|---|---|---:|---|
| Independent | meshUcurve | 90002082342 | price times $(\Delta-D_0)$ |
| Spectral | mesh | 9997917658 | price times $\Delta$ |
| Shared-prefix cuts | affineBudget, insideBudget | 10260782439 | price times $\Delta$ |
| Insertion | adaptiveCharge | 425478465 | price times $\Delta$ |

The 8,886 tail entries supply lower bounds inside the 79 cut budgets. The two middle-kernel prices sum to the same total cut price. They incur no further charge, as explained in [A, proof of Lemma 5.1, pp. 9–10]. The low blend compares two lower bounds on the same scalar quantity. Hence the zero on the right of [A, (13)] is replaced by $A_0\Delta-\lambda_0 D_0$. The lower estimates on its left remain unchanged. Specifically we use the external componentwise table bounds, kernel and interpolation comparisons, price groupings and column sums of [A, Lemma 5.1], together with its low estimate. Retain the nonnegative term $B_V V$ in [A, (14)], where $B_V=10260782439-8530124712=1730657727$ and $V$ is the sum over low coordinates of the positive parts of $L_1(2s e_i-U_i)$, with $s=1-P$ and $L_1$ as in [A, Lemma 4.1]. The coefficient of the sum $U_L=\sum U_i$ in (14) is nonpositive. Substituting $U_L=2 E_L$ as in [A] thus gives a lower bound $9998 E_L+B_V V$. After integration of (15), the two raw floors are $14666333$ summed over the 122 high columns and $120776$ in the middle column. Debiting $64$ per column and using [A, (14)] gives
```math
\frac{14658525}{122}n_H+120712n_M+9998 E_L+B_V V
 \le A_0\Delta-\lambda_0 D_0.
```

**Using the independent output a second time.** Put $`H_*=\mathcal H(\rho)-E_L`$. In the chain rule for two independent samples, conditioning each union bit on both input histories gives the lower bound $`U_i`$ from [A, Lemma 4.1] at each low position. For all other positions, [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689) gives at least $`s e_i/.61804>.9949 e_i`$ whenever the input entropy $`e_i`$ is positive. Indeed their scalar comparison is
```math
h(xy)\ge\frac{1+\sqrt5}{4}\big(yh(x)+xh(y)\big)
```
for binary entropy $`h`$ and conditional absence probabilities $`x,y`$. Take independent histories of mean absence at least $`s`$ and sum. By definition $`U_L\ge 2s E_L-V/L_1`$. Hence
```math
\ln|\mathcal G|-D_0\ge .9949 H_*+2s E_L-V/L_1,
 \qquad
 D_0-.0051 H_*+.229819 E_L-V/L_1\le\Delta.
```
Multiply the last inequality by $`K`$ and add it to the priced comparison. Since conditioning can only lower entropy, $`H_*\le(n_H+n_M)h(P)<.667(n_H+n_M)`$ when the count is positive. Indeed $-\ln P<.95428$ and $-\ln(1-P)<.48629$. Thus the coefficient on $H_*$ is at least
```math
\frac{14658525}{122\cdot .667}-.0051K>176400.
```
Also $9998+.229819K>176400$ and $B_V-K/L_1>0$. Dropping the surplus gives (T).

## 2. Uniform consequence

First include the empty set in $\mathcal F$, adjoining it if necessary. This only decreases occurrence frequencies. If the largest uniform frequency in this enlarged family were at most $Q$, then $\rho=(1-\eta)U+\eta\delta_{\varnothing}$ would have all occurrence probabilities at most $P$. By strict concavity,
```math
\mathcal H(\rho)>(1-\eta)\ln|\mathcal G|,\qquad
 \Delta<\eta\ln|\mathcal G|,
 \qquad \mathcal G=\mathcal F\cup\{\varnothing\}.
```
This contradicts (T), since $176400(1-\eta)=A\eta$.

## 3. Full and residual families

For the full case put $E=\mathcal F$. For the residual case assume a counterexample and use the stated deletion. In both cases put
```math
N=|E|,\quad H=\ln N\ge90,\quad \ell=\ln H,\quad
 \delta=.075\ell/H,\quad q=Q+\delta<.389,\quad
 \mathcal G=\mathcal F\cup\{\varnothing\}.
```
Write $R=(|\mathcal G|-N)/N$, $r=\ln(1+R)$. Suppose for contradiction the uniform law $U_E$ on $E$ has largest marginal at most $q$.

Order incidence columns by their supports in $\mathcal F$. Each column is dominated by a maximal one. For a residual family, each maximal column occurs in exactly $n$ of the deleted rows. Indeed the maximal avoiding row $M_i$ omits just those columns dominated by $i$. The $M_i$ are distinct by separation. The total frequency count of any maximal column is at most $(m-1)/2$, so its count in $E$ is at most $(N-n)/2$. In either case, for any $p$ no larger than the largest uniform frequency on $E$ we have
```math
R\le 1-2p+2e^{-H}.
```

For $L>0$ choose weights $w$ in the probability simplex on the maximal columns to minimize $\mathbb E_{U_E}\exp(-L S)$, where $S(B)=\sum_{i\in B}w_i$. Tilt $U_E$ by $\exp(-LS)$ to obtain $\nu$. Put $p=\mathbb E_\nu S$, $x=S-p$, $d=D(\nu\Vert U_E)$. Directional differentiation towards each simplex vertex gives marginal at most $p$ there, with equality at each positive weight. Domination extends the bound to all columns. Consequently
```math
\nu/U_E=e^{d-Lx},\qquad
 0\le d\le L\mathbb E_{U_E}x\le L(q-p).
```
The second inequality follows by reversing the divergence. The maximal marginal $p$ is continuous in $L>0$. Indeed strict convexity in the vector of scores on $E$ gives a unique minimizing score vector there. Compactness of the simplex and continuity of the objective then give continuity of this vector, hence of the tilted law and its largest marginal.

Select $`30\le L\le L_*:=1.5 H/\ell`$ as follows. At $`30`$ stop if $`p\le Q`$. Otherwise stop at any crossing $`p=Q`$, or take $`L_*`$ if there is none. Since $\ell>4.49$ and $H\ge90$, $`L_*\ge30`$. At $`L>30`$ we have $`p\ge Q`$ and $`d\le L_*\delta=.1125`$.

In all cases $p>.376$. Only $L=30$ needs proof. By the independent union entropy comparison of [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689) applied by the chain rule to $\nu$, with $c=.38196$, $u=1-c$, one has
```math
H+r\ge (1-p)(H-d)/u,\qquad
 0\le H(p-c)+(1-p)d+ur.
```
For $p\le.37$, the last right side is at most $90(p-c)+30(.389-p)+.7u$, which is negative even at $.37$. Now $p>.37$ gives $r<.233$. If $p\le.376$, the upper bound $90(p-c)+.63\cdot30(.389-p)+.233u$ is again negative. Hence $R<.249$ and $r<.223$.

## 4. A test on the diluted tilt

Let $\epsilon=\max(\eta,1-P/p)$, $\rho=(1-\epsilon)\nu+\epsilon\delta_{\varnothing}$, $y=(1-\epsilon)p\le P$. For independent $X,X'$ of law $\rho$, write $Z=X\cup X'$. From (T), using $\mathcal H(\rho)\ge(1-\epsilon)(H-d)$, we have
```math
D_0-r\le 1.23\big(d+(\epsilon-\eta)H\big)+.23r. \tag{U}
```
Indeed $(A+176400)/\lambda<1.23$ and $\ln|\mathcal G|=H+r$.

Use $f=t\min(x,p)$ except on members of $\mathcal G\setminus E$ with score at least $.99$, where $f=-2$. At most 101 members of $\mathcal G\setminus E$ have lower score. These are possibly the empty set and the rows $M_i$ with $w_i>.01$. By relative entropy,
```math
D_0-r\ge\mathbb E f(Z)-\ln B,\qquad B=N^{-1}\sum_{B'\in\mathcal G}e^{f(B')}.
```
For $t>0$ we have
```math
\begin{aligned}
 B&\le1+\left(t+\frac{e^{tp}-1-tp}{p-1/L}\right)(q-p)
       +R e^{-2}+101e^{tp-H},\\[0pt]
 \mathbb E f(Z)&\ge t\left(2y-y^2-p-2e^{d-1}/L\right)-.002(tp+2).
 \end{aligned} \tag{V}
```
For the first, the ratio of $e^{tx}-1-tx$ to $e^{-Lx}-1+Lx$ increases with $x$ by the integral remainder for the exponential. Use the ratio at $p$ for $x\le p$ and monotonicity of the upper bound beyond $p$. Average using $\mathbb E_{U_E}e^{-Lx}=e^{-d}\le1$ and $\mathbb E_{U_E} x\le q-p$. For the second, all positive-weight marginals equal $y$ under $\rho$. The loss from clipping $x(Z)$ at $p$ is at most $`x(X)_++x(X')_+`$ since $S$ is subadditive. We have $\mathbb E_\rho e^{Lx}\le e^d$ and $a_+\le e^{a-1}$. Finally
```math
\Pr(S(Z)\ge.99)\le e^{2d-L(.99-2p)}
 \le e^{-30(.99-2\cdot.389)}<.002.
```

If $p\le Q$ then $\epsilon=\eta$, $q-p<.013$ and $d\le.39$ by the choice of $L$. Use $t=5$. In (V) the fraction is below $13$ since $e^{5Q}<7$. The last two terms in the first line are below $.035$ and $.001$. Thus $\ln B<.27$. The clipping loss inside parentheses is below $.037$, and $2y-y^2-p\ge p(1-p)-2\eta$, so $\mathbb E f(Z)>.97$. These estimates give $D_0-r>.70$, whereas (U) gives less than $.54$.

If $p>Q$ then $L=L_*$, $d\le.1125$, $q-p<\delta$, $y=P$, and $\epsilon-\eta\le\delta/P$. Use $t=1.8\ell$. Since $tp<.71\ell$, the two contributions to the first increment in (V) are at most
```math
1.8\cdot.075\ell^2/H<.032,\qquad
 2.85\cdot.075\ell H^{-.29}<.263.
```
Both bounds decrease for $H\ge90$. The remaining terms are less than $.035$ and $.001$, so $\ln B<.332$. The clipping loss is below $.028$, giving $\mathbb E f(Z)>.204t-.004$. Thus
```math
D_0-r>.204\cdot1.8\ell-.336,\qquad D_0-r<.19+.24\ell
```
by (U). This contradicts $\ell>4.49$. This proves the frequency bounds. The linear conclusions follow from the residual maximum being at most $(N-n)/(2N)$.

## Reproduction and scope

The companion script `verify_prices.py` checks the elementary rational and exponential estimates by exact arithmetic. To check the price inventory too, supply the file `certificate/clock0905.json.gz` from the [external repository at the pinned commit](https://github.com/Asaka-Astronage/frankl-3850905/tree/67375c795007517d947ea4bf97e092bfc8dc4fb9), as specified in [A, §6].

```sh
python verify_prices.py /path/to/frankl-3850905/certificate/clock0905.json.gz
```

The script checks the SHA-256 of the decompressed file and sums the raw prices. It does not replay the external kernel, interpolation, or column checks. The external paper reports the status of its Lean proof and its review on pp. 12–13. Its public Lean theorem concerns uniform inputs. The nonuniform transfer above requires independent mathematical review.
