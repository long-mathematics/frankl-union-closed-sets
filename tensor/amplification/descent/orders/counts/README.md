# A sharper rate from the number of sampled memberships

[Stronger covariance bound](covariance/) · [Universal order law](../) · [Earlier rate](../../rate/) · [Rational checks](check.py) · [Output](checked.txt) · [Research log](../../../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** Write $c$ for the infimum of the maximum point frequency $p$ in a union-closed family of $m$ distinct sets with nonempty union. If $c<1/2$, then along every sequence with $m\to\infty$,
$$
 \boxed{\displaystyle
    \liminf\frac{(p-c)\ln m}{\ln\ln m}
           \ge \left(\frac45c+\frac3{50}\right)(1-2c).}             \tag{1}
$$
This improves [the earlier coefficient](../../rate/) $(10c-1)(1-2c)/9$ throughout the range. For example at a hypothetical $c=0.41$ the right side increases from $0.062$ to $0.06984$. We use only $c\ge(3-\sqrt5)/2$ from the [golden-ratio bound](https://arxiv.org/abs/2211.11689). Formula (1) permits $c<1/2$.

## 1. A bounded test on the union weight

Put $L=\ln m$, $J=\ln L$, $q=1-c$, $x=1-2c$. Consider a subsequence with $\delta=p-c=O(J/L)$. For a uniform row $X$, write $p_i=\Pr(i\in X)$. Choose point weights $w_i$ of sum one as in the [weight lemma](../../rate/#1-weights-and-the-gap-for-a-trace). For $S(X)=\sum_{i\in X}w_i$ we have
$$
        \sum w_i|p_i-c|\le2\delta,\qquad
        \mathbb E(S(X)-c)^2\le q\delta+1/(\mathrm e L).
$$

Fix $R>0$ and sample $k=\lfloor J/R\rfloor$ points independently with replacement from $w$. Write $I$ for the list and $P_I,Q_{s,I}$ for the trace laws of a uniform row and the union of $s$ iid uniform rows. Include repeated bits in the count. For $V_s=S(X_1\cup\cdots\cup X_s)$ we claim
$$
   \frac1k\mathbb E_I D(Q_{s,I}\Vert P_I)
      \ge \mathbb E\min\{D_2(V_s\Vert c),R\}-o(1).                  \tag{2}
$$
Here $D_2$ is binary relative entropy and logarithms are natural.

By data processing on the joint law of the list and trace, we may retain just the number $N$ of ones. Under the input law this is a binomial mixture with success parameter $S(X)$. The probability that $|S(X)-c|>1/k$ is $O(k^3/L)=O(k^3 e^{-kR})$. On the remaining event, at every count $n$ the binomial probability is at most
$$
       \exp[-kD_2(n/k\Vert c)+O(1)].
$$
Indeed the binomial coefficient is at most $\exp(kh(n/k))$, and the derivative of $D_2(v\Vert u)$ in $u$ stays bounded uniformly in $v$ near $u=c$. Thus the input negative log probability at $n$ is at least $k\min\{D_2(n/k\Vert c),R\}-O(\ln k)$. Under the union law the count has entropy at most $\ln(k+1)$, and conditionally on the rows is binomial with parameter $V_s$. The mean absolute error of $N/k$ from $V_s$ is at most $1/(2\sqrt k)$. Uniform continuity proves (2).

Write
$$
   \ell_u(v)=v\ln(u/c)+(1-v)\ln((1-u)/q),\qquad c<u<1 .
$$
This affine function is increasing and at most $D_2(v\Vert c)$ since their difference is $D_2(v\Vert u)$. For each fixed $s$, $\mathbb E V_s=\sum w_i[1-(1-p_i)^s]=z_s+o(1)$ with $z_s=1-q^s$.

For **two rows** we can take $u=z_2$ and
$$
               R=\ell_{z_2}(2c)=2c\ln(2-c)+x\ln q .               \tag{3}
$$
In fact $V_2\le S(X_1)+S(X_2)$, so $\mathbb E(V_2-2c)_+=o(1)$. Thus the part of the affine function above $R$ costs $o(1)$ on average. Equation (2) gives the full $D_2(z_2\Vert c)-o(1)$ per sample. This uses no independence assumption on the bits of a row and needs no concentration of $V_2$ around its own mean.

For **higher orders** keep (3) and use $u=c e^R$ so that $\ell_u(1)=R$. Put $t=\ln(q e^R/(1-ce^R))$. We obtain $R-q^s t-o(1)$ per sample. The elementary bounds in §3 give $0<R<0.41$ and $ce^R<1$.

## 2. Averaging with one order law

Define $\Lambda_s=\mathbb E_I[H(Q_{s,I})-H(P_I)+D(Q_{s,I}\Vert P_I)]$. The [entropy estimate](../../rate/#2-limiting-the-tilt) gives a difference of at least $h(q^s)-h(c)-o(1)$ per sample for each fixed order. It uses the additive product inequality at each bit, $\sum w_i|p_i-c|\to0$ and $q^s\le c$. Consequently
$$
 \liminf\Lambda_s/k\ge A_s,\qquad
 A_2=A=cq\ln(q/c),\qquad
 A_s=R-h(c)+h(q^s)-q^s t\quad(s\ge3).
$$
For the pair use $h(z_2)-h(c)+D_2(z_2\Vert c)=(z_2-c)\ln(q/c)$.

Apply [the trace comparison (3)](../traces.md#1-the-entropy-of-all-points-of-frequency-at-most-one-third) averaged over lists. That comparison does not require the additional mean assumption (1) in the trace note. It gives $\sum_s\beta_s\Lambda_s\le\delta L/c$ for the law from thinning the same universal $\alpha$ at $c/p$. As $p\to c$, $\beta_s\to\alpha_s$ for every fixed $s$ by bounded convergence on the original orders. Since $\Lambda_s/k\ge-\ln2$, Fatou's lemma gives
$$
    \liminf\frac{\delta L}{J}
         \ge \frac cR\sum_s\alpha_s A_s .                           \tag{4}
$$
Let $F=A/x$, $\lambda=4c/5+3/50$ and $v=cF-R\lambda$. Section 3 checks
$$
                 v>0,\qquad A_s\ge A-(s-2)v\quad(s\ge3).
$$
Use $\mathbb E_\alpha(s-2)\le x/c$ in (4). This gives $(cA-xv)/R=x\lambda$ and proves (1). No choice of a fixed order separately for each list is needed.

## 3. Scalar verification

The [checker](check.py) uses 1,181 intervals of length $10^{-4}$ covering $[0.3819,0.5]$. The quantities below extend to $x=0$. Here are the comparisons used for each interval.

* Bound the two terms of (3) separately by the interval endpoints. For logarithms on $[1,4]$ use the first 12 odd terms of $2\operatorname{atanh}((y-1)/(y+1))$ and bound the remaining terms by a geometric series starting at degree 25. For $e^R$ use the series through degree 12 and a geometric upper bound with successive ratio at most $R/13$ from degree 12. Round selected upper bounds up to multiples of $10^{-10}$.
* Use $F\ge cq(2+2x^2/3+2x^4/5)$ by the series for $2\operatorname{atanh}(x)$. In $A_s+(s-2)v-A$ collect the coefficient $(s-2)c-x>0$ before bounding $F$. For $h(c)$ use the upper bound $\ln2-x^2/2-x^4/12$. For $y=q^s$ use $h(y)\ge y(1+s\ln(1/q))-y^2/2-y^3/(6(1-y))$. Both entropy bounds follow by expanding the logarithms.
* The finite tests cover $3\le s\le11$. For $s\ge12$ use $R>0.25$, $t<1.2$, $q<0.62$, $v>0.06$ and $h(q^s)\ge0$. Also $F\le 1/2$ since $\operatorname{atanh}(x)\le x/(1-x^2)$, so $A<0.12$.

Run `python3 -IB check.py` in this directory to reproduce [the output](checked.txt). The comparison of the two affine coefficients after division by $1-2c$ is weakest at $c=1/2$.
