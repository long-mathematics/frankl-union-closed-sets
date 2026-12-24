# A common entropy gain on the core and the tail

Computer-assisted research draft for independent review · 23 December 2026 · [Improved clock bound](../clock/) · [Core calculation](../) · [Exact checks](check.py) · [Output](checked.txt) · [Research log](../../../../../ongoing.md)

For every finite union-closed family of distinct sets containing a nonempty set, we obtain the proposed bound
$$
                 \boxed{\displaystyle
     p_* \ge \frac{11228676}{27779183}>0.40421188772}
$$
on the largest point frequency. This gains more than $0.00000178853$ over the [preceding fraction](../). It leaves the $0.425$ target and Frankl's conjecture open. It uses the argument and certificate of [Shao and Zhou, v1](https://aixiv.online/html/2612.04396v1) (SZ), with the project extensions described below. Numerical verification and mathematical proof review are separate.

The core calculation already gives a gain of $.00004085$ per nat. We obtain this same gain for the low-entropy coordinates. The key is to keep two parameters together. A large moment forces some uncertainty in the predictor, and the cost of reporting that uncertainty can be much less than its bound at the top of a moment band. We also use a separate comparison when the entropy is large relative to both parameters. We no longer need to spend part of the core gain to handle the tail.

## 1. What is needed locally

