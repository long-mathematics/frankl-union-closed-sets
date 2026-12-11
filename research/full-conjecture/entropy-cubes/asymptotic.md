# How height forces frequency and sparsity

[Finite cube inequality](README.md) · 11 December 2026 · Research draft for review

**Update.** The [chain and partition proof](cutoff.md) gives a finite size cutoff at every fixed height. A [projection argument](supersets.md) strengthens the count of comparable pairs.

Let $m$ denote the number of members, $h$ the number of nonempty members in a longest strictly increasing chain, and $n$ the number of distinct nonzero incidence columns of a union-closed family with nonempty union. Write
$$
R=\frac{\ln m}{1+h}.
$$

**Frequency.** Along every sequence with $R\to\infty$ the largest uniform frequency $p$ satisfies
$$
\limsup (1-2p)\log_2 R\le 1.
$$
More generally the same holds for the largest occurrence probability of any input law on the family with entropy $\ln m-O(1)$.

**Sparsity.** Along every such sequence of strict counterexamples,
$$
\liminf\frac{m}{n\log_2 R}\ge1.
$$
In particular a sequence of counterexamples at height seven, or any fixed height, would satisfy $m/n\ge (1-o(1))\log_2\ln m$. Conversely any sequence of separating counterexamples with bounded $m/n$ must have height at least a positive constant times $\ln m$.

These are necessary conditions. Neither one excludes fixed-height counterexamples of arbitrarily large size. They use the elementary part of the cube argument and are independent of the conditional transfer.

A [stronger version](extensions.md#strengthening-the-height-restriction) replaces maximum height by the average number of independent additions available at a member.

## Proof

Use the [finite cube inequality](README.md#proof). Denote binary entropy in nats by $h_2$ here. Put $s=1-p$ and $\Lambda=\ln R$. To contradict the frequency assertion, pass to a subsequence with
$$
2s-1\ \ge\ (1+3\eta)\frac{\ln 2}{\Lambda}
$$
for fixed $0<\eta<1/3$. Choose $L=\Lambda/(1+\eta)$, $u=\exp(-L)$ and $q=1-u$. The expansion $h_2(x)=x(\ln(1/x)+1)+O(x^2)$ at zero gives
$$
h_2(q)=u(L+1)+O(u^2),\qquad
h_2(q^2)=2u(L+1-\ln 2)+O(u^2 L).
$$
Consequently
$$
\frac{h_2(q^2)}{q h_2(q)}=
2\left(1-\frac{\ln 2}{L+1}+O(u)\right).
$$
This expression is positive for large $L$. Substitute the assumed lower bound for $s$ into the product to get
$$
g=s\frac{h_2(q^2)}{q h_2(q)}-1
\ge \frac{2\eta\ln 2}{\Lambda}+O(\Lambda^{-2}).
$$
The threshold $\tau=s h_2(q)/q$ tends to zero. We may use $a=u/4$, because
$$
(a+p)h_2\left(\frac{a}{a+p}\right)\le h_2(a)
=(1/4+o(1))uL < \tau.
$$
The first inequality uses $a+p\le1$ and monotonicity in the second mass. We have $H=\ln m-O(1)$ and $\Delta=O(1)$ in the cube lemma. Its denominator $(g+b)h_2(p)$ is bounded above by a constant. Since $\Lambda\le\ln\ln m$ and $\ln m/\Lambda\to\infty$, that lemma forces a cube of dimension at least
$$
c_\eta\,\frac{u\ln m}{\Lambda}
=c_\eta\,(1+h)\frac{\exp(\eta\Lambda/(1+\eta))}{\Lambda}
$$
for some constant $c_\eta>0$. This exceeds $h$ eventually, which is impossible. This proves the frequency assertion.

For sparsity, identify equal incidence columns and remove the top and the $n$ maximal omission members. The $N=m-n-1$ survivors have largest frequency $p_E\le (N-n)/(2N)$ and $N\ge n$ by the [same marked-row count](README.md#numerical-choices). Their uniform law on the original family has entropy $\ln N=\ln m-O(1)$. Hence
$$
\limsup\frac nN\log_2 R\le\limsup(1-2p_E)\log_2 R\le1,
$$
which proves the result.
