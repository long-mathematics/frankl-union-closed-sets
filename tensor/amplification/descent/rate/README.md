# Random traces with an absorbing row

[Simultaneous reweighting](lift.md) · [Descent lemma](../) · [Earlier random trace argument](../../../../research/weighted-projections-20261213/infimum-revised.txt) · [Rational interval checks](check.py) · [Replay](checked.txt) · [Research log](../../../../research/ongoing.md)

**Research draft for independent review, 13 December 2026.** Let $p$ denote the largest uniform point frequency of a finite union-closed family of $m$ distinct sets with nonempty union. Write $c$ for the infimum of $p$ over all such families. Use natural logs. If $c<1/2$, then along every sequence with $m\to\infty$,
$$
 \boxed{\displaystyle
   \liminf\frac{(p-c)\ln m}{\ln\ln m}
       \ge \frac{10c-1}{9}(1-2c).}                                  \tag{1}
$$
In particular the coefficient is at least $(1-2c)/3$ if $c\ge2/5$. The proof of (1) only needs the [golden-ratio lower bound](https://arxiv.org/abs/2211.11689) $c\ge(3-\sqrt5)/2$. It is independent of the large resampling certificates.

The random traces, weighting and separate copies for different projections are from [Long's revised note](../../../../research/weighted-projections-20261213/infimum-revised.txt). Here we take longer traces, limiting the exponential tilt used to measure the change in a trace. This can lose too much for unions of many draws. We give a small probability to the one-row family consisting of the whole ground. Its effect on the logarithm of product size grows with the number of draws, while its frequency cost is paid only once.

This improves the rate at the unknown true infimum. It gives no contradiction to $c<1/2$ and makes no assertion about a finite cutoff.

## 1. Weights and the gap for a trace

Write $L=\ln m$, $J=\ln L$, $q=1-c$ and $x=1-2c$. It suffices to treat subsequences with $\delta=p-c=O(J/L)$. For a uniform row $X$ write $p_i=\Pr(i\in X)$. There is a probability vector $w$ on points such that $S(X)=\sum_{i\in X}w_i$ satisfies
$$
 c\le\mathbb E S\le p,\qquad
 \sum_i w_i |p_i-c|\le2\delta,\qquad
 \mathbb E(S-c)^2\le q\delta+1/(\mathrm e L).                       \tag{2}
$$
Here $\mathrm e$ is the base of the natural logarithm.

Indeed take any finite mixture of nonempty union-closed subfamilies $A$ with $M=\mathbb E\ln|A|$. If $M>0$, replace the draw by the whole-ground singleton with probability $1-r$ for $0<r<M/L$. The mean log size becomes $rM$ while every product of at least two draws has mean log size at most $r^2 L$. The [descent lemma, §1](../#1-turning-a-gap-for-independent-draws-into-a-finite-family) gives $1-r+r\max_i\mathbb E p_i(A)\ge c$. Letting $r$ increase to $M/L$ gives $\max_i\mathbb E p_i(A)\ge c-(1-M/L)$, also true at $M=0$. Finite minimax yields one $w$ with
$$
           \mathbb E_A S\ge c+\ln(|A|/m)/L
$$
for every such $A$, with the expectation uniform on $A$. Applying this to the whole family gives the first two assertions in (2). Apply it to the subfamilies omitting $i$ with weights $w_i(1-p_i)$, ignoring zero weights. This gives $\mathbb E[(1-S)(S-c)]\ge-1/(\mathrm e L)$ and proves (2).

Fix $R=\ln(20/13)$ and take $k=\lfloor J/R\rfloor$. Sample a tuple $I$ of $k$ points independently from $w$ with replacement. Let $P_I$ be the law of the trace of $X$ and $Q_{s,I}$ the law of the trace of the union of $s$ independent rows. The coordinates of a tuple count with multiplicity. Put
$$
 \Lambda_s=\mathbb E_I\left[H(Q_{s,I})-H(P_I)+
                          D_{\rm KL}(Q_{s,I}\Vert P_I)\right],
 \qquad M=L-\mathbb E_I H(P_I)=L-O(k).
$$
The trace support is union-closed, so the divergence is finite. For a fixed tuple, draw a fibre using its probability under $P_I$. The log fibre size is $L+\ln P_I(y)$ at trace $y$. Every product of $s$ fibres lies in the fibre of their union. Averaged over the choice of tuple, this bounds the mean log product size by $M-\Lambda_s$.

For use in descent the tuple must be common to all the factors of any given product. Realize the average by approximating the tuple distribution by a finite list of rational proportions. Put one copy of the ground at each list position and draw its fibre independently, taking the Cartesian product of the fibres. A new draw uses the same list. Every copied point has its original averaged frequency. Normalize log sizes by the list length and pass to the limit. This is legitimate uniformly in $s$, since all the log sizes per position are in $[0,L]$ for a fixed family. In particular any strict uniform gap survives a sufficiently accurate finite list.

## 2. Limiting the tilt

For each fixed $s\ge2$ write $z_s=1-q^s$. We claim that for any fixed $0\le t\le t_*=\ln(20q/(13-20c))$,
$$
 \Lambda_s/k\ge h(q^s)-h(c)+z_s t-\ln(q+c\exp(t))-o(1),             \tag{3}
$$
where $h$ is binary entropy.

For the entropy term, condition each union bit on all preceding input bits of all $s$ rows. The omission forecasts at a step are iid, with mean $1-p_i$ for the point read there. By the [sharp additive product inequality, audit p. 3](../../../../research/weighted-projections-20261213/audit.txt), the expected binary entropy of their product minus that of one forecast is at least
$\min\{h((1-p_i)^s)-h(1-p_i),0\}$.
The chain rule gives this as a lower bound for the corresponding difference of entropy increments. This includes repeated points, for which both increments vanish. Average over $I$ and use (2) and continuity for each fixed $s$. Since $q^s\le c$, the bound per coordinate is $h(q^s)-h(c)-o(1)$.

For the divergence use the variational bound with test function $t$ times the number of ones in the membership trace. Its mean under $Q_{s,I}$ averaged over $I$ is $kt(z_s+o(1))$ by (2). By Jensen's inequality the averaged log moment under $P_I$ is at most
$$
 \ln\mathbb E_X(1+(\exp(t)-1)S)^k
      = k\ln B+\ln\mathbb E_X(1+u(S-c))^k,
 \quad B=q+c\exp(t),\quad u=(\exp(t)-1)/B .
$$
Here $1+uq=\exp(t)/B\le20/13$. In the binomial expansion use $|S-c|\le q$ and bound the sum of absolute terms of degree at least two by $(S-c)^2(1+uq)^k/q^2$. Thus the second expectation is at most
$$
  1+ku\delta + (20/13)^k\mathbb E(S-c)^2/q^2=O(1+J)
$$
by (2), since $(20/13)^k\le L$. Its logarithm is $o(k)$ from above. This proves (3).

## 3. Paying for higher orders

Set
$$
 \begin{aligned}
  z&=1-q^2,\quad u_*=\tfrac{20}{13}c,\quad
  \lambda=(10c-1)/9,\\
  F_0&=cq(2+2x^2/3)
      -\frac{c^2(6/13-c)_+^2}{2z(1-z)\max(x,1/13)},\\
  A&=xF_0,\qquad v=cF_0-R\lambda .
 \end{aligned}                                                     \tag{4}
$$
We show $0<A\le0.12$, $v>0.045$ and, for each fixed $s\ge2$,
$$
                   \Lambda_s/k+(s-2)v\ge A-o(1).                   \tag{5}
$$

For $s=2$ choose the tilt in (3) such that $c\exp(t)/B=\min(z,u_*)$. Without the cap the right side before the error is $cq\ln(q/c)$. Capping subtracts the binary divergence $D(z\Vert u_*)$ only when $z>u_*$. In this case $1/2<u_*<z$, so Taylor's formula bounds the divergence by $(z-u_*)^2/(2z(1-z))$. Also $z-u_*=c(6/13-c)$ and $x>1/13$ in this case. Use $\ln(q/c)=2\operatorname{atanh}(x)\ge2x+2x^3/3$ to get (5).

For $3\le s\le10$ take $t=t_*$. Then (3) reduces the claim to
$$
         R-h(c)+h(q^s)-q^s t_*+(s-2)v-A\ge0.                        \tag{6}
$$
The [rational checker](check.py) verifies this and $v>0.045$ on 1,181 intervals of length $10^{-4}$ covering $[0.3819,0.5]$. The smallest verified margin in (6) exceeds $0.0022$. Here are the bounds used in the calculation.

* For log arguments $y\in[1,10/3]$ use the first 12 terms of $2\operatorname{atanh}((y-1)/(y+1))$ and a geometric bound on the positive remainder.
* Use $h(c)\le\ln2-x^2/2$ by the second derivative, and $h(y)\ge y(1-\ln y)-y^2/(2(1-y))$ by expanding the logarithm. For $y=q^s$ use $-\ln y=s\ln(1/q)$.
* In (6) collect the $F_0$ terms with positive coefficient $(s-2)c-x$. For its lower bound in (4), $cq$ increases with $c$ and $z(1-z)$ decreases. Use independent endpoint bounds on the other factors. The tilt $t_*$ increases with $c$.

From (4), $F_0\le(1-x^2)(1+x^2/3)/2\le1/2$, so $0<A\le0.12$ by positivity of $v$ and $0<x<0.24$. For **all** $s\ge11$ the entropy contribution is at least $-k\ln2$, and the expected number of ones in the union trace is at least that for order 11. Apply the same moment calculation at $t_*$ to get, uniformly,
$$
      \Lambda_s/k \ge R-\ln2-q^{11}t_*-o(1).
$$
Since $R>0.43$, $\ln2<0.7$, $q^{11}t_*<0.01$ and $9v>0.405$, adding $9v$ is sufficient for (5) throughout the tail.

## 4. Descent with an absorbing row

In the construction of §1, independently replace each entire draw by the whole-ground singleton with probability $\tau=vk/L$ and write $r=1-\tau$. This is a valid probability for sufficiently large $m$. The changed maximum averaged frequency is $P'=p+(1-p)\tau$. The one-draw mean log size per copy is $M'=rM$, while the $s$-draw mean is at most $r^s(M-\Lambda_s)$. For $2\le s\le10$ the gap is therefore at least
$$
 (r-r^s)M+r^s\Lambda_s
      \ \ge\ k[(s-1)v+A-(s-2)v-o(1)]=k[A+v-o(1)].
$$
Here $M/L\to1$ and $k/L\to0$. For every $s\ge11$ the mean product log size is bounded above by
$$
 r^{11}\big[M-k(R-\ln2-q^{11}t_*-o(1))\big].
$$
This follows from the uniform tail estimate and $r^s\le r^{11}$, since the bracket is positive for large $L$. Expanding **only** $r^{11}$ gives the same gap as above by the last comparison in §3.

The uniform gap is eventually positive. Apply the descent lemma to the changed draw, using the rational approximation in §1 with arbitrarily small error. It gives
$$
 p+(1-p)vk/L\ge c\left(1+\frac{k}{rM}(A+v-o(1))\right).
$$
Since $p\to c$ and $k/J\to1/R$,
$$
  \liminf\frac{(p-c)L}{J}\ge
      \frac{cA-(1-2c)v}{R}=x\lambda ,
$$
which proves (1).

## 5. Comparison and replay

Write $\ell=\ln(q/c)$, $g=cq\ell$. The earlier [Corollary 4](../../../../research/weighted-projections-20261213/infimum-revised.txt) gives $cg/(h(c)+g)$. In the range used here $g\le x/2$ since $\operatorname{atanh}(x)\le x/(1-x^2)$. Also $h(c)+g\ge\ln2$, since its derivative is $2q\ell-1<0$ and its value at half is $\ln2$. Thus the earlier coefficient is at most $cx/(2\ln2)<\lambda x$. The log bounds and the last affine comparison are included in the checker.

From this directory, with Python 3.10 or later, run

~~~sh
python3 -IB check.py | diff -u checked.txt -
~~~

The interval tests verify the scalar constants only. The product construction, sharp additive entropy inequality and limiting argument are analytic inputs.