Use the [labelled formulation](../../../README.md#1-a-comparison-for-random-families) and its [two-copy equalization](../../../README.md#2-equalizing-and-exposing-the-coordinates). The membership cap is $p=.4042$. Every bit has mean omission $s=.5958$ after equalization. All logarithms are natural. Keep the SZ experiments, ordering, weights and constants
$$
 B=.765,\quad \gamma=.124,\quad \eta=.03,\quad c=2s-1-2\eta=.1316,
 \qquad N=B+.75=1.515.
$$
Here $c$ is only a parameter of the shift estimate. Write
$$
 \rho_0=.000002,\qquad \rho=.00004085,\qquad
 \Delta=\rho-\rho_0,\qquad C=2Ns-B-1+\gamma c-\rho=.05655155.
$$

Fix a tail coordinate and the order. The omission forecast $Q$ given the ordinary past and initial label has mean exactly $s$, so SZ §9's reduction to mean $s$ is unnecessary. Put $e=\mathbb E h(Q)<.12$ for binary entropy $h$, $b=\mathbb E\min(Q,1-Q)$ and let $z=Z_*$ be the moment in SZ (9.1). In particular
$$
  e\ge 1.38628 b,\qquad 0\le 2se-u_0\le z^2,\qquad
              u_0=\mathbb E h(QQ')
$$
with an independent copy $Q'$. The first inequality follows by the chords through $0,1/2,1$.

We must make the difference in SZ (6.2) nonnegative at $\rho$. With a fixed choice of report probability, this difference is the old one at $\rho_0$ minus $\Delta e$. All choices below depend on the forecast law for the given order, before sampling either row. As in SZ §6, earlier switches may be fixed arbitrarily. The estimates concern the same conditional score and apply simultaneously in the telescope.

## 2. Three lower costs

In SZ (6.5) add the two rows below. The [checker](check.py) calls the original four-variable verification at the exact mean, with the original $\eta$.

| $s_0$ | $\ell$ | $A_0$ | $D_0$ |
|---:|---:|---:|---:|
| .5958 | .4785 | .314 | 100 |
| .5958 | .4589 | .4385 | −.5 |

Together with the unchanged row using $.4256$, the report-off costs can now be taken to be
$$
 2\gamma b A_N(b),\quad A_N(b)=\min(.314+100b,.4256),
 \qquad \Phi_-(b)=2\gamma(.4385b-.5b^2).
$$
For the signed cost the derivative is positive because $b\le.12/1.38628<.4385$. No change of mean is required in either new row.

Let $A_S^0$ be the original minimum of five lines in SZ §6.1. For the second estimate in SZ §9 we may take cost $2\gamma b A_S(b)$ with
$$
                  A_S(b)=\min\{A_S^0(b),.31565+6.14b,A_N(b)\}.
$$
To verify the additional line, insert it into the list of targets of the original report verifier, keeping all 621 witnesses on the 119 intervals unchanged. The off line at the lower end is now $.314+100b$. It lies below every target up to $.0000075$. Beyond $.0548$ the constant $.4256$ suffices. Whenever $A_N$ is used, switch off the report and omit both report terms as permitted after SZ (8.11). Otherwise use the original report and its compensation from (7.1). The switch probability for a mixture of the two estimates uses the same affine combination as in SZ §9.

## 3. Recovering the margin inside a moment band

For a row of the original moment table, write $[l,h_*]$ for its band, $C_1$ for its sixth entry, and $g_0$ for the **smaller** of its two certified values in SZ (9.5). This $g_0$ denotes the returned gap, distinct from the spline endpoint in SZ. Define
$$
  P(v)=C_1v-Nv^2,\qquad
  G(z)=g_0+P(z)-\min\{P(l),P(h_*)\}.
$$
At $\rho_0$ the lower bound is at least $G(z)$, since these are the only terms in (9.5) varying with $z$ and the entropy coefficient $B_1\le0$ was evaluated at the upper cap. All the original spline and direction estimates are retained.

Let $b_*$ be the original upper bound in this row from SZ (9.1).

* For ordinary rows let $\xi$ be the weight of the first estimate, including the pure choices. Put $A_N^0(v)=\min(.315+100v,.4256)$ and
$$
   W_*=\xi A_N^0(b_*)+(1-\xi)A_S^0(b_*).
$$
The old test subtracted $2\gamma b W_*$. Replacing that subtraction with the new costs recovers at least
$$
        R(b)=2\gamma b\{W_*-\xi A_N(b)-(1-\xi)A_S(b)\}.
$$
* For signed rows the original test used the tangent to $2\gamma(.43905b-.5b^2)$ at its eleventh entry $b_0$. Subtracting the new signed cost instead recovers
$$
             R(b)=2\gamma(.00055)b+\gamma(b-b_0)^2 .
$$
The old constant offset is already included once in $g_0$.

In both cases $R(b)\ge0$. These corrections use the earlier cost only as a numerical subtraction in the bound. The report choice in §2 realizes the improved bound. The resulting lower bound at $\rho$ is
$$
                           G(z)+R(b)-\Delta e .                      \tag{1}
$$

There is another valid choice. Turn off reporting and take $r$ equal to the state forecast in SZ (8.2), so its negative divergence term vanishes. Dropping the nonnegative terms gives $\bar S_i\ge Nu_0-(B+1)e$. Thus a lower bound on the difference in (6.2) for this choice is
$$
                        Ce-2\gamma b A_N(b)-Nz^2.                   \tag{2}
$$
If (2) is negative, we may use $e<(2\gamma b A_N(b)+Nz^2)/C$ in (1). This case split is legal because all three numbers $e,b,z$ are determined before sampling. For the part below the first moment band we retain the [previous small-end proof](../#3-final-constants) at rate $.00005>\rho$. Zero entropy contributes zero.

## 4. Restricting the possible pairs of parameters

For a direction sector $[a,d]$ from SZ (9.1) put
$$
 \sigma(t)=2t/(1+t^2),\qquad
 U=(a+d)/(1+ad),\qquad V=(1-ad)/(1+ad).
$$
The upper bound in (9.1) gives $b\le\sigma(d)z/.723$. We can also bound $b$ from below in sectors where $\sigma(a)\ge.90\sqrt{U^2+V^2}$ and $l\ge.000295$. In the notation of SZ, let $g(x)=D(x,1/2)/\sqrt{D_{1/2}}$. The direction and Cauchy–Schwarz imply $\mathbb E g(Q)\ge.90z$. On the other hand,
$$
  D(x,1/2)=x\ln2+h(x)/2-h(x/2)\le h(x)/2
$$
by concavity. Hence $.723\,\mathbb E g(Q)\le e\le h(b)$, using $2\sqrt{D_{1/2}}>.723$, symmetry and Jensen. If $b\le.05z$, then
$$
 h(b)\le .05z(1-\ln(.05z))\le .05(12.2)z<.723(.90)z .
$$
Here $\exp(11.2)>1/(.05\cdot.000295)$ by a positive Taylor sum. This contradiction proves the claimed restriction $b>.05z$.

## 5. Rational verification

If $g_0\ge.12\Delta$ the band passes directly. Otherwise divide it into 32 equal closed intervals $[z_0,z_1]$. Put $m_0=\min(G(z_0),G(z_1))$, a lower bound by concavity. If $m_0<.12\Delta$, intersect the $b$ bounds of §4 and $[0,b_*]$ with the report intervals and the additional cuts used near zero. On each nonempty interval $[u,v]$, put $k=2\gamma A_N(v)$.

* If $(1.38628C-k)u\ge Nz_1^2$ with nonnegative coefficient, (2) suffices.
* Otherwise lower-bound $R(b)$ by an affine function $R_0(b)$. In the ordinary case evaluate both new prices at $v$ by monotonicity. In the signed case replace the square by the squared distance from $b_0$ to $[u,v]$. Test at both endpoints the affine inequality
$$
            m_0+R_0(b)\ \ge\ \Delta(kb+Nz_1^2)/C .
$$
It guarantees (1) whenever (2) fails.

The [output](checked.txt) covers 205 whole bands and 432 refined bands. Of the resulting two-parameter rectangles, 3,528 pass the elementary test, 293,008 use the ordinary correction and 743 use the signed correction.

## 6. Global conclusion

The [core argument](../#2-using-the-order-on-the-remaining-core) gives SZ (2.3) with $\rho$. Sections 1–5 give (2.4) with that same value. Thus in the [labelled comparison](../../../README.md#2-equalizing-and-exposing-the-coordinates) the shift contribution cancels. With $L$ the conditional input entropy, $Z$ the independent union entropy conditional on the two labels and $J$ the mean log product size, (2.2) gives
$$
 \rho L\le (B+\gamma)(Z-L)+\tfrac12(J-L).
$$
Here the pooled cap is $.4042$ and the input is uniform within each union-closed label. With $K=1.389$ this gives
$$
     (1+\delta)L\le(1-\nu)J+\nu Z,\qquad
     \delta=\rho/K=817/27780000,\qquad \nu=889/1389 .
$$
For a family of size $m\ge2$ take it with probability $t=\min(1,.4042/p_*)$ and the empty-row singleton otherwise. Then $L=t\ln m$ and $Z\le J=(2-t)L$, so $t\le1-\delta$. This proves the displayed frequency bound. A singleton family with nonempty union has $p_*=1$.

## 7. Replay

First run the [parent replay](../#4-verification) including the [pinned SZ certificate](../../../replay.md) and the original template comparisons. Use the same precautions with third-party code. From this directory run

~~~sh
set -euo pipefail
python3 -IBS check.py "$archive" | diff -u checked.txt -
~~~

The supplementary verifier checks the archive digest before importing its routines. It verifies the two new pointwise comparisons and the revised report targets, then records the exact endpoint gaps returned by the original moment checks. The subdivision and final arithmetic use rational numbers. The verifier checks that the modified report input decodes exactly as specified. The mathematical argument, including the core and the label conditioning, still needs independent review.
