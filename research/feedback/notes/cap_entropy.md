# The capped-degree entropy and incidence model

The [degree-cap induction](capped_edge_bootstrap.md) gives a stable representative with the smallest possible ground size, $m$ members and all degrees at most $D$. Every direction has at least $e+3$ full edges and $e$ residual edges. Put
$$
L=m-n-2,\qquad k=D-n,\qquad q=L-k.
$$

The residual family omits the empty set, the full set and the $n$ maximal omissions. Let $F_a$ and $S_a$ count residual and marked members of rank $a$. Let $Y_{abu}$ and $W_{abu}$ count residual-to-residual and residual-to-marked ordered pairs by input sizes $a,b$ and union size $u$. The counts $Y_{abu}$ are symmetric in $a,b$. When $a\ne b$, each stored variable represents one prescribed orientation. All sums over ordered pairs include both orientations. The diagonal count is $Y_{aaa}=F_a$.

The integer model retains the rank, exterior-trace and marked-count identities from the existing rank manuscript. Coefficients arising from a leaf are increased from four to $e+2$, using the stronger degree difference. The [base inequalities](../caps/base.py) and the [audit of the additional inequalities](../orders/cap_model_audit.md) give the constraints used in the model.

The Gram matrices indexed by residual ranks are positive semidefinite. Their integer kernel is
$$
g_\ell(a,b,u)
=
\sum_{i=0}^{\ell}(-1)^i\binom{\ell}{i}
(a+b-u)_{\ell-i}(n-u)_{\ell-i}(u-b)_i(u-a)_i,
$$
where $(z)_r$ is the falling factorial and $(z)_0=1$.
To obtain this kernel, represent a set $A$ by the vector with coordinates
$$
\prod_{i=1}^{\ell}
\bigl(\mathbf 1_A(x_i)-\mathbf 1_A(y_i)\bigr)
$$
over ordered lists of $2\ell$ distinct points. For sets of sizes $a,b$ whose union has size $u$, the inner product of their vectors is $2^\ell g_\ell(a,b,u)$. Each archived integer vector $v$ therefore gives the valid linear inequality
$$
-\sum_{a,b,u}v_a v_b g_\ell(a,b,u)Y_{abu}\le0.
$$
Only these integer inequalities from the Gram matrices enter verification.

## Weighted input and output

All logarithms are natural. Give each residual row weight one and the empty member an integer weight $c\ge0$. Put $N=L+c$. Let $Z$ be the union of two independent normalized draws. With $\phi=(1+\sqrt5)/2$, the entropy lower bound is
$$
\begin{aligned}
N^2H(Z)\ge{}&
\phi(q+c)\bigl(N\log N-c\log c\bigr)\\
&+2e\phi\log2\left(nk-\sum_a aF_a\right)
+\mathcal D.
\end{aligned}
$$
Here $0\log0=0$. The deterministic-absence correction $\mathcal D$ is computed from the [recurrence retaining projected multiplicities](general_entropy_proof.md). The certificates use its unpriced form. The implementation conservatively replaces $\phi$ with $1.6180339$ and the degree coefficient $2e\phi\log2$ with $2.24e$.

The proof conditions on both input histories at each bit. The Chase–Lovett inequality gives the scalar main term. In every direction, $e$ disjoint residual edges contribute at least $2e\log2$ to the unnormalized entropy conditioned on every other bit. This gives the degree-deficit term. A deterministic absence in either parent supplies the additional factor $2-\phi$, which is rounded down to $0.381966$ in the recurrence. Extra mass on the empty set preserves each original deterministic-absence contribution.

The empty output has weight $c^2$. A residual output of original ordered multiplicity $w$ gains $2c$. A marked output keeps its original multiplicity. Thus output rank $u$ has mass
$$
T_u=\sum_{a,b}Y_{abu}+2cF_u
$$
and population $C_u=F_u+S_u$. Missing residual ranks have $F_u=0$. If $w_U$ is the weighted ordered multiplicity of a nonempty output $U$, convexity gives
$$
\sum_{U\in\mathcal F\setminus\{\varnothing\}}
w_U\log(w_U/L)
\ge
\sum_u T_u\log\!\left(\frac{T_u}{LC_u}\right).
$$
Zero-mass terms contribute zero. If $C_u=0$, then an actual family also has $T_u=0$.

For any positive rational $v_u$,
$$
T_u\log\!\left(\frac{T_u}{LC_u}\right)
\ge
T_u(1+\log v_u)-LC_uv_u.
$$
The certificates store these rational $v_u$. Directed rational bounds on logarithms make every retained coefficient an integer after clearing denominators.

## The dimension bound

The marked-row construction gives $n\le D$. The residual edge floor strengthens this to $n\le D-e$, since every residual degree is at least $e$ and at most $D-n$. Grounds at most fourteen are excluded by the upstream fourteen-point theorem.

For the remaining large grounds, a scalar output bound is sufficient. Sort all $m$ members in an inclusion-compatible order, starting with the empty set. If $w_i$ is the ordered mass of pairs whose union is the $i$th member, then
$$
\sum_{j\le i}w_j\le\min(N,c+i-1)^2.
$$
Both operands precede or equal their union, and the first $i$ members have input mass at most $\min(N,c+i-1)$.

The first output mass is fixed at $c^2$. Keeping this first mass fixed, the slopes of the lower convex envelope of the cumulative upper bounds give a lower bound on
$$
\sum_i w_i\log w_i.
$$
The proof by tangents and summation by parts is in the [star note](../orders/star_note.md#sorting-the-outputs-of-a-union). Comparing the resulting entropy upper bound against the lower bound excludes every ground $n\ge27$ with $n\le D-e$ in the eight-cap table.

The 96 integer certificates cover $15\le n\le26$ for all eight degree caps. Numerical optimization generated the candidate directions and multipliers. The [verifier](../caps/verify_cap.py) does not import any optimization or array library.

## The integer contradiction

After multiplying the valid inequalities by nonnegative integer multipliers, the verifier obtains
$$
a\cdot x\le b.
$$
The variables are nonnegative counts. Their five blocks have the following bounds on total mass.

| Variable block | Upper bound on total mass |
| --- | ---: |
| Residual pair variables excluding the diagonal pairs represented by $F_a$ | $L^2$ |
| Residual rank counts $F_a$ | $L$ |
| Mixed pair counts $W_{abu}$ | $(n+1)L$ |
| Marked rank counts $S_a$ | $n+1$ |
| Triple-cube choices | $L$ |

The first block includes pairs of distinct rows of the same rank. Its bound remains valid when only one orientation is stored for pairs of different ranks.

If $M_J$ is the total-mass bound for block $J$, then
$$
a\cdot x
\ge
\sum_{\text{blocks }J}
M_J\min\!\left(0,\min_{j\in J}a_j\right).
$$
A block with no retained coefficient contributes zero. The accepted certificates make this integer lower bound strictly larger than $b$.

## Dependencies

The cap induction uses the repository's 151-set theorem to establish $B(c)\le2c$ for $1\le c\le74$. It also uses the fourteen-point theorem and the local disjoint-triple result for counterexamples with at most 230 members. The latter is independent of the fourteen-point theorem once $n\ge15$. The new work does not rerun the two large upstream proof archives. Their exact replay guide is linked in the [package README](../README.md).

No theorem at an unproved degree cap is used in an earlier step. The certificate coverage driver checks the induction in increasing $D$.
