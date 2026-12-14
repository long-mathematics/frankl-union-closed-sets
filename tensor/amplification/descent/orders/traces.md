# Low-frequency traces and simultaneous reweighting

[Universal order law](README.md) · [Scalar proof](scalar.md) · [Earlier reweighting theorem](../rate/lift.md) · [Research log](../../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** For a union-closed family $F$ with nonempty union write $m=|F|$, $L=\ln m$, $U$ for its uniform law, $p_i$ for its point frequencies, $p=\max_i p_i$, and $c$ for the infimum of $p$ over all families. Let $P_I$ be the trace law on coordinates $I$ under $U$, and $Q_{s,I}$ the trace law of the union of $s$ independent uniform rows. Use nats throughout.

## 1. The entropy of all points of frequency at most one third

Put $R=\{i:p_i\le1/3\}$ and $H_R=H(P_R)$. Suppose
$$
                        p(1-2c)\le c^2/2.                           \tag{1}
$$
For example (1) holds for $p\le0.41$ using $c\ge0.40168$ from the [ordered resampling bound](https://hexagonmath.org/pdf/2612.01607v1). It holds eventually along **every** sequence $p\to c$ if $c>2/5$.

There is one law $\beta$ on integers $s\ge2$, depending only on $p$ and the universal law at $c$, with mean at most $5/2$, for which
$$
 \boxed{\displaystyle
    0.001 H_R+\sum_s\beta_s D(Q_{s,R}\Vert P_R)
                  \le \frac{p-c}{c}(L-H_R).}                        \tag{2}
$$
In particular $H_R/L\le(p-c)/(p-c+0.001c)$ for $m>1$. As $p\to c<1/2$ with $c>2/5$, almost all rows have one of $m^{o(1)}$ traces on $R$. Indeed apply Markov's inequality to $-\ln P_R(X_R)$ at level $\sqrt{L H_R}$ when $H_R>0$. The exceptional fraction is at most $\sqrt{H_R/L}$, and the retained traces number at most $\exp(\sqrt{L H_R})$. This is a constraint on **uniform** counting.

**Proof.** For any deterministic list $I$ of points, draw the entire fibre in $F$ of a trace sampled from $P_I$. This draw has averaged frequencies $p_i$ and mean log size $L-H(P_I)$. Each fibre is union-closed. The product of $s$ drawn fibres lies in the fibre of the union trace. Since that fibre has size $mP_I(y)$ at trace $y$, equations (3)–(4) of the [universal law](README.md) imply
$$
 \sum_s\beta_s\left[H(Q_{s,I})-H(P_I)+D(Q_{s,I}\Vert P_I)\right]
                \le\frac{p-c}{c}(L-H(P_I)) .                        \tag{3}
$$
The same $\beta$ works for every list including repetitions. Its excess mean over two is at most $p(1-2c)/c^2$.

Consider a position $i$ in a fixed list and put $q_i=1-p_i$. Let $Z$ be the conditional probability of omitting $i$ given the preceding bits of a uniform input. Thus $\mathbb E Z=q_i$. Write the input entropy increment as
$$
  \mathbb E h(Z)=q_i g(t),\qquad g(t)=e^t h(e^{-t}),\qquad
                     0\le t\le-\ln q_i ,
$$
where $h$ is binary entropy. The representation follows from concavity of $h$ and monotonicity of $g$. For $q_i>0$ the union entropy increment at this position is at least
$$
                       \mathbb E h(Z_1\cdots Z_s)\ge q_i^s g(st) .    \tag{4}
$$
For the first comparison condition on all the preceding bits of the $s$ inputs, which give independent copies of the forecast. The second is the [fixed-entropy product inequality, p. 3](../../../../research/weighted-projections-20261213/audit.txt). Briefly, tilt by $Z/q_i$ and put $T=-\ln Z$. Then $\mathbb E_*g(T)=g(t)$ and the product entropy divided by $q_i^s$ is $\mathbb E_*g(T_1+\cdots+T_s)$. Apply Jensen in each $g(T_j)$ separately since $x\mapsto g(g^{-1}(x)+a)$ is convex for $a\ge0$. Its derivative is nondecreasing by log-convexity of $g'(t)=\sum_{n\ge0}e^{-nt}/(n+1)$, with continuity covering the endpoint.

Crucially, $t$ is the same for every order. Apply [scalar inequality (1)](scalar.md) at each position in a list of $R$. This gives $\sum_s\beta_s H(Q_{s,R})\ge1.001H_R$, proving (2) by (3).

## 2. A single change of law

Keep (1) and define
$$
   \Delta_R=\frac{p-c}{c}(L-H_R)-0.001H_R,\qquad
   b_s=2(1-2^{1-s}),\qquad B=\sum_s\beta_s b_s .
$$
We have $1\le B\le5/4$ since $b_s\le1+(s-2)/2$. Write $\gamma=(3-\sqrt5)/2$ and $d_i=1/2-p_i$. There is **one** probability law $\nu$ on $F$ with
$$
 \begin{aligned}
 D(\nu\Vert U)&=L-H(\nu)\le 2\Delta_R/B,\\
 \nu_R&=\sum_s(\beta_s b_s/B)\,Q_{s,R},\\
 \Pr_\nu(i\in X)&\ge
 \begin{cases}
      2p_i-p_i^2& p_i\le1/3,\\
      1/2+1/(200B)&1/3<p_i<\gamma,\\
      1/2+d_i^2/[2B(1-4d_i/3)]&\gamma\le p_i\le1/2 .
 \end{cases}                                                       \tag{5}
 \end{aligned}
$$
Here $\nu_R$ denotes the whole joint trace law. In particular every point with $1-1/\sqrt2<p_i<1/2$ is raised strictly above half. The middle band reaches at least $0.504$. For $p<1/2$ every point gains a factor of at least $\min(5/3,1/(2p))$ in its frequency. When $p\to c<1/2$ and $c>2/5$, the entropy loss is $o(L)$.

**Proof.** For $1/3<p_i<\gamma$ take $r_i$ from the [scalar table](scalar.md) and $\epsilon_i=r_i/200$. For $\gamma\le p_i\le1/2$ use $r_i=1-4d_i/3$ and $\epsilon_i=d_i^2/2$. Write $J$ for these two bands together and $z_{s,i}=1-(1-p_i)^s$. At any of these positions, for the $t$ in (4) and arbitrary numbers $u_{s,i}\in[0,1]$, we have
$$
 \sum_s\beta_s\left[D_2(z_{s,i}\Vert u_{s,i})+q_i^s g(st)-q_i g(t)\right]
      \ge\epsilon_i+\sum_s\beta_s b_s r_i(1/2-u_{s,i}).             \tag{6}
$$
Here $D_2$ denotes binary relative entropy. In the middle band use [scalar inequality (2)](scalar.md). In the upper band the [additive product inequality](../../../../research/weighted-projections-20261213/audit.txt) gives $q_i^s g(st)-q_i g(t)\ge h(z_{s,i})-h(p_i)$, so use [equation (7) of the earlier argument](../rate/lift.md#3-one-slope-factor-for-each-union-order).

Choose arbitrary $\lambda_i\ge0$ on $J$ and let $a=\sum_i\lambda_i$. Use a list $I$ starting with all of $R$, followed by $\lfloor a\rfloor$ independent samples from $\rho_i=\lambda_i/a$ and one more with probability $a-\lfloor a\rfloor$. For $a=0$ use only $R$. Draw a trace from $Q_{s,I}$ and lift it uniformly to its fibre in $F$, calling the resulting row $Y$ and its unconditional law at order $s$ (averaged over lists) $\mu_s$. Thus $(\mu_s)_R=Q_{s,R}$. Put $u_{s,i}=\Pr_{\mu_s}(i\in Y)$. As in [the mutual information argument](../rate/lift.md#1-a-row-drawn-from-the-union-fibre),
$$
      \mathbb E_I D(Q_{s,I}\Vert P_I)
        \ge D(\mu_s\Vert U)+\sum_{i\in J}\lambda_i D_2(z_{s,i}\Vert u_{s,i}).
$$
Indeed the left side is $D(\mu_s\Vert U)$ plus the mutual information between the list and $Y$. The independently sampled positions, coding the optional position by a null value when absent, give a lower bound by the sum of their individual mutual informations with $Y$. Conditional on a position selecting $i$, the bit of $Y$ at $i$ has probability $z_{s,i}$. Apply data processing and discard the nonnegative null contribution.

Average (3) over lists. Retain the contribution $0.001H_R$ from the initial entropy difference and use $H(P_I)\ge H_R$. Apply (4) and (6) at each subsequent position. Put $\nu=\sum_s(\beta_s b_s/B)\mu_s$ and write $\nu_i=\Pr_\nu(i\in X)$. Since $b_s\le2$, convexity gives
$$
  \frac B2 D(\nu\Vert U)+
        \sum_{i\in J}\lambda_i[\epsilon_i+B r_i(1/2-\nu_i)]\le\Delta_R .
$$
This holds for some law with the required joint trace for every choice of the multipliers. To get one law for all inequalities, take the vectors with first component $(B/2)D(\nu\Vert U)$ and remaining components $\epsilon_i+B r_i(1/2-\nu_i)$ over the compact simplex section with that trace. Add the nonnegative orthant to this compact image. The sum is closed and convex by convexity of divergence. If $(\Delta_R,0,\ldots,0)$ were outside it, strict separation would give nonnegative coefficients, with the first taken positive by a small perturbation since divergence is nonnegative. After normalization this contradicts the last display. This proves the bounds on $J$. On $R$ use the exact trace and $z_{s,i}\ge2p_i-p_i^2$.

Swapping any inverted masses on comparable rows preserves entropy and weakly raises all point frequencies. It can destroy the joint trace identity, so (5) is stated before such swaps. No part of (5) changes the underlying uniform frequencies of $F$.
