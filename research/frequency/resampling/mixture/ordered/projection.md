# An entropy bound over consecutive coordinates

[Frequency calculation](README.md) · [Entropy allocation theorem](../../../../../tensor/decision-trees/moments/) · [Research log](../../../../ongoing.md)

**Research draft, 13 December 2026.** We give a constraint on the forecasts that can occur together along a coordinate order. It applies to any probability law $X$ supported on a nonempty union-closed family $F$. Put $\Delta=\ln |F|-H(X)$. Use natural logs, with $h$ the binary entropy in nats. No common marginal is needed here.

Read coordinates in a deterministic order, choosing at each step one with **largest conditional entropy** among those remaining. This compares entropies averaged over the entire past. The next coordinate does not depend on the realized answers. Use any fixed tie rule. Renumber in this order, writing
$$
 x_i=\Pr(i\notin X\mid X_{<i}),\qquad e_i=\mathbb E h(x_i).
$$
The $e_i$ are nonincreasing since revealing a bit cannot increase any remaining conditional entropy.

For $0<\rho<1$ put $a=2^{-\rho}$ and define the nonnegative function
$$
 g_\rho(x)=
 \begin{cases}
 0 & 0\le x\le1/2,\\
 \rho(\ln2-h(x)) & 1/2\le x\le a,\\
 (1-\rho)h(x)-(1-x)\ln(a/(1-a)) & a\le x\le1 .
 \end{cases}
$$
It is continuous. The last piece is concave and ends at zero.

**Theorem.** For any nonempty consecutive interval $I$ of indices, with first index $t$ and last index $u$,
$$
 \boxed{\displaystyle
 \sum_{i=t}^u\left(\mathbb E g_\rho(x_i)+e_i-e_t\right)
 \le \rho\left(\Delta+\sum_{i>u} e_i\right).}                        \tag{1}
$$

For instance, on a uniform family, a stretch with all $e_i$ equal and no remaining entropy can have no omission forecasts strictly between half and one. In contrast a calculation that tests coordinates separately must admit such forecast laws. The positive right side in (1) quantifies the cost of using the constraint away from the end of the order.

## 1. A single projected law

Let $Y$ have any law on a nonempty union-closed family $G$, with point probabilities $p_i$. Write $\lambda=\rho/(1-\rho)$. We claim
$$
 H(Y)\le \sum_i J(p_i)+\lambda(\ln|G|-H(Y)),\qquad
 J(p)=h(p)-\frac{g_\rho(1-p)}{1-\rho}.                               \tag{2}
$$

Use the [simultaneous entropy allocation, (3)](../../../../../tensor/decision-trees/moments/#2-a-simultaneous-entropy-allocation). Keep the numbers $r_i$ in bits, so $0\le r_i\le1$ and $\sum r_i\le\log_2 |G|$. Write $s_i$ here for the entropy allocations converted to nats. Then
$$
 \sum s_i=H(Y),\qquad
 s_i\le h(p_i),\qquad
 s_i\le r_i\,h(\min(p_i/r_i,1/2)),\qquad s_i\le r_i\ln2.
$$
For each point we have $s_i-\lambda(r_i\ln2-s_i)\le J(p_i)$. For $p_i\ge1/2$ this follows at once. For $p\le1/2$ maximize over $0\le r\le1$ the expression
$$
 (1+\lambda)r\,h(\min(p/r,1/2))-\lambda r\ln2,
$$
using zero at $r=0$. Up to $r=2p$ the slope is $\ln2$. Afterwards the slope is $-(1+\lambda)\ln(1-p/r)-\lambda\ln2$, decreasing in $r$. The maximum occurs at $r=\min(1,p/(1-a))$, with $p=0$ immediate. Its value is
$$
 J(p)=
 \begin{cases}
 (1+\lambda)p\ln(a/(1-a)) & p\le1-a,\\
 (1+\lambda)h(p)-\lambda\ln2 & 1-a\le p\le1/2 .
 \end{cases}
$$
This proves (2) by summing.

The function $J-(1+\lambda)h$ is convex. It is linear minus a multiple of entropy on the first region, constant on the middle region and $-\lambda h$ above half. The derivatives agree at the junctions.

## 2. Conditioning on the beginning of an interval

Fix a realized prefix $X_{<t}=y$. The family of possible completions in $F$ is union-closed after removing this prefix, and projecting it to $I$ gives a union-closed family $G_y$. Let $P_i=\Pr(i\in X\mid X_{<t})$ for $i\in I$. Apply (2) conditionally and average. Since $\sum_y |G_y|\le|F|$, the cross entropy comparison using weights proportional to $|G_y|$ gives
$$
 H(X_{<t})+\mathbb E\ln|G_{X_{<t}}|\le\ln|F|.
$$
Consequently
$$
 \sum_{i=t}^u e_i\le\sum_{i=t}^u\mathbb E J(P_i)
                +\lambda\left(\Delta+\sum_{i>u}e_i\right).            \tag{3}
$$

Now $P_i$ is the conditional expectation of $1-x_i$ given $X_{<t}$. By the convexity from §1,
$$
 \mathbb E J(P_i)\le\mathbb E J(1-x_i)
   +(1+\lambda)(\mathbb E h(P_i)-e_i)
 \le\mathbb E J(1-x_i)+(1+\lambda)(e_t-e_i).
$$
The last inequality is the reason for maximizing the conditional entropy when selecting point $t$. Substitute into (3) and multiply by $1-\rho$ to prove (1).

## 3. A lower bound compatible with linear interpolation

For $1/2<c\le a$ let $y=c-1/2$ and choose $l$ with $(c+1/2)/2\le l<c$. On $[0,l]$ use zero. On $[l,1]$ use the two line segments joining
$$
 (l,0),\qquad (c,2\rho y^2),\qquad(1,0).
$$
This function is at most $g_\rho$. Indeed $\ln 2-h(x)\ge2(x-1/2)^2$ by the second derivative. The rising segment is bounded by the tangent of the quadratic at $c$ on $[l,c]$, and the descending segment is below the quadratic through $a$. On $[a,1]$ use concavity and the shared endpoint at one.

If $l$ is a grid point, we may take the values of this function at the grid points and interpolate linearly once more. This still gives a lower bound since the two segments form a concave function on $[l,1]$. In particular the entropy verifier need not split the grid at $a$ or $c$. Every use of (1) remains valid if $g_\rho$ on the left is replaced by this lower bound or if $e_t$ there is replaced by a larger endpoint.
