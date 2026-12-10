# Sharpening the projection estimate by conditioning on edge directions

Continue with the setup and the entropy inequalities of edge_mixture.md.
Here $\gamma=2-\Phi$, $\kappa=\gamma/\Phi$, $C=\beta/L$, $z=1-a$,
$P=1-d$. All of $\Phi,\phi,\delta$ have their original golden-ratio values.
Assume $0<\beta\le1$ in this note. Write $a_i=q_A(i)$ and
$p_i=1-a_i$. For a random assigned pair $(v,T)$ we have
$\Pr(i\notin T)=a_i$ and we write $u=\lim\mathbb E p_v$. The single-
projection bounds continue to give
```math
s\le u,\qquad x\le z-Cu,\qquad
 q_Y(i)\ge a+C p_i-o(1).
```

**Claim.** We have
```math
d-a\ge\frac{C}{1+\sqrt{1+z/(4\Phi C)}}. \tag{A}
```
For $\beta=1$, in particular, $c>7.1$ by a further estimate below.

## Conditional entropy calculation

Fix $K\ge1$ and sample $K$ assigned pairs independently. Fix their values
for the entropy calculation. Condition each input on its own membership
bits at all $K$ directions, in addition to its preceding bits. This can only
decrease the conditional entropy of each union bit in the lower bound.
The two histories (including the extra bits) are independent. The new
one-input chain entropies $e'_X(i)$ for $X=A,Y$ are bounded by the
original ones, with total difference at most $K\log2$ for each law.

Call $i$ hit if $i\notin T$ for at least one chosen pair, and assign such
$i$ to the first such pair $(v,T)$. For this $i$, discard from the
square-root term of (2) the histories of each input omitting $v$. We
justify the error first. If $b_X(i)$ denotes the expected conditional
entropy on discarded histories (including their probability), then
```math
\sum_{i\text{ assigned to }(v,T)} b_X(i)
 \le \Pr(X_v=0)H(X\setminus T\mid X_v=0)
 \le \log r_v .
```
The first inequality is the chain rule on projected coordinates with
additional conditioning. The second follows from the edge projection.
The left side is zero for a null conditioning event. Thus
$\mathbb E\sum_i b_X(i)=O(K\log\log n)$ over the sampled list of pairs.
If $t$ denotes the conditional absence probability, the discarded part
of $\mathbb E\sqrt{t h(t)}$ at a coordinate is at most $\sqrt{b_X(i)}$.
The other factor in the product is at most $\sqrt{e_{X'}(i)}$. Hence
the sum of all discarded contributions for either the mixed or iid
calculation is $o(\log n)$ in mean by Cauchy–Schwarz, for fixed $K$.

For each hit coordinate put
```math
\xi_i=\Pr(A_i=0,A_v=1),\qquad \eta_i=\Pr(Y_i=0,Y_v=1).
```
For unhit coordinates take $\xi_i=a_i$, $\eta_i=q_Y(i)$. The retained
square-root factors for $A,Y$ are bounded by
$\sqrt{\xi_i e_A(i)}$, $\sqrt{\eta_i e_Y(i)}$, respectively.
The linear entropy terms of (2) retain *all* histories. Replacing $e'_X$
by $e_X$ in them costs only $O(K)$.

Set $D_i=(q_Y(i)-\eta_i)/C$, and $D_n=\sum_i D_i w_Y(i)$.
For hit coordinates,
```math
\xi_i\le p_v,\quad \eta_i\le p_Y(v)\le z-Cp_v+o(1),\qquad
 D_i\ge (2a-1)/C+p_i+\xi_i-o(1). \tag{B}
```
For the remainder of this proof of (A) we require $\beta\le1$, so that
$a\ge1/2$. Then $\xi_i\le a_iD_i+o(1)$ since
$a_i(p_i+\xi_i)-\xi_i=p_i(a_i-\xi_i)\ge0$.
By Cauchy–Schwarz the contribution of hit coordinates to the mixed
square-root sum divided by $\log n$ is at most
```math
\sum_{\rm hit}\sqrt{a_iD_i z\,w_A(i)w_Y(i)}+o(1)
 \le \sqrt{z s D_n}+o(1).
```
For unhit coordinates the mean normalized contribution is at most
```math
\sqrt{\sum_i a_i(1-a_i)^K w_A(i)}+o(1)
 \le 1/\sqrt{K+1}+o(1).
```
For the iid $Y$ calculation, the full retained normalized square-root sum
is at most $\sum_i q_Y(i)w_Y(i)-C D_n+o(1)$.

Average over the list. Choose subsequences on which $\mathbb E D_n$
converges for each fixed $K$ and then take a limit point $D$ as
$K\to\infty$. These quantities are bounded by $1/C$.
By concavity of the square root, (2) and the estimates just obtained,
```math
\begin{aligned}
 1&\ge x+a+C(1-s)-\gamma\sqrt{zsD},\\[0pt]
 1&\ge \Phi[a+C(1-x)]+\gamma C D .
 \end{aligned} \tag{C}
```
The second inequality is $x\ge P+\kappa D$. Together with the
projection bound and the first inequality it yields
```math
d-a\ge Cs+\kappa D,\qquad
 d-a\ge C(1-s)+\kappa D-\gamma\sqrt{zsD}.
```
Apply weight $\lambda=1/(1+\sqrt{1+z/(4\Phi C)})$ to the second and
$1-\lambda$ to the first. The excess above $\lambda C$ is nonnegative
by AM–GM, since $(1-2\lambda)C=\lambda^2 z/(4\Phi)$ and
$\gamma\Phi=1/\Phi$. This proves (A) for $0<\beta\le1$.

## An additional gain for $\beta=1$

For every $K$ the first sampled pair alone gives
```math
\mathbb E D_i\ge
 \mathbb E[1_{i\notin T}(p_i+p_v)]-o(1)
 \ge a_i p_i+(u-p_i)_+-o(1)
 \ge u a_i-o(1).
```
Here the first inequality uses $\eta_i\le p_Y(v)$ and $a=1/2$.
The second uses $0\le p_v\le1$ and $\Pr(i\in T)=p_i$.
The third follows by considering $p_i\ge u$ and $p_i<u$ separately.
Thus $D\ge u x\ge s x$.

Suppose $L\le5.1$. Then $P=1-\delta L>0.398$ and $\kappa>0.236$.
By (C) and the projection bound,
```math
0.5\ge x+s/L\ge P/(1-\kappa s)+s/L .
```
Since $0.398/(1-0.236\cdot0.342)+0.342/5.1>0.5$, this forces
$s<0.342$. But (C) and AM–GM also give
```math
1\ge P+0.5+(1-s)/L+\kappa D-\gamma\sqrt{sD/2}
 \ge P+0.5+(1-s)/L-s/(8\Phi)
 >0.398+0.5+0.658/5.1-0.342\cdot0.619/8>1 .
```
This contradiction gives $c>7.1$.

In the multiple-edge extension at the end of [the projection note](edge_mixture.md), $\beta$ may exceed one. In that case one may thin to $\beta=1$ for this argument. The
unconditioned bound of edge_mixture.md continues to apply to $\beta>1$
without thinning.
