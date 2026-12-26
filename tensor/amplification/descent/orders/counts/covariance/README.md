# Covariance and the rate at the true frequency infimum

[Earlier count estimate](../) · [Universal order law](../../) · [Scalar verification](verification.md) · [Checker](check.py) · [Replay](checked.txt) · [Research log](../../../../../../research/ongoing.md)

Computer-assisted research draft for independent review · 23 December 2026

Let $p$ be the largest point frequency in a finite union-closed family of $m$ distinct sets with nonempty union. Write $c$ for the infimum of $p$ over all such families. Use natural logarithms.

**Theorem.** If $2/5\le c<1/2$, then along every sequence with $m\to\infty$,
$$
 \boxed{\displaystyle
 \liminf\frac{(p-c)\ln m}{\ln\ln m}
 \ \ge\ \left(\frac45c+\frac9{50}\right)(1-2c).}                 \tag{1}
$$
The [published frequency bound](https://hexagonmath.org/2612.01607v1) supplies the lower hypothesis. The increase over the [previous coefficient](../) is $0.12(1-2c)$. For example at a hypothetical $c=0.41$ the coefficient rises from $0.06984$ to $0.09144$. This is an asymptotic statement with no explicit cutoff. It leaves the unrestricted frequency bound and the question $c=1/2$ open.

The issue in using a long random list of points is that the number hit by a union can fluctuate substantially even when the number hit by a single row concentrates. We control these fluctuations by the same covariance matrix that makes the later sampled bits predictable. The proof uses this tradeoff at every union order with the **same** covariance parameter.

## 1. The trace comparison

Put $L=\ln m$, $J=\ln L$, $q=1-c$, $x=1-2c$. Work along a subsequence approaching a finite liminf, so $\delta=p-c=O(J/L)$. For a uniform row $X$ use the [point weights](../../../rate/#1-weights-and-the-gap-for-a-trace) $w_i\ge0$ of sum one. Write $p_i=\Pr(i\in X)$ and $S(X)=\sum_{i\in X}w_i$. We have
$$
 \sum_i w_i |p_i-c|\le 2\delta,\qquad
 \mathbb E(S(X)-c)^2\le q\delta+1/(\mathrm e L).                    \tag{2}
$$
Let $C_{ij}$ be the covariance of the two point indicators in $X$. Pass to a further subsequence with
$$
 u_m=\left(\sum_{ij}w_iw_j C_{ij}^2\right)^{1/2}\longrightarrow u\in[0,1/4].
$$
Fix $R=1/6$ and sample a list $I$ of $k=\lfloor J/R\rfloor$ independent points from $w$, allowing repetitions. Write $P_I$ for the trace law of $X$ and $Q_{s,I}$ for that of a union of $s$ independent copies of $X$. Set
$$
 \Lambda_s=\mathbb E_I[H(Q_{s,I})-H(P_I)+D(Q_{s,I}\Vert P_I)].
$$
The [order transfer](../../#2-transferring-to-an-arbitrary-frequency) and [trace inequality (3)](../../traces.md#1-the-entropy-of-all-points-of-frequency-at-most-one-third) give $\sum_s\beta_s\Lambda_s\le\delta L/c$. As $p\to c$, $\beta_s$ tends at each order to $\alpha_s$ for a probability law on $s\ge2$ of mean at most $1/c$. Since $\Lambda_s/k\ge-\ln 2$, Fatou's lemma gives
$$
 \liminf\frac{\delta L}{J}\ \ge\ \frac cR\sum_s\alpha_s
                        \liminf\frac{\Lambda_s}{k}.                  \tag{3}
$$

## 2. Sampling exposes covariance

This step applies to **any** law of a binary vector. For a fixed prefix of $t$ sampled indices, let $D_t$ be the corresponding bits. Define
$$
 e_t=\mathbb E_{\rm indices}\sum_i w_i
                 \operatorname{Var}(\mathbb E[X_i\mid D_t]),
 \qquad X_i={\bf1}_{i\in X}.
$$
Revealing the next bit $j$ increases the variance explained at $i$, conditionally on $D_t$, by
$\operatorname{Cov}(X_i,X_j\mid D_t)^2/\operatorname{Var}(X_j\mid D_t)$,
interpreted as zero for a constant bit. This follows because a function of one bit is affine. Hence
$$
 e_{t+1}-e_t\ge4\mathbb E\sum_{ij} w_iw_j
                  \operatorname{Cov}(X_i,X_j\mid D_t)^2 .
$$
Use the Frobenius norm after multiplying entry $ij$ by $\sqrt{w_iw_j}$. The covariance matrix splits into the covariance of the conditional means and the expected residual covariance, also after averaging over indices. The first scaled matrix is positive semidefinite with trace $e_t$, so its norm is at most $e_t$. Jensen and the triangle inequality give
$$
 u_m\le e_t+\tfrac12\sqrt{e_{t+1}-e_t}.
$$
Average over $0\le t<k$ and use $e_0=0$, $e_k\le1/4$. Binary Pinsker gives an entropy saving of at least twice the explained variance at each prediction. By the chain rule,
$$
 \boxed{\quad
 \sum_i w_i h(p_i)-\frac1k\mathbb E_I H(P_I)
       \ge 2u_m-\frac{1}{2\sqrt k}.\quad}                          \tag{4}
$$
Here $h$ is binary entropy in nats. This estimate has no dependence on the number of points.

## 3. Keeping the saving after union

Put $z_s=1-q^s$ and
$$
 b_s=\max\left\{\frac{s\ln z_s}{\ln c},\frac{h(z_s)}{h(c)}\right\}.
$$
The [scalar lemma](verification.md#1-a-linear-comparison-at-fixed-mean) says that for iid omission forecasts $Z_1,\ldots,Z_s$ in $[0,1]$ with mean $q$,
$$
 \mathbb E h(Z_1\cdots Z_s)-\mathbb E h(Z_1)
 \ge h(z_s)-h(c)+(1-b_s)(h(c)-\mathbb E h(Z_1)).
$$
For the next point of a fixed list, condition the union bit on the preceding bits of each separate input. This only reduces the conditional entropy, and gives precisely the product of independent conditional omission probabilities. Apply the lemma at $p_i$ in place of $c$. For each fixed $s$ we may replace its coefficients by those at $c$ after averaging, up to $o(1)$ per step. Indeed (2) implies concentration of $p_i$ under $w$, the coefficients are continuous near $c$, and on the exceptional indices we can use the trivial lower bound $-\ln2$. For $2\le s\le21$ the checker gives $b_s\le1$. Thus (4) yields
$$
 \liminf\frac1k\mathbb E_I[H(Q_{s,I})-H(P_I)]
            \ge h(z_s)-h(c)+2(1-b_s)u.                            \tag{5}
$$

## 4. The same covariance controls the union count

Write $V_s=S(X^{(1)}\cup\cdots\cup X^{(s)})$ for iid rows. Then $\mathbb E V_s=z_s+o(1)$ and
$$
 \limsup\operatorname{Var}(V_s)\le T_s u^2,\qquad
 T_s=\sum_{j=2}^s\binom sj q^{2(s-j)}(cq)^{j-2}.                     \tag{6}
$$
Indeed put $q_i=1-p_i$. The probability that both $i,j$ are missing from a single row is $q_iq_j+C_{ij}$. Thus the variance is the weighted average over $i,j$ of
$(q_iq_j+C_{ij})^s-(q_iq_j)^s$. In the expansion replace $q_i,q_j$ by $q$ at a cost $o(1)$ by (2). The first-order term tends to zero since $\sum w_iw_j C_{ij}=\operatorname{Var} S(X)$. For powers $a\ge2$ use
$C_{ij}^a\le C_{ij}^2(p_iq_ip_jq_j)^{(a-2)/2}$
by Cauchy–Schwarz. Again the factor after the square can be replaced by $(cq)^{a-2}$ in weighted mean by continuity. This proves (6).

By the [sampled count estimate (2)](../#1-a-bounded-test-on-the-union-weight),
$$
 \frac1k\mathbb E_I D(Q_{s,I}\Vert P_I)\ge
          \mathbb E\min\{D_2(V_s\Vert c),R\}-o(1).
$$
Here $D_2$ is binary divergence. Briefly, keep only the count of ones in a sampled trace. For a single row the fraction with $|S(X)-c|>1/k$ is $O(k^3 e^{-kR})$ by (2). On the rest the count at $n$ has probability at most $\exp[-kD_2(n/k\Vert c)+O(1)]$. The union count has entropy at most $\ln(k+1)$ and its fraction converges in mean to $V_s$ up to error $O(k^{-1/2})$, which suffices by uniform continuity.

For each $t\ge0$ put $a=t z_s-\ln(q+c e^t)$. The affine function $a+t(v-z_s)$ lies below $D_2(v\Vert c)$. Two lower bounds for the limiting inferior divergence per sample are
$$
 \begin{aligned}
 B_s(t,u)&=\tfrac12\left(a+R-\sqrt{(a-R)^2+t^2 T_s u^2}\right),\\
 E_s(t)&=\min\{a,R-t(\min(sc,1)-z_s)\}.
 \end{aligned}                                                     \tag{7}
$$
For the first use $\min(Y,R)=(Y+R-|Y-R|)/2$ for the affine test $Y$ and bound the expected absolute value by its root mean square using (6). For the second, $V_s\le\min(1,\sum_j S(X^{(j)}))$, so $\mathbb E(V_s-\min(sc,1))_+=o(1)$. Subtract the maximum excess of the affine test above $R$ up to that endpoint from its mean. In either bound we may optimize $t$ separately for every $s,c,u$.

## 5. Combining orders

Write $A_s$ for the right side of (5) plus the best tested lower bound in (7) or zero for the divergence. We may reduce $A_2$ to at most $cq\ln(q/c)$. The [interval proof](verification.md#2-the-interval-test) gives, for $\lambda=4c/5+9/50$,
$$
 v=\frac{c A_2}x-R\lambda\ge0.04,\qquad
                  A_s\ge A_2-(s-2)v\quad(3\le s\le21).
$$
For $s\ge22$ use $A_s=-\ln2$. This works since $A_2\le x/2\le0.1$ by the series for $\operatorname{atanh} x$, and $20(0.04)>0.1+\ln 2$. Finally $\mathbb E_\alpha(s-2)\le x/c$ in (3) gives the lower bound
$$
                 \frac{c A_2-xv}R=x\lambda,
$$
proving (1).

The obstruction to a uniform improvement remains visible even with $u=0$. The exceptional fraction from (2) is small enough for the count test at $k$ proportional to $\ln L$. To run this proof at $k$ proportional to $L$ would require much stronger control of the exceptional rows, or a different way of charging them.
