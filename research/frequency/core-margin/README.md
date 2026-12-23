# A global frequency bound above 0.40420516155

Computer-assisted research draft for independent review · 14 December 2026 · [Joint comparison](joint/) · [Improved bound above 0.40421009919](joint/bands/) · [Verification](replay.md) · [Projection consequences](projections.md) · [Research log](../../ongoing.md)

For every finite union-closed family of distinct sets with nonempty union, the proposed bound on maximum point frequency is
$$
 \boxed{\displaystyle p_* \ \ge\ b=\frac{2126275533073}{5260386890946}
                         >0.40420516155.}
$$
This gains more than $0.00000457954$ over the fraction in [Weizhi Shao and Yuxuan Zhou, *A frequency bound above 0.4042 for union-closed families*, v1](https://aixiv.online/html/2612.04396v1) (SZ). We use their mathematical argument through the local inequalities and their [numerical certificate](https://github.com/Puniru01/frankl-4042/tree/89ce975f63f5c2d6680535bca9ca1281b4c7088a). The numerical checks have been replayed. The mathematical deductions, including the use of arbitrary initial labels, require independent review. The unrestricted 0.425 target and Frankl's conjecture remain open.

The gain comes from keeping the *same moment* in two inequalities. On an unpredictable coordinate, the SZ entropy comparisons have more room than their final uniform rate uses. On a predictable coordinate, the spare margin can be arbitrarily small, but the certificate gives a lower bound proportional to the square of a moment. That same square bounds how much entropy an independent union can lose. This lets us add a small multiple of the independent-union estimate before replacing the local rates by a common constant.

## 1. A comparison for random families

Use nats. Given a finite label $E$, draw $X$ uniformly from a nonempty finite union-closed family $F_E$ on a common finite ground. Draw $(E',Y)$ independently by the same rule. Define
$$
 L=H(X\mid E),\quad Z=H(X\cup Y\mid E,E'),\quad
 J=\mathbb E\ln|F_E\vee F_{E'}|,\quad P=\max_i\Pr(i\in X).
$$
The product contains all unions of one row from each family. The cap $P$ is averaged over the labels. For an empty ground put $P=0$. Write
$$
 \begin{aligned}
 p_0&=.4042,\quad s=1-p_0,\quad B=.765,\quad \gamma=.124,\quad K=B+\gamma+1/2,\\
 \alpha&=62213/757400000,\quad
 \delta=33587027/2630227032500,\quad \nu=673390813/1052090813 .
 \end{aligned}
$$

**Claim.** If $P\le p_0$, then
$$
                 (1+\delta)L\le (1-\nu)J+\nu Z.                       \tag{1}
$$
Here $Z\le J$ and $\nu>0.64$. The difference $J-Z$ is the expected divergence of the independent union from uniform on the corresponding product. Keeping that difference yields the [trace inequality](projections.md).

To deduce the global result, first take one deterministic family with at least two members. If $p_*\le p_0$ then $J=L>0$, impossible. Otherwise use this family with probability $t=p_0/p_*$ and the one-row family containing only the empty set with probability $1-t$. Then $L=t\ln|F|$ and $J=(2t-t^2)\ln|F|$. Thus $1-t\ge\delta$, which gives $b=p_0/(1-\delta)$. For a single row with nonempty union the frequency is one.

## 2. Equalizing and exposing the coordinates

Use the [two-copy construction](../resampling/mixture/predictable/labels.md#2-equalization-and-empty-labels). For each coordinate with omission probability $q\ge s$, make two copies. Independently of the input, force the first copy present with probability $1-s/q$, or the second with the same probability, using disjoint choices. Otherwise leave both unchanged. These probabilities are valid since $2(1-s)<1$. Include the choices in the label.

Each new bit has omission probability exactly $s$. Each map is injective and preserves union within a label. Given two masks, the encoded union is a function of the original union, since each copy is either forced or displays the original union bit. Thus $L$ stays fixed and neither $Z$ nor $J$ can increase. It suffices to prove (1) with all omission means equal to $s$. Use $L,Z,J$ for these encoded quantities until the end of the proof.

Use the deletion order of SZ §2 conditional on the initial label. Write $Q_i$ for the conditional omission probability given that label and the preceding bits, $e_i=\mathbb E h(Q_i)$ with $h$ binary entropy. The tail $I$ has $e_i<.12$, the middle $M$ has $.12\le e_i<.58$, and the remaining coordinates $R$ have $e_i\ge.58$. They are read in the order $R,M,I$ using the random clocks on $R$ and the interpolation choices of SZ. For each fixed order $\sum_i e_i=L$.

Here is the dependence on the label in the SZ argument.

* In §2 condition on the ordered pair of labels throughout the posterior sampling. Each returned pair has the original conditional law. Same-arm unions lie in one family and have mean log support bound $L$. Opposite-arm unions have mean log support bound $J$. The mark entropy identity is conditional on the labels throughout. For the mixed scores $\bar S_i$ of SZ §2, their (2.2) therefore becomes
$$
       \sum_i\bar S_i\le B(Z-L)+\tfrac12(J-L).                      \tag{2}
$$
* In §§3–5 every shift is within a fixed label. Before shifting, each conditional family is uniform and union-closed. The shifted core sections are uniform and union-closed given the label and the shifted tail. The fully masked sections fix additional coordinates within one such family. Independence in (3.3) uses independent labelled rows. The exchange uses their identical laws. The local tables use the unconditional forecast mean, here exactly $s$.
* In §§6–9 fix the signals in each shift, pairing and report identity. In particular, at a fixed prefix and fixed future shifted labels the current bit has one possible value or two equally likely values. This follows from the conditional bijection of rows and uniformity at each label. The telescope (6.1) conditions on both labels. The two histories have product law before conditioning on the union, and the repeated samples are conditionally independent given the record including both labels. Changing the finite alphabet of an initial signal does not change any of these identities. No equality of the conditional family sizes is needed.

## 3. Keeping the numerical margins

Set $\rho=.000002$, $c=.1316$ in the notation of SZ. Let $A$ be their aggregate shift correction from §2 and let $\mathbb E_o$ average over orders and interpolation choices. Two refinements of (2.3) and (2.4) will be used.

**Core.** The returned rate in each call to the certificate's section check is the smallest strip lower bound divided by its upper entropy endpoint, after mixing in the unmarked estimate. The [recorded rates](margins.txt) yield $r_M=.0000206639$ on $M$ and $r_R=.00002842$ on every clock table on $R$. Thus (3.8), followed by the same summation of clock costs, gives
$$
 \mathbb E_o\sum_{i\in M\cup R}\bar S_i
 \ge \mathbb E_o\left[r_M\sum_M e_i+r_R\sum_R e_i\right]
       -\gamma(Z-L+A).                                               \tag{3}
$$

**Tail.** Let $u_i=\mathbb E h(Q_i Q_i')$ with independent forecasts under the fixed order. We claim
$$
 \mathbb E_o\sum_{i\in I}\bar S_i
 \ge\gamma A+\mathbb E_o\sum_{i\in I}
             \big[\rho e_i+\alpha(2s e_i-u_i)\big].                  \tag{4}
$$
For each tail bit the extra summand is paid out of the difference between the two sides of SZ (6.2). The local omission mean is exactly $s$, so there is no rescaling of forecasts in §9. From (9.1) their sector moment $z=Z_*$ satisfies
$$
                 0\le 2s e_i-u_i\le z^2.
$$
For each moment band $[l,h_*]$ in §9.1 let $d$ be the smaller of the two endpoint values of the left side of (9.5), using the lower bounds from the checker. The proof of (9.4) and (9.5) gives a margin of **at least $d$** in the chosen combination of (6.2). Indeed (9.4) is averaged, the nonpositive entropy coefficient is evaluated at the entropy cap, and the remaining quadratic is concave on the band. The constant offset for an eleven-entry row occurs once. Affinity in the probability of reporting retains the combined margin. The [additional checks](margins.py) give simultaneously on all 637 bands
$$
               d\ge .000332\,h_*^2\ge \alpha z^2.
$$
The bands reach the upper bound on $z$ in (9.1).

For $z<.0000018$ repeat just the small-end argument of SZ §9.2 with reserve $.000024$ in place of $\rho$. In detail take $N=1.515$, $z'=1.415\cdot .0000018$ as an upper bound for their old moment, and use
$$
 C_* = 2Ns-B-1+\gamma c-.000024
       -\frac{2\gamma(.315+100z'/.723)}{2\cdot .69314}.
$$
This is a lower bound on the coefficient after the report-off cost by $b_i\le z'/.723$ and $2\ln2\, b_i\le e_i$ for $b_i=\mathbb E\min(Q_i,1-Q_i)$. The checks give $C_*10^{-6}>N(z')^2$, $C_*>24Nz'$ and all remaining tests of the small-end argument with that coefficient. The first comparison handles $e_i\ge10^{-6}$. For smaller $e_i$ the split at $.9999$ in §9.2 uses only the second comparison and the unchanged tilt tests. At zero entropy the requested gain is zero. Section 4 below shows $u_i\ge.964024e_i$, so $.000024\ge\rho+\alpha(2s-.964024)$. This proves the same extra margin outside the bands. The report telescope now gives (4).

## 4. Charging the union entropy once

For each order the chain rule gives $Z\ge\sum_i u_i$ by conditioning on both pasts. We need
$$
       u_i\ge .964024e_i\quad\text{always},\qquad
       u_i\ge .96438e_i\quad\text{if } e_i\le .58 .                    \tag{5}
$$

Here is the fixed-entropy product argument from the [trace estimates](../../../tensor/amplification/descent/orders/traces.md). If $Q$ has mean $q>0$, write $g(t)=e^t h(e^{-t})$ and choose $0\le t\le-\ln q$ by $qg(t)=\mathbb E h(Q)$. This is possible by concavity of $h$. Tilt by $Q/q$ and put $T=-\ln Q$ under that tilt. Then $\mathbb E_*g(T)=g(t)$. For independent copies,
$$
 \mathbb E h(Q Q')=q^2\mathbb E_*g(T+T')\ge q^2g(2t).
$$
Indeed $x\mapsto g(g^{-1}(x)+a)$ is convex for $a\ge0$ by log-convexity of $g'(t)=\sum_{j\ge0}e^{-jt}/(j+1)$ on $t>0$. Apply Jensen successively, with continuity at zero.

Now $q=s$. For $e_i\le.58$ one has $1-e^{-t}\le .34090$. The [scalar check](check.py) proves both ratios in (5) by the [chord error bounds](../../../tensor/amplification/descent/orders/scalar.md#rational-verification-of-3) on $1-e^{-t}\le.4042$ and $\le.34090$ respectively.

Add (3) and (4), then add $\alpha(Z-L)$ to the lower bound, using $\sum_i(u_i-e_i)$ for $Z-L$. The two moment terms cancel on the tail. The coefficients per unit entropy on $I,M,R$ are at least
$$
 \rho+\alpha(2s-1),\qquad r_M-.03562\alpha,\qquad r_R-.035976\alpha .
$$
The first two agree and the third is larger. Each is at least $(K+\alpha)\delta$. Hence (2) gives
$$
 (K+\alpha)\delta L
   \le (B+\gamma+\alpha)(Z-L)+\tfrac12(J-L).
$$
This is (1) since $\nu=(B+\gamma+\alpha)/(K+\alpha)$. Undoing the masks preserves the inequality. The argument does not require that the empty set belong to any input family.

## 5. Why this calculation stops short of 0.425

Consider the relaxation using only the three rates in §4, multiplying the estimate for $Z-L$ by an arbitrary nonnegative number $a$. In units of $L$ the resulting common surplus after division by $K+a$ cannot exceed
$$
                   \frac{r_M-.03562a}{K+a}\le\frac{r_M}{K}.
$$
Indeed the relaxation allows all entropy to be in $M$. The left side decreases with $a$, while the tail rate $(\rho+.1916a)/(K+a)$ increases. Our $\alpha$ makes them equal and the $R$ constraint is slack there. This optimizes that particular comparison. Even the looser bound $r_M/K$ would give less than $0.40420602$ via the single empty label. Reaching $0.425$ by that transfer at the same starting cap would need surplus $1-p_0/.425>0.04894$.

This is a limitation of the relaxation. We have no example attaining its rates. A further gain would require additional information, for instance a restriction on which conditional forecast laws can occur together on the same middle coordinates. The [projection inequality](projections.md) retains some of that dependence.
