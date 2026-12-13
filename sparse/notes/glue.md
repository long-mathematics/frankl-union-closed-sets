# An infinitesimal gluing criterion

**Update of 13 December 2026.** [Strict frequency descent](../../tensor/amplification/descent/) now rules out attainment below half.

This is a necessary condition for attainment of a strictly sub-half extremal
frequency. It does not exclude a nonattained infimum or prove Frankl's
conjecture.

Let $X$ be uniform on a nontrivial finite union-closed family $F$ containing
the empty set, and let $\alpha=\max_i\Pr(i\in X)$. Write $C$ for the points
where this maximum is attained. A downset $D\subseteq F$ means a downset in
the inclusion order of $F$. For each nonempty proper downset put
```math
u_D=\Pr(X\in D),\qquad
 v_{D,k}=\Pr(k\in X\mid X\in D)-\alpha\quad(k\in C).
```

**Proposition.** If the convex hull of the vectors $v_D$ meets the closed
nonnegative orthant, then some nontrivial finite union-closed family has
maximum frequency strictly below $\alpha$.

In particular, if $F$ attains the infimum of maximum frequencies, there is a
probability vector $w$ on $C$ such that
```math
\mathbb E\left[\sum_{k\in X\cap C}w_k\ \middle|\ X\in D\right]<\alpha
```
for every nonempty proper downset. This follows by strict separation of a
compact convex set and a disjoint closed convex cone. The weights can even
be chosen strictly positive, by a small perturbation because there are only
finitely many downsets.

**Proof.** Write $\sum_D\lambda_D v_D\ge0$ coordinatewise for nonnegative
coefficients summing to one. Let $K$ be the covariance matrix of the
membership indicators on $C$. There is a probability vector $a$ on $C$
with $Ka$ strictly positive coordinatewise. Indeed minimize $a^TKa$ on
the simplex. Its minimum is positive because the empty set and the full
union give distinct values for every such weighted sum. Differentiating
towards each simplex vertex gives $(Ka)_i\ge a^TKa$.

Use independent copies of $X$ indexed by a cyclic group, with the group
order chosen below. For a large integer $s$, put
```math
t_D=\left\lceil\frac{s}{-\log u_D}\right\rceil,\qquad
 L=s^3e^{-s},\qquad
 m_{D,i}=\left\lfloor\frac{L\lambda_D a_i}{t_D u_D^{t_D}}\right\rfloor.
```
Thus $u_D e^{-s}<u_D^{t_D}\le e^{-s}$, $t_D=\Theta(s)$, and the number
of patterns $\sum m_{D,i}$ is $O(s^2)$, with constants depending only on
the fixed family. Each of the $m_{D,i}$ patterns of type $(D,i)$ uses one
source at offset zero and $t_D$ other offsets. At every translate impose
the constraint
```math
i\in X_{\rm source}\quad\Longrightarrow\quad
 \text{some other row of this pattern lies outside }D .
```
This constraint is closed under unions because the complement of $D$ is
upward closed. The all-empty and all-full tuples satisfy every constraint.

Choose the nonzero offsets disjointly for the patterns so that, jointly
with zero, all ordered differences of distinct offsets are distinct. This
uses a group of polynomial order: start with zero and greedily append
larger integers, avoiding the $O(h^3)$ values that would cause equality of
a new difference with an old one after $h$ choices. The largest chosen
integer is polynomial in the $O(s^3)$ offsets needed. Reduce modulo more
than twice this largest integer. Two distinct translated patterns now
share at most one copy. This is immediate at a common translation and
otherwise follows from uniqueness of ordered differences.

Let $B$ be the union of the violation events, and let $I_k$ be the membership
indicator of $k\in C$ at one fixed copy. Each event has probability at most
$e^{-s}$. Any two have joint probability $O(e^{-2s})$, since after deleting
the possible shared copy their remaining tests are independent and
deletion costs at most a constant factor depending only on $F$. There are
polynomially many events. By the elementary two-term inclusion-exclusion
bound, the covariance with $\mathbf1_B$ differs from the sum of covariances
with individual violation indicators by $`O(\mathop{\mathrm{poly}}\nolimits(s)e^{-2s})`$.

For a given pattern, one translation sees our copy as source, $t_D$
translations see it as an auxiliary, and the others contribute zero.
Hence
```math
\begin{aligned}
 \mathop{\mathrm{Cov}}\nolimits(I_k,\mathbf1_B)
 &=\sum_{D,i}m_{D,i}u_D^{t_D}\big[K_{ki}+\alpha t_D v_{D,k}\big]
   +O(\mathop{\mathrm{poly}}\nolimits(s)e^{-2s})\\[0pt]
 &=L(Ka)_k\sum_D\lambda_D/t_D
   +\alpha L\sum_D\lambda_D v_{D,k}+O(s e^{-s}).
 \end{aligned}
```
The first term is positive of order $s^2e^{-s}$, the second nonnegative.
Thus conditioning on no violation strictly lowers all critical marginals.
All other marginals stay strictly below $\alpha$, since $\Pr(B)=o(1)$ and
the original finite family has a fixed positive gap on noncritical points.
The conditioned law is uniform on the constructed union-closed family,
as required.

**Example of the obstruction.** In a minimum-support counterexample with
a unique most frequent point $i$, consider the family of rows avoiding
$i$. If it is nontrivial and has an abundant point $j$, then $i,j$ have
negative covariance. The downset of rows avoiding $j$ consequently gives
$v_{D,i}>0$. In this special case the gluing conclusion follows already by
using one source and many auxiliaries.
