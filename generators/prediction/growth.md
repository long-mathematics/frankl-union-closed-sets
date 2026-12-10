## Two consequences for growing degrees

The two counting methods have different strengths when sizes and degrees grow. Here are general sufficient conditions. Write $D$ for the maximum degree, $d_v$ for the degree at $v$, and $b=1-2^{1-D}$ as in Chapter 1.

**A bound at each point.** For sizes $[s,L]$ with $s>D$ put
```math
\epsilon=(L-1)(D-1)\sum_{j=1}^{D} b^{s-j}+D b^{s-1}.
```
For any $v$ of degree $d$ and $\epsilon<1$,
```math
1-\frac{2^{-d}}{1-\epsilon}\le p_v\le1-2^{-d}.
```
Indeed use the deletion argument of Chapter 1 with the trivial absence bound one. The loss in group $j$ is bounded above by $(L-1)(D-1)b^{s-j}$ by the union bound. The final avoidance test loses at most $D b^{s-1}$. Thus each of the $2^d$ disjoint lists has size at least $(1-\epsilon)|\mathcal F_0|$. The upper bound follows by clearing the entire star of $v$. In particular all point frequencies approach their upper bounds uniformly if $LD^2 b^{s-D}\to0$. For fixed $D$ and $s=L\to\infty$ the error is exponentially small.

**An entropy criterion for existence.** In any linear system with $g$ generators of minimum size $s$, take $x\in(0,1)$ and $B=1-(1-x)^{D-1}$. For nonnegative weights $y_v$ with $\sum_{v\in e} y_v\ge1$ for every generator, a sufficient condition for some point to exceed frequency $p\le1/2$ is
```math
h(x)-F((1-x)B^s,x)>
 \frac1g\sum_v y_v\{h(p)+p\ln(2^{d_v}-1)\}. \tag{W}
```
Here $F$ is the binary entropy perspective in (L). For the lower bound, a generator omitted by independent sampling can be contained in the union with conditional probability at most $B^s$, since the stars at its points are disjoint. Conditioning each selection bit only on containment of its generator bounds its residual entropy by this $F$. For the upper bound apply the argument of (H) with the weights $y_v$. The local bound is nondecreasing up to $p=1/2$ at every positive degree. This proves (W).

For uniform size $k$ take $y_v=1/k$ and let $\bar d=gk/|V|$. Direct use of concavity, without a pointwise upper hypothesis, gives
```math
h(x)-F((1-x)B^k,x)\le\frac{\ln m}{g}\le
 \frac{\ln 2}{\bar d}+\widehat P\ln 2,\qquad
 \widehat P=\frac{\sum_v d_v p_v}{\sum_v d_v}.
```
Consider sequences with $\bar d\to\infty$ and $\liminf (\ln k)/D\ge\alpha>0$. For any fixed $x<\min(1/2,1-e^{-\alpha})$, we have $k(1-x)^{D-1}\to\infty$ and hence $B^k\to0$. Letting $x$ increase to the endpoint gives
```math
\liminf\widehat P\ge
 \frac{h(\min(1/2,1-e^{-\alpha}))}{\ln 2}.
```
In particular let $x_0$ solve $h(x_0)=(\ln 2)/2$ in $(0,1/2)$. Still assuming $\bar d\to\infty$, when the lower limit of $k^{1/D}$ exceeds $1/(1-x_0)\simeq1.12363$, some point exceeds half for every sufficiently late system. This existence condition allows unequal degrees. It does not provide the every-point conclusion of the projection method.
