# Passing a local comparison to labels and projections

[Frequency bound and certificate](README.md) · [Weighted projection manuscript](../../../../weighted-projections-20261213/weighted-revised.txt) · [Audit](../../../../weighted-projections-20261213/audit.txt)

This is the transfer used with the [new local estimate](README.md#1-local-comparison). The labelled experiments, two-copy mask and dummy rows come from Christopher D. Long's parallel weighted projection investigation. We state the application for a general finite mixture of uniform laws on union-closed families, retaining the entropy of the first independent union.

## 1. Conditional output entropies

Let $J$ be an initial finite label and $X$ a row of arbitrary distribution given $J$. Suppose each point is omitted with probability $q$ in the pooled law. In a fixed order let $\mu_i$ be the distribution of $\Pr(X_i=1\mid J,X_{<i})$ for omission bits. Then
$$
                  \sum_i e_i=\sum_i\int h\,d\mu_i=H(X\mid J).
$$
Use the following ordered label pairs $Z=(J_1,J_2)$, separately in each experiment.

* For experiments $0$ and $*$ choose independent labels and independent rows given those labels.
* For experiment $1$ use $J_1=J_2$ with the common label law. Couple the subsequent bits as in [§1 of the first-pair construction](../proof.md#1-coupling-the-first-pair). The initial joint history matrix is diagonal with nonnegative entries, hence positive semidefinite. The induction there preserves this property, including for steps with zero increment in the coupling. Each arm has its specified marginal.

Include $Z$ in the record for posterior sampling. The repeated pair uses the same ordered labels. In experiments $0,1$ denote the first union by $G_j$ and the four unions between an arm of the first pair and an arm of the repeated pair by $U_{j,kl}$. Write
$\bar H_j=\frac14\sum_{k,l=1}^2 H(U_{j,kl}\mid Z)$.
In experiment $*$ hold the first arm fixed, and let $U_*$ be the union of the two second arms. With $Z$ always referring to the labels in the indicated experiment,
$$
\begin{aligned}
 (D+\epsilon)H(X\mid J)
 &\le \bar H_0+\kappa_0 H(G_0\mid Z)\\
 &\quad+s(\bar H_1+\kappa_1 H(G_1\mid Z))
     +t(H(U_*\mid Z)+H(G_*\mid Z)).                                 \tag{1}
\end{aligned}
$$

Here are details on the conditioning in (1).

1. In [§2 of the two-experiment proof](../proof.md#2-entropy-estimates-and-their-transfer) put the label of each arm in its history. For the pair $P$ and repeat $P'$ the identity becomes
   $H(P,P',M\mid Z)=2H(P,M\mid Z)-H(G_j,M\mid Z)$.
   The four chain-rule estimates for the cross-unions give their **average** on the right of (1). The four laws can differ. The pointwise trial and divergence estimates already use this average. The products of features still give squares by conditional independence given $(Z,G_j,M)$. In particular this works for both [small-entropy features](../anchor/small.md). After averaging out $Z$, the original forecasts are independent with law $\mu_i$ in experiment 0, and the positive semidefinite transfer holds for their joint law in experiment 1.
2. In [the fixed-parent proof](../anchor/fixed.md), condition the entropy identities on $Z$ and include $Z$ in $F$. Before averaging over $Z$, replace $3e_i$ by the sum of the conditional input entropies at this step, once for arm one and twice for arm two. Averaging restores $3e_i$. The elementary estimate for $L_i+R_i$ gives twice the first label's omission probability times the second label's entropy, averaging to $2qe_i$. For $I_i$ average over both orders of the independent labels. This gives the symmetric information term for the two conditional laws. Apply [the heterogeneous bound (1a)](../../../golden/tail.md) and the [golden-ratio comparison](../../../golden/#2-a-conditional-comparison). The products factor after averaging over the independent labels. Thus (2) of the [local proof](README.md#1-local-comparison) holds.
3. For the full fixed-parent kernel use $w=\Pr(G_{*,i}=1\mid Z,G_{*,<i})$. Interchanging both labels together with their arms preserves this forecast. Symmetrize the original pair's expected score after averaging over $Z$, then take the pointwise minimum over chords as in [§3 of the kernel proof](../anchor/fixed.md#3-corner-tests). The two original forecasts again have product law $\mu_i\otimes\mu_i$. Neither this argument nor the preceding one assumes independence after observing the union.

The signals use one preselected comparison at each coordinate, with its prescribed dependence on histories. The local inequalities therefore sum to (1).

## 2. Equalization and empty labels

Suppose the unconditional omission probabilities are $q_i\ge q$. Give each point two copies. Independently of the original labelled row, force membership of just the first copy with probability $u_i=1-q/q_i$, just the second with the same probability, and neither otherwise. Use independent choices across points. This is possible since $u_i\le1-q<1/2$. Put the mask in the label. Each copy has omission probability $q$. For each label at least one copy of each bit is unchanged, so conditional input entropy is preserved. Given the ordered labels, every encoded union is a function of the original union of the corresponding two rows. We can bound every conditional output entropy from above using the original rows.

Now let a real label select a nonempty union-closed family $A$ on a common ground, then select a uniform row $X_A$. Write $B$ for an independent family draw and use independent rows for the first union in the definition of $K$. Set
$$
 \begin{aligned}
  T&=\mathbb E\ln|A|>0,\quad P=\max_i\Pr(i\in X_A),\\
  N&=\mathbb E\ln|A\vee B|,\qquad K=H(X_A\cup X_B\mid A,B),\\
  W&=\frac{\tfrac12 N+(\kappa_0+t)K}{C}\le N ,
 \end{aligned}
$$
where $A\vee B$ consists of unions of one member from each family.

For $P\ge a$ use a real label with probability $r=a/P$, otherwise an empty-only family. Equalize as above. The input entropy is $rT$. For two independent labels the expected log product size is $r^2N+2r(1-r)T$. The first independent union has entropy at most $r^2K+2r(1-r)T$ given the labels. In experiment 0, two cross-unions use different slots and have the product size bound. The other two use the same slot, so by union closure each has bound $rT$. The same bound holds throughout experiment 1 and for $U_*$. Thus
$$
 (D+\epsilon)rT\le (D-C)rT+C\,[r^2W+2r(1-r)T],
 \qquad P\ge b(2-W/T),\quad b=\frac{aC}{C-\epsilon}.               \tag{2}
$$
For $P<a$ use a real label with probability $r=q/(1-P)$ and the whole ground otherwise. This absorbing row gives the same inequality with $2r(1-r)T$ deleted. In particular $W/T\ge(1+\epsilon/C)/r>1$ in that case.

## 3. A family and its traces

A single uniform family $F$ of size $m\ge2$ has $W\le T=\ln m$. This excludes $P<a$ and proves $p\ge b$ by (2). In fact $K<T$, since the full ground of $F$ has probability at least $2/m-1/m^2>1/m$ in the independent union. Thus $p>b$. A one-row family with nonempty union has $p=1$.

For a partition of $F$ into union-closed subfamilies choose the part with probability proportional to its size. Then $P=p$. In particular let $Y$ be a trace of the uniform row, with law $\pi$, and put $V=Y\cup Y'$ for independent traces. Each trace fibre is union-closed. If $T=\ln m-H(Y)>0$, the product of two fibres lies in the fibre of their union. Hence
$$
 N\le\ln m+\mathbb E\ln\pi(V),\qquad
 (p-b)T\ge b\,[H(V)-H(Y)+D_{\rm KL}(\mathcal L(V)\Vert\pi)]
                  +\frac{b(\kappa_0+t)}C(N-K).                       \tag{3}
$$
The final nonnegative term retains the conditional entropy loss within the union products. Formula (3) needs only two draws. The [descent argument](../../../../../tensor/amplification/descent/) works at the unknown true infimum and requires control of every union order.
