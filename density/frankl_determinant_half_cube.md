# A quantitative determinant inequality at half density

Research draft · 10 December 2026

This is a partial result on the proposed determinant route to Frankl's conjecture. At the density considered here the ordinary frequency conclusion is known. The point of this argument is to control the full determinant, including rows with many zero Möbius coefficients.

## 1. Statement and reduction

Let $\mathcal F$ be a union-closed family on its nonempty union $[n]$, containing $\varnothing$. Write $N=|\mathcal F|$ and $`d=\max_i|\{A\in\mathcal F:i\in A\}|`$. Work on its intersection-closed complement family $\mathcal H$, with Möbius function $\mu$. For $C\in\mathcal H$, $D\in\mathcal H$ with $D\subseteq C$, put
```math
m_C(D)=|\{X\in\mathcal H:C\cap X=D\}|,\qquad
K_C=\sum_{D\subseteq C}\frac{\mu(D,C)^2}{m_C(D)},\qquad
\Delta=\prod_{C\in\mathcal H} K_C.
```
All sums indexed by $C,D$ are over closed sets unless indicated otherwise.

**Theorem.** If $N\ge2^{n-1}$, then
```math
N^{N-2d}\le\Delta\le1. \tag{1}
```
The upper bound holds for all densities. The lower bound would imply Frankl at any density where it holds.

