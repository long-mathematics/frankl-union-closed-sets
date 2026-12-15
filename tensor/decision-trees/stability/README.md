# A frequency correction to Reimer's average size bound

Research draft for independent review · 14 December 2026 · [Decision trees](../) · [Exact checks](check.py) · [Output](checked.txt) · [Research log](../../../research/ongoing.md)

For a uniform row $X$ in a nonempty finite union-closed family of $m$ sets, let $p_i=\Pr(i\in X)$ and $P=\sum_i p_i$. Use bits for entropy, write $h$ for binary entropy, and put $\lambda=1-h(3/4)$. We obtain

$$
 \boxed{\quad 2P-\log_2 m\ \ge\
 \frac{1}{3+2\lambda}\sum_i 2p_i(1-2p_i)_+^2 .\quad}                 \tag{1}
$$

Thus near equality in [Reimer's theorem](https://doi.org/10.1017/S0963548302005230) forces most incidences onto points of frequency close to half. Indeed the left side also dominates $\sum_i(2p_i-1)_+$ by the prediction bound below. Both conclusions hold for increasing row probabilities with $H(X)$ replacing $\log_2 m$.

A stronger parameterized estimate gives the following restriction on the $0.425$ problem. If every $p_i\le0.425$ and $m>1$, then
$$
 \log_2 m < 0.9762981\cdot 2P\le 0.829854\, n,
$$
where $n$ is the number of points. The direct average size bound gives $0.85n$. Section 4 lets us discard a trace of small entropy. There is no bound here on $n/\log_2 m$ from above, so the unrestricted frequency question remains open.

## 1. Two copies and the choice of where to couple them

We allow a finite random label $E$. Given the label, the row is drawn from a nonempty union-closed family $F_E$ on a common finite ground with probabilities nondecreasing under inclusion. All $p_i$ are averaged over the labels. Put
$$
 L=H(X\mid E),\quad D=2P-L,\quad
 B_i=2p_i(1-2p_i),\quad C_i=4\lambda p_i^2 .
$$
Let $J$ be an upper bound on $H(X\cup Y\mid E,E')$ for the couplings below with independent labels. We can always use
$$
 J=\mathbb E\log_2|F_E\vee F_{E'}|,
$$
where the product consists of all unions of one row from each family. For a single family with increasing probabilities $\mu$ we can take $J=L$. Indeed the union belongs to the family and has probability under $\mu$ at least $\mu(X)$, so its entropy is at most its cross entropy against $\mu$, at most $H(X)$.

For any $U>0$ and **separate** choices $0\le u_i\le U$ we claim
$$
 \boxed{\displaystyle
 \sum_i\left[B_i u_i-C_i(u_i-1+e^{-u_i})\right]
       \le (1+3U)D+U(J-L).}                                         \tag{3}
$$
The idea is to draw two independent prefixes, then use the same uniform random number for the two bits at each later position. The prefixes give different conditional probabilities of membership. The union takes the larger probability, giving extra entropy when these two probabilities differ and stay below half. We average over the time at which each point enters the prefix.

For an arbitrary fixed order let $q_i$ be the conditional probability of membership given the label and the preceding input bits. Set
$$
 a(x)=(2x-1)_+,\qquad g(x)=h(x)-2\min(x,1-x)\ge0,\qquad
 A_i=\mathbb E a(q_i).
$$
Apply the [decision-tree inequality (1)](../#1-prediction-and-entropy) for each label, skipping determined bits. The prediction error is $\mathbb E\min(q_i,1-q_i)=p_i-A_i$. Hence
$$
 L\le 2P-\sum_i A_i,\qquad
 \sum_i\mathbb E g(q_i)=2\sum_i A_i-D\le D .                          \tag{4}
$$
Jensen gives $\sum_i a(p_i)\le D$. These estimates hold for every order.

## 2. A fixed prefix

Fix $T$ and an order reading $T$ first. Sample the labels and the two prefixes independently. For each subsequent bit take a fresh uniform random number on $[0,1]$ and compare it with the respective forecasts $q_i,q'_i$ to generate both bits. Given both input histories, each marginal transition is its own prescribed transition. Chain rule bounds the output entropy from below by summing the entropy of each union bit given both histories and both labels.

**Inside the prefix.** The forecasts $x,y$ are independent copies of $q_i$. The entropy in question is the expectation of $h(x+y-xy)$. This function is concave separately in either variable. Round each forecast independently to adjacent endpoints from $0,1/2,1$ preserving its conditional mean. This can only decrease the expectation. The probabilities of $1,1/2,0$ after rounding are $A_i,2(p_i-A_i),1-2p_i+A_i$. Thus the expected entropy is at least
$$
 4(p_i-A_i)(1-p_i)-4\lambda(p_i-A_i)^2
 \ \ge\ 2p_i+B_i-C_i-4A_i .                                         \tag{5}
$$

**After the prefix.** Now the union bit has probability $\max(x,y)$. Since $h(z)\ge 2z-2a(z)$, its expected entropy is at least
$$
 2p_i+\mathbb E|x-y|-4A_i .
$$
Put $r=\Pr(i\in X\mid E,X_T)$ and let $s$ be the corresponding forecast for the second copy. Conditional on both prefixes and labels, the expectations of $x,y$ are $r,s$ by the marginal transitions. Thus $\mathbb E|x-y|\ge\mathbb E|r-s|$, and $r,s$ are independent copies.

Write $v(r)=\min(2r,1)$. Since $|v(r)-v(s)|\le1$,
$$
 \begin{aligned}
 \mathbb E|r-s|&\ge\mathbb E[(r-s)(v(r)-v(s))]\\
 &=2p_i(1-\mathbb E v(r))-2\mathbb E[r(1-v(r))]\\
 &\ge B_i-\mathbb E g(r).
 \end{aligned}                                                       \tag{6}
$$
Indeed $v(r)\le2r$ and $2r(1-v(r))\le g(r)$ by $h(r)\ge4r(1-r)$. For the latter entropy bound expand $1-h((1+t)/2)$ in powers of $t^2$. The coefficients $1/[(2k)(2k-1)\ln 2]$ for $k\ge1$ are positive and sum to one, so the series is at most $t^2$ on $[-1,1]$.

Let $g_i(T)=\mathbb E g(r)$. For **any** set $S$ containing $T$ we may drop the absolute difference for points outside $S$. Summing, using (4) and subtracting $2P$ gives
$$
 \sum_{i\in S} B_i-\sum_{i\in T} C_i
 \ \le\ 3D+J-L+\sum_{i\in S\setminus T}g_i(T).                       \tag{7}
$$

## 3. Averaging the prefix

For $0\le t\le U$ take $S(t)=\{i:t\ge U-u_i\}$. Independently assign each point an arrival time $t_i=U-u_i+Z_i$, where the $Z_i$ are independent exponentials of mean one, independent of all row draws. Take $T(t)=\{i:t_i<t\}$. Apply (7) for each fixed realization and integrate in $t$.

The expected times spent in $S$ and $T$ by point $i$ are $u_i$ and $\int_0^{u_i}(1-e^{-x})\,dx=u_i-1+e^{-u_i}$ respectively. Also
$$
 \int_0^U \mathbb E\sum_{i\in S(t)\setminus T(t)}g_i(T(t))\,dt
 =\mathbb E\sum_{i:t_i\le U} g_i(\{j:t_j<t_i\})\le D .
$$
For equality fix all other times. After the starting time of $i$, its probability of still waiting equals its arrival density. The inequality is (4) for the order of arrivals, with nonnegative terms after $U$ omitted. This proves (3).

To get (1) take $J=L$, $U=1/(2\lambda)$, $b_i=(1-2p_i)_+$ and $u_i=2Ub_i/(1+b_i)$. The summand for $p_i<1/2$ divided by $2p_i$ when positive is at least
$$
 b_i u_i-\lambda(1-b_i)u_i^2/2
 = U b_i^2\frac{1+3b_i}{(1+b_i)^2}\ge U b_i^2
$$
by $e^{-u}\le1-u+u^2/2$. Zero frequencies contribute zero. Divide by $1+3U$.

## 4. A frequency cap and an exterior trace

If $p_i\le p$ for all points, use $u_i=U$ throughout. Then
$$
 L\le 2P(1-\delta)+\frac{U}{1+3U}(J-L),\qquad
 \delta=\frac{(1-2p)U-2\lambda p(U-1+e^{-U})}{1+3U}.                  \tag{8}
$$
At $p=17/40$ and $U=\ln 2$ the [rational calculation](check.py) gives $\delta>0.0237019$, proving (2).

For an arbitrary uniform family let $R$ be any exterior set of points and $I$ its complement. Take as label the trace on $R$, with probability law $\pi$. Erase $R$ in each fibre and use the remaining points in (8). Now $L=\log_2 m-H(\pi)$, $P=\sum_{i\in I}p_i$ and only the points in $I$ need satisfy the frequency cap. If $\sigma$ is the law of the union of two independent exterior traces then
$$
 J-L\le H(\pi)-H(\sigma)-D_{\rm KL}(\sigma\Vert\pi)
$$
for the product-size choice of $J$. Indeed each product lies in the fibre of its exterior union $z$, of size $m\pi(z)$. In particular $J-L\le H(\pi)$.

Assume the [low-frequency trace estimate](../../amplification/descent/orders/traces.md) and that the true infimum $c$ of maximum frequency lies in $(2/5,0.425]$. Along any sequence tending to $c$, take $R=\{i:p_i\le1/3\}$. Then $H(\pi)=o(\log_2 m)$. By continuity in the cap, using the actual maximum even if it approaches $0.425$ from above,
$$
 \liminf\frac{\#\{i:p_i>1/3\}}{\log_2 m}\ \ge\
 \frac{1}{0.85(1-\delta(0.425,\ln2))}>1.20503 .
$$
This last deduction uses the extra trace estimate. The correction (1) and finite cap (2) are independent of it.

## 5. Checks and scope

Run `python3 check.py` from this directory. In addition to the rational bounds at the cap, the script tests (1) and (3) on every nonempty union-closed family on four labelled points. It tests (3) on every unordered pair of nonempty union-closed families on three points with equal label weights, uniform conditional laws and the product-size bound for $J$. The tests of (3) take $U=\ln 2$ and maximize the left side over $u_i\in\{0,U\}$. The log bounds for integer sizes use integer powers. These tests check examples only. The argument for general parameters is analytic.
