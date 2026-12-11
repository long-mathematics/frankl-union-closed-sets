# Audit of the capped-degree rank model

The inequalities added by `exp.model2` are valid under the stated hypotheses. The formulas use an integer degree cap $D$, the surplus $s=m-2D>0$, stable column compression, at least $r_0=e+3$ full edges and at least $e$ residual edges in every direction. They do not require $m$ to be odd. The disjoint-triple constraints in `base.model` additionally use $n\ge15$ and $m\le230$ through the repository's overlap theorem.

## Capped projection bootstrap

The [capped-degree projection proof](../notes/capped_edge_bootstrap.md) is valid. Minimizing the number of distinct nonzero columns at fixed $(m,D)$ guarantees a directional edge even when no smaller-cardinality theorem at the same cap is available. The projected maximum degree is exactly $D-d$, where $d=\min_{z\ne i}(\delta_z+j_z)$. The zero-intersection argument gives $d\ge1$ and the earlier cap bound gives $r\ge2d+s-b(D-d)\ge2d+1$. The deletion argument excluding a minimizer with $j_z=1$ preserves closure and a nonempty top and uses only a cap strictly below $D$. Consequently $d\ge2$, and the stated full and residual edge floors follow. This remains valid when $m$ is even.

## Star bounds

For a center with $j$ leaves, each of its $r$ directional lower endpoints generates one row in each of the $2^j$ center-present trace cells. The full-star cell also contains $n-j$ distinct marks. Thus
$$
f_x\ge(2^j-1)r+n-j.
$$
This proves the `hmax` test. The expression is increasing in $j$ for $r\ge1$, so stopping the loop at its first failure is valid. No parity condition occurs.

For every leaf $y$ below this center,
$$
f_x-f_y\ge2^{j-1}r.
$$
The center occurs in $n$ marked rows and the leaf in $n-1$, so their residual degree difference is at least $2^{j-1}r-1$. This proves both `tot2` and `leaves`. In the latter, the coefficient $u-b-1-j$ is minus the number of leaves absent from the residual anchor whose center is present. Summing these counts is the sum of the residual center-leaf degree gaps.

Under the capped projection bootstrap there is also a maximal exterior witness with $j_z\ge2$ and $j_z\le(r-1)/2$. Its missing full-star lifts improve the center bound to
$$
f_x\ge(2^j-1)r+n-j+\lfloor r/2\rfloor.
$$
This optional stronger formula is valid for either parity as well, because the bootstrap supplies $r\ge2d+1$.

## The upper cube and local extensions

The source of `uppercube` is $M_x\cup\{x\}$, which is a member because a directional edge exists and can be joined to $M_x$. Promoting any subset of its leaves produces every row whose missing set is a subset of those leaves. For $h\ge2$ these rows are residual. Omitting $h$ leaves gives $\binom{j}{h}$ such rows. Missing sets from different stars are distinct, so summing over centers is valid.

For a residual member $A$, let $v(A)$ count its one-point extensions in the full family. Joining selected extensions gives $2^{v(A)}$ distinct supersets of $A$. Since $A$ is nonempty, all are counted by a point degree, giving
$$
v(A)\le\min(n-|A|,\lfloor\log_2D\rfloor).
$$
This proves `ecap`. At least $\binom{v(A)}h$ supersets have size $|A|+h$. For integers $v\ge0$, the supporting line of the discrete convex sequence $\binom vh$ at consecutive integers $j,j+1$ is
$$
\binom vh\ge\binom jh+(v-j)\binom j{h-1}.
$$
This proves every `up` inequality. The `above` bound is the same point-degree count applied to all supersets. The `promote` cut counts distinct one-point extensions obtained by adding a missing leaf whose center lies in $A$.

## Triple inequality

Fix a triple $T$. Let $d$ count its nonempty disjoint members and $z$ count its supersets. Fibers over the complement of $T$ are nonempty union-closed trace families containing $T$. Exactly $d+1$ are pure, so there are $z-d-1$ impure fibers. For a trace family $H$, put
$$
W(H)=\sum_{A\in H}(2|A|-3),\qquad
Q(H)=8\mathbf1_{\varnothing\in H}+3W(H)-|H|.
$$
Direct enumeration gives $Q(H)\ge0$ in each of the 45 pure cases and $Q(H)\ge2$ in each of the 45 impure cases. The empty-base fiber is $\{\varnothing,T\}$ and contributes 6. Therefore
$$
6+2(z-d-1)\le8(d+1)-m+3\sum_{i\in T}(2f_i-m)
\le8(d+1)-m-9s.
$$
Rearranging gives exactly
$$
m-4+9s+2z\le10d,
$$
which is the `triple` cut. The finite fiber enumeration was independently rerun and returned minima 0 and 2, each attained four times, and base-fiber value 6.

## Entropy accounting

The degree coefficient $2.24e$ is below $2e\varphi\log2$, the guaranteed scalar contribution from $e$ residual edges. Giving the empty set mass $c$ preserves this lower bound. The output masses are $Y_u+2cF_u$ in residual ranks, with their original pair masses at marked outputs and mass $c^2$ at the empty output. The `spec` formula for the entropy right-hand side has the correct normalization and rounding directions.

The boundary price also applies under the cap bootstrap. For each direction, the unique edge with a marked lower endpoint is $M_i\to M_i\cup\{i\}$. Its upper endpoint may be marked or residual. Every other full edge either is residual or has residual lower endpoint and marked upper endpoint. Hence
$$
r_i=e_i+E_i+1,
$$
where $E_i$ is counted by the appropriate $W_{a,a+1,a+1}$ terms. The full floor $r_i\ge e+3$ gives $(e+2-e_i)_+\le E_i$. Thus the boundary price used in `spec` pays for the correction routine's shortfall term.

This audit checks the mathematical cuts and their indexing in `base.py` and `exp.py`. The deeper multiplicity recurrence in `general_matched_entropy.py` needs its separate proof and audit. The old `base.entropy(n,L)` assumes the original odd minimum-size normalization and should continue to be bypassed for cap computations, as `spec` currently does.