For the upper bound form the matrix $M_{C,X}=\mu(C\cap X,C)/m_C(C\cap X)$. Expand the row function $f_C(Y)=\mu(Y,C)/m_C(Y)$ as $\sum_{D\subseteq Y}b_{CD}$ for $Y\subseteq C$. Möbius inversion gives $b_{CC}=K_C$. Thus $M$ factors as a triangular matrix with diagonal $K_C$ times the inclusion matrix $(\mathbf1_{D\subseteq X})$ of determinant one. Since each squared row norm is $K_C$, Hadamard gives $\Delta\le\sqrt{\Delta}$. This is the meet version of [Lindström's identity, as presented by Altınışık, Sagan and Tuğlu](https://arxiv.org/abs/math/0406155).

For a uniform $X\in\mathcal H$ write $p_i=\Pr(i\in X)$, $q=\min_i p_i=1-d/N$, $s=\sum_i(p_i-q)$. Write $L=\log 2$, $r=2^n/N\in[1,2]$, $\rho=\log r$, with natural logarithms. Define the loss
```math
D_C=2|C|L-\log(N K_C).
```
Averages over $C$ below are uniform. The lower bound in (1) is equivalent to
```math
\mathbb E D_C\le 2q\rho+2Ls. \tag{2}
```
We use $q\le1/2$ at this density. For completeness, put $f=2\mathbf1_{\mathcal H}-1$ on the uniform sign cube, $+1$ indicating presence. If every $p_i>1/2$, every singleton Fourier coefficient $b_i=2(N/2^n)(2p_i-1)$ is positive and less than one. Each missing set has at most one immediate superset in $\mathcal H$. Counting rising edges therefore gives $I(f)+\sum b_i\le4(1-N/2^n)$, where $I$ is total influence. Parseval gives a lower bound of $8(N/2^n)(1-N/2^n)+\sum b_i(1-b_i)$, a contradiction. This is the half-density argument of [Karpas](https://arxiv.org/abs/1708.01434).

## 2. Closure fibers and Möbius coefficients

Write $\mathrm{cl}(S)$ for the least closed superset of $S$, and
```math
J_C=\{T\subseteq C:\mathrm{cl}(C\setminus T)=C\},\qquad g_C=|J_C|.
```
These families are downward closed, and $\sum_Cg_C=2^n$. On functions on the $k$-cube define
```math
Tf(W)=\sum_{T\subseteq W}(-1)^{|T|} f(T).
```
For $f=\mathbf1_{J_C}$, $(-1)^{|W|}Tf(W)$ equals $\mu(C\setminus W,C)$ if $C\setminus W$ is closed, and is zero otherwise. Indeed, for $D=C\setminus W$, sum $`(-1)^{|S\setminus D|}\mathbf1_{\{\mathrm{cl}(S)=C\}}`$ over $D\subseteq S\subseteq C$. Replace the indicator by $\sum_{E:\mathrm{cl}(S)\subseteq E\subseteq C}\mu(E,C)$. Only $E=D$ survives.

**Support bound.** If $f(\varnothing)\ne0$ and $`g=|\mathrm{supp}\, f|`$, then
```math
|\mathrm{supp}\, Tf|\ge 2^{k-\lfloor\log_2g\rfloor}.
```
Induct from $k=0$. Splitting at the last bit gives inputs $f_0,f_1$ and outputs $Tf_0,T(f_0-f_1)$. If $f_1(\varnothing)=0$, both new input functions have nonzero value at the empty set and support size at most $g$. Add the two inductive bounds. Otherwise the smaller support among $f_0,f_1$ has size at most $g/2$, and the total output support is at least the support of either $Tf_0$ or $Tf_1$, the latter being the difference of the two outputs. This proves the claim.

Since $m_C(D)\le2^{n-|C|}$ and the nonzero coefficients are integers, we obtain
```math
D_C\le \rho+\lfloor\log_2 g_C\rfloor L. \tag{3}
```
We also have $N K_C\ge(\sum_D|\mu(D,C)|)^2$ by Cauchy–Schwarz. More generally the sum of the terms $N\mu^2/m$ on any trace event of probability $a$ is at least the square of the corresponding absolute sum divided by $a$.

Here are the small cases, with bits denoting the deletion mask $W$.

* For $g=1$ all coefficients have magnitude one, giving $D_C\le0$.
* For $g=2$ the transform is $1-x_i$ for a unique $i$. Its support has $2^{|C|-1}$ traces, all retaining $i$. Hence $D_C\le\log(4p_i)$.
* For $g=3$ the transform is $1-x_i-x_j$. Let $a=\Pr(00)$ and $b=\Pr(11)$ for this pair in $X$. There are $2^{|C|-2}$ terms in each of these two cells. Thus $D_C\le\log(16ab/(a+b))$.
* For $g=4$ the transform is either $1-x_i-x_j-x_k$, of uniform mean square one, giving $D_C\le\rho$, or $(1-x_i)(1-x_j)$, giving $D_C\le\log(16b)$. Call the latter a square.
* For $g=5$ the transform is one minus four bits, or $(1-x_i)(1-x_j)-x_k$. Both have uniform mean square at least $1/2$, giving $D_C\le\rho+L$.

The list follows immediately by enumerating downward closed families of order at most five. In particular $D_C\le(g_C-1)L$ for $g_C\ge3$.

## 3. Reduction to an exceptional pair

Put $t=1/2-q-s$. Suppose first that $t\le0$. For $g=2$ the excess over $(g-1)L$ is at most $`(\log(2p_i))_+`$. All such rows labelled by $`i`$ contain $`i`$. The chord inequality $`p\log(2p)\le2L(p-1/2)`$ on $`[1/2,1]`$ gives
```math
\mathbb E D_C\le(r-1)L+2L\sum_i(p_i-1/2)_+.
```
Here $s-\sum_i(p_i-1/2)_+\ge1/2-q$, either from any index with $p_i\ge1/2$ or directly from $t\le0$. Since $(r-1)L\le\rho\le L$, (2) follows.

Now assume $t>0$. Then every $p_i\le1/2-t$. We have $t\le3/16$. For $n\le3$ this follows from the presence of the top and the $N-2$ other nonempty proper sets, so the average bit frequency is at least $(n+N-2)/(nN)$. For $n\ge4$, the average rank of a family of at least half the cube is at least the average rank of the lowest half. For $`Y\sim\mathop{\mathrm{Bin}}\nolimits(n,1/2)`$ the latter is $n/2-\mathbb E|Y-n/2|$. With $j=\lfloor n/2\rfloor$ one has $\mathbb E|Y-n/2|/n=\binom{2j}j/(2\cdot4^j)\le3/16$, by telescoping the lower binomial tail.

It suffices to prove $\sum_C S_C\ge0$ for
```math
S_C=(g_C-1)(1-2t)L-D_C,
```
since $(r-1)(1-2t)L\le(1-2t)\rho\le 2q\rho+2Ls$. By the small cases and (3), only $g=3$ and squares can have negative slack. For $g=2$ use $\log(1-2t)\le-2tL$. For $g\ge6$ use $(1+\lfloor\log_2g\rfloor)/(g-1)\le3/5$, by checking $6$ and successive powers of two.

For such a pair $i,j$ put $\epsilon=\Pr(i\ne j)$, meaning that their membership bits differ. We have $a+b=1-\epsilon$, $a-b\ge2t$, $a\le r/4\le1/2$, so $\epsilon\ge2t$. Both types of row satisfy
```math
-S_C\le V:=4Lt+\log\left(1-\epsilon-\frac{4t^2}{1-\epsilon}\right).
```
For $g=3$ use $4ab=(a+b)^2-(a-b)^2$. For a square the bound $6Lt+\log(1-\epsilon-2t)$ suffices, since $\log(1+2t/(1-\epsilon))\ge2tL$ by concavity on the unit interval. Here $2t\le a-b\le a+b=1-\epsilon$. Also
```math
V\le 4Lt+\log\frac{1-4t}{1-2t}-(\epsilon-2t)
 \le(4L-2)t-6t^2-(\epsilon-2t). \tag{4}
```
The first inequality follows by differentiating in $\epsilon$, the second from the logarithm series.

If any slack is negative, $V>0$ forces $t<1/10$ by the first bound of (4), negative at $1/10$ and decreasing thereafter. Also $\epsilon<1-\exp(-4Lt)<1/4$. There is only one such pair, since two distinct pair agreements hold together on at most a quarter of the ambient cube, hence with probability at most $1/2$ under $\mathcal H$. All negative rows contain this pair, so their total deficit is at most $NV/2$.

## 4. Matching the missing sets

Fix the exceptional pair. Write $\lambda=2L-1-3t>0$. For every row with $g\ge4$ other than a square of the exceptional pair, we have
```math
S_C\ge\lambda(g_C-3). \tag{5}
```
For any other square its mismatch probability is at least $1/2-\epsilon$. Thus
```math
S_C\ge-6Lt-\log(1/2+\epsilon-2t)
 \ge L-[6L+2(4L-2)]t\ge\lambda.
```
Here use $V>0$ in (4) and $t<1/10$. For the three-singleton case at $g=4$ and for $g=5$ the small bounds suffice. For $g\ge6$ the ratio $S_C/(g-3)$ is bounded below by the smaller of $(2-10t)L/3$ and $(3-14t)L/5$. Indeed on each dyadic block the bound from (3) is increasing in $g$, and at successive powers $2^k$, $k\ge3$, it is increasing in $k$. Both displayed values exceed $\lambda$ on $[0,1/10]$.

Let $\alpha,\beta$ be the numbers of missing sets in the $00,11$ cells respectively, divided by $N$, and put $w=1-r/2$. Thus $\alpha+\beta=\epsilon-w$ and $\beta-\alpha\ge2t$. Fix any third coordinate $k$ (for $n<3$ we cannot have $t>0$). Counting the ambient agreement sets containing $k$ gives
```math
1/2-p_k=w/2+\frac{\#\text{ missing agreements containing }k}{N}
                   -\frac{\#\text{ present mismatches containing }k}{N}.
```

Assign each missing $11$ set to its closure $C$. For each such $C$ match as many of the assigned sets as possible injectively to the available closed deletions $`C\setminus\{i\}`$ and $`C\setminus\{j\}`$. These matched images preserve membership of $k$ whenever the input contains it. Images from different rows are distinct, since restoring the missing bit recovers $C$.

If $m$ of the two deletions are absent, each of these $m$ deletions has closure $C$. At most $g_C-1-m$ missing $11$ sets are assigned there, with $2-m$ images available. Thus the unmatched number $u_C$ is at most $(g_C-3)_+$. An exceptional square has no missing $11$ generators, so $u_C=0$ there. Set $u_C=0$ also for rows outside the $11$ cell. By the counting identity,
```math
\frac{\sum_Cu_C}{N}\ge t-w/2-\alpha\ge 2t-\epsilon/2.
```
Every unmatched item is therefore paid for by at least $\lambda$ in positive slack, by (5). Finally (4) and $\lambda\le1$ give
```math
V/2\le \lambda t-(\epsilon-2t)/2
       \le\lambda(2t-\epsilon/2).
```
The total slack is nonnegative. This proves (2) and finishes (1).

## Scope

The determinant upper bound alone does not force the conjecture. The density hypothesis enters here through the budget $\rho\le\log 2$, the small multiplicities of the closure fibers on average and the uniqueness of an exceptional pair. An extension to sparse families must replace those steps or find a different lower bound.
