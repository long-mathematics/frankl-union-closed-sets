# Conditional transfer of the three sampling comparisons to nonuniform laws

Research draft for review · 11 December 2026 · [Cube lemma and unconditional scope](README.md)

**Status.** This is a conditional calculation. It uses component estimates from [Yang and Zhang, version 1, 10 December 2026](https://hexagonmath.org/2612.01098v1), abbreviated YZ below. The uniform conclusion of that preprint alone would not establish the result here. The proof depends on the local estimates specified below holding at general conditional probability laws. The supporting computations of YZ have not been independently replayed here. Neither the application of those estimates nor the improved constants should be treated as verified frequency records.

The benefit of retaining cross entropy at the *actual output* of each experiment is that the signed balance then has a simple price for changing the input law. In particular one can put nearly all the mass on a large subfamily even if unions of its members may leave it.

## Statement

Assume the component inputs below. For a positive probability law $\mu$ on a finite union-closed family $\mathcal F$ with nonempty union, let $H=H(\mu)$ and
$$
D_\infty^*=\ln(1/\min_A\mu(A))-H
$$
in nats. If the occurrence marginals are at most $P=.38880$, then
$$
D_\infty^* > .0000000657\,H. \tag{1}
$$
Consequently the maximum uniform frequency exceeds $.388800025$ under these inputs. For separating strict counterexamples with $n$ points and $m$ rows this also yields the **asymptotic** estimate
$$
\liminf_{n\to\infty} m/n\ \ge\ 1+\frac1{1-2(.388800025)} > 5.4964038.
$$
The notation $D_\infty^*$ here denotes the gap between maximum and mean surprisal. No Rényi divergence identity is being assumed.

## Which inputs are required

Use [the YZ paper](https://hexagonmath.org/pdf/2612.01098v1) with its parameters of Section 2 and site deletion of Definition 3.2, evaluating all forecasts under $\mu$ and sampling the two original arms independently from $\mu$. Let $V$ denote the retained sites and $E$ the exterior, with $v=|V|$. Use $T=9.55$, $s=1-P$, $\gamma=2s-1$, $L=T\gamma$, $\bar a=.12875$, $B=T+[1-(1-\bar a)(1+\gamma)]/\gamma$. Keep the receipt, return and priority laws of Sections 4 and 6. The arity weights are $w_2=.03,w_3=.97$.

We require these inputs when $v>0$.

1. The local sign comparisons of [YZ Section 7, Estimates 2 and 3](https://hexagonmath.org/pdf/2612.01098v1#page=13), evaluated at the resulting conditional forecasts, and the parameter floor $C_0-\theta\epsilon-rd>.0000364$ of YZ Appendix A.
2. The exterior gate, endpoint and mark inequalities used in [YZ Proposition 8.9 and Corollary 8.10](https://hexagonmath.org/pdf/2612.01098v1#page=18), with their local scalar and history estimates in Appendices B.2–B.4. In particular use the estimates for the predecessor rates under $\mu$, including the common continuation with the stated gate scores and the joint allocation of the endpoint rebates. These inputs exclude the uniform fibre-count identities. We give their replacements below.

The justification for using the same *local* comparisons is that the deletion order and conditional rate ranges follow by the same Jensen and conditioning arguments of Section 3. The independent predecessor law before conditioning is still a product. Each resampled return has that marginal pair law together with its receipt. The two arms are exchangeable, and the returns are conditionally independent given the receipt. The stopped mask likelihoods have the same expressions in the conditional rates. The new law retains the full support, including the incidence implications of dominated sites. None of these properties requires equiprobable atoms. In particular the hypotheses on the fitted moment in the last interval of Estimate 3 follow as in YZ Section 7.2. The assumption concerns the local inequalities at such laws, not the final signed inequality for nonuniform inputs. Auditing the complete ancillary comparisons at this level of generality is still required.

## Cross entropy instead of a logarithm of a fibre count

For any supported output $O$ put $J(O)=\mathbb E[-\ln\mu(O)]$ and $b_O=J(O)-H$. Outputs include the independent union $Z$, the common-trace union $W$ with the exterior continuation of YZ and the unions $U_j^+$ of the first arms of $j$ returns **including their exterior**. Their projections onto $V$ are the high words of YZ. For every output use
$$
C(O)=\mathbb E[-\ln\mu(O_E\mid O_V)].
$$
Thus the high-word cross entropy is $H+b_O-C(O)$. Replace $C_W,C_j$ by $C(W),C(U_j^+)$ and put
$$
\Xi_E=D(\mathcal L(Z)\Vert\mu)-D(\mathcal L(Z_V)\Vert\mu_V).
$$
The latter is nonnegative by the chain rule. The remaining estimates at the former count steps follow as follows.

* For the common arm $C(W)\ge H(W_E\mid W_V)$ by conditional relative entropy. This pays for the same supplied-history gates.
* For the independent arm the two conditional cross entropies in YZ Proposition 8.6 add to $J(Z)-H(Z_V)-D(\mathcal L(Z_V)\Vert\mu_V)$. Subtracting $L_E$ gives $\lambda+\Xi_E+I_0$. For the dominated sites in (8.3), replace the expected log count in $\Omega_D$ by the conditional cross entropy of $Z_{D_*}$ given $Z_P$ against $\mu$ (here $P$ as a site subscript denotes the maximal representatives of YZ). This is at least $H(Z_{D_*}\mid X_P,Y_P)$, which pays for both revealed words in the proof of Lemma 8.5. Thus $\Omega_D\ge0$ and the algebraic split is unchanged.
* For a pool, write $k=2^j$, $a_j=1/k$. Use $C^*$ for the high words and both predecessor histories of all returns at an exterior read, as in YZ Appendix B.1. They determine the earlier pool word for every choice $\sigma$ of one arm per return. Take $T_i$ to be the common receipt bit at this site. By arm swaps the mean conditional cross entropy for a fixed choice equals the average over $\sigma$. It is at least the average of $H(W_{\sigma,i}\mid C^*)$ because the forecast in the logarithm is a function of $C^*$. By the definition of $G_i$ in B.1 this average is $(1-a_j)H(T_i\mid C^*)+a_j\mathbb E G_i$. The difference is exactly the average conditional divergence against the pool prediction from $\mu$, so any endpoint accounting that retains this remainder can use these same divergences. The prefix chain of B.1 gives
$$
\sum_i H(T_i\mid C^*)=L_E-(j-1)\lambda+\Gamma_j+J_{\rm pre,j}.
$$
Indeed the ordered $j$ predecessor pairs have joint entropy deficit $\Gamma_j$ given the high count. Reveal their exterior pairs stepwise. The common receipt bits save $(j-1)$ copies of the conditional receipt entropy. Equivalently use the local increments $z_i,I(B_b;C^*\mid C_b,T_i)$ and conditional total correlation in Appendix B.1, summing as detailed below. Inserting (B.1) gives the bound used at (8.4),
$$
C(U_j^+)\ge(1-a_j)L_E+a_jD_E-(j-1)\lambda+\Gamma_j+
 (1-2a_j/j)J_{\rm pre,j}+a_j S_j .
$$
The conditional divergence remainder can be retained on the right. This replaces the count step in (B.2).

For clarity on the prefix chain, write $R$ for the final receipt and $K$ for the high counts. The total correlation of the full $j$ ordered pairs given $K$ is $(j-1)H(Z_E\mid K)$, since all have the same $Z_E$ and are independent given $R$. Initially the high pairs have total correlation $\Gamma_j$ given $K$. When the next exterior ordered bits are appended simultaneously, the increase is
$$
j u_i-H(T_i\mid C^*)+J_{{\rm pre},j,i},
$$
by splitting off the shared union bit and then using the difference of the remaining conditional entropies from Appendix B.1. Summing proves the prefix chain without any assumption on original atom weights.

## The signed balance

With the new definitions, the **left side** zero in (6.2) becomes
$$
B b_Z+L b_W+\sum_{j=2}^3 w_j b_{U_j^+}. \tag{2}
$$
Here are the signs and factors. Set $\ell=H-L_E-\sum_{V}u_i$. In the first equality of (5.2) the sum on the right is now $\ell+b_Z$. The second equality is unchanged. Equation (5.3) is a divergence chain and is unchanged. In (5.4) add $b_W$ to the left, since the high-word cross entropy is $H+b_W-C(W)$. Thus the common identity has the additional right-hand term $\gamma b_W$. For the same reason each zero in the pool cross-entropy identity of step 3 becomes $b_{U_j^+}$. The assembly multiplies the common identity by $T$ and the pool identities by $w_j$, and substitutes for $\ell$ at total coefficient $T+\nu=B$. This gives (2). The mask divergence chain of Section 6 makes no further change.

The assumed component comparisons, with the cross-entropy replacements above, give the same nonnegative exterior and paired scores on the right. When $v>0$, (2) is therefore greater than $.0000364v$. Every $b_O\le D_\infty^*$ and $B+L+1<12.382$, whence
$$
12.382 D_\infty^* \ge .0000364 H(X_V)/.669.
$$
This weak inequality is automatic for $v=0$. We used $H(X_V)\le h(P)v<.669v$ for positive $v$.

At every exterior read the entropy moment is at most $.350$. The [product fit in the cube proof](README.md#proof) with $q=.82087$ yields $u_i\ge1.000168 e_i$. At the other reads $u_i\ge(1-.011061)e_i$. Use $D_\infty^*\ge\ln|\mathcal F|-H$ to deduce
$$
D_\infty^*\ge .000168 H-(.000168+.011061)H(X_V).
$$
Combining these two inequalities gives (1), with the strict scalar rounding checked by [the script](check.py).

## Dilution and removal of marked rows

For the uniform conclusion, include the empty member first, which only reduces frequencies. Take disjoint Cartesian powers of this enlarged family, of size $M$. With probability $1-\eta$ sample a uniform row of the power, and otherwise take its empty row. For fixed $0<\eta<1$ the entropy is at least $(1-\eta)\ln M$ and the maximum surprisal is $\ln M-\ln(1-\eta)$. Thus if the original maximum were below $P(1+.0000000657)$ one could choose $\eta$ with $\eta/(1-\eta)<.0000000657$ making all diluted marginals at most $P$, contradicting (1) as $M\to\infty$. This yields the stated rounded bound.

For the residual law of the [cube note](README.md#numerical-choices), the residual size $N=m-n-1$ is at least $n$ and its largest degree fraction is at most $(N-n)/(2N)$. Mix the uniform residual law with a fixed small positive mass of the uniform law on the whole family, including the empty member if needed. The resulting law has entropy at least $\ln N$ and maximum surprisal at most $\ln N+O(1)$. If along a subsequence the residual maximum stays below $P(1+.0000000657)$ by a fixed margin then choose this added mass small enough to retain a strict margin, and use the same fixed empty-row dilution as above. Again (1) fails in the limit. Therefore $\liminf (N-n)/(2N)\ge P(1+.0000000657)$, as claimed.

This calculation was prepared with AI assistance. The [rational checks](checks.txt) test only the new scalar arithmetic. They do not certify the component assumptions, the external computations or the mathematical transfer.
