# A strict improvement for nonuniform row laws

Research draft · 12 December 2026 · [Product rates](../product-rates.md) · [Rate equivalence](../rate-equivalence.md) · [Arithmetic checks](checked.txt)

A law $\mu$ on subsets of a finite ground is admissible here if its positive support is union-closed and its probabilities are weakly increasing under inclusion **within that support**. For admissible $\mu,\nu$ on supports $A,B$, let $j(\mu,\nu)$ be the maximum entropy of $Z$ over joint laws with
$$
 X\sim\mu,\qquad Y\sim\nu,\qquad X\cup Y\subseteq Z\in A\vee B.
$$
Use natural logs. For any finite mixture of admissible laws with masses $x_\mu$, put
$$
 L=\mathbb E H(\mu),\qquad J=\mathbb E j(\mu,\nu),\qquad
 P=\max_i\mathbb E\Pr_\mu(i\in X),
$$
where $\mu,\nu$ are independent draws from the mixture. Combine identical laws before assigning their masses. Define
$$
 D(\mu)=\frac12\sum_{a,b\in A}\mu(a)\mu(b)
      \frac{\mu(a)-\mu(b)}{\mu(a)+\mu(b)}\ln\frac{\mu(a)}{\mu(b)} .
$$
This is positive for every nonuniform law and vanishes for uniform ones.

**Unconditional theorem.** There is a new finite mixture on the same ground with the same average row law, using only the original supports, with
$$
   \boxed{\quad J'-cL'\ \le\
     J-cL-\frac4{27}\sum_\mu x_\mu^3 D(\mu)
             \qquad(0\le c\le2).\quad}                                \tag{1}
$$
Each original atom needs at most three new laws, all explicitly given below. In particular no finite global minimizer of $J-cL$ at fixed average frequencies can have a nonuniform atom. This statement does not assume such a minimizer exists among finite mixtures.

**Equivalent to Frankl.** For every finite mixture on every finite nonempty ground,
$$
     \boxed{\quad J\ge 2(1-P)L+\frac4{27}\sum_\mu x_\mu^3D(\mu).\quad}    \tag{2}
$$
Indeed, assuming Frankl, apply the [rate inequality](../rate-equivalence.md) to the new mixture, and then (1) with $c=2(1-P)$. Conversely a single uniform law on a nontrivial union-closed family gives $J=L>0$ and $D=0$, forcing $P\ge1/2$. A single nonuniform admissible law would have to satisfy
$$
                P\ge \tfrac12+\frac{2 D(\mu)}{27 H(\mu)} .
$$
These lower bounds are **conditional**. A strict violation of (2) would yield a violation of the earlier rate inequality by the explicit construction. For a uniform input (1) gives no gain.

## 1. The perturbation

Fix an atom $\mu$ of mass $x>0$. Write $p_a=\mu(a)$ and set
$$
 r_a=\sum_b p_b\,\frac{p_a-p_b}{p_a+p_b},\qquad
 V=\sum_a p_a r_a^2,\qquad t=2x/3 .
$$
Antisymmetry gives $\sum_a p_a r_a=0$ and
$$
 \sum_a p_a r_a\ln p_a=D(\mu).
$$
As a function of $\ln p_a$, keeping the reference list $p_b$ fixed, $r_a$ is increasing with derivative at most $1/2$, since $2p_a p_b/(p_a+p_b)^2\le1/2$. Thus
$$
 V=\tfrac12\sum_{a,b}p_a p_b(r_a-r_b)^2
 \ \le\ \tfrac14\sum_{a,b}p_a p_b(r_a-r_b)(\ln p_a-\ln p_b)
 =D(\mu)/2.                                                          \tag{3}
$$

Replace the atom by equal proportions of the three laws
$$
         \mu_s(a)=p_a(1+s r_a),\qquad s\in\{-t,0,t\}.
$$
They are positive probability vectors with mean $\mu$. All preserve the ordering of the original probabilities. In fact $p(1+s r(\ln p))$ has derivative at least $1-|s|(1+1/2)\ge0$ since $|r|\le1$. Thus no inclusion constraint is lost. The statement uses only arithmetic operations for rational inputs and rational mixture weights.

Define $K_s=\mathrm{KL}(\mu_s\Vert\mu)$, $K_0=0$, and $d=(K_t+K_{-t})/3$. Exactly
$$
                    H(\mu_s)=H(\mu)-s D(\mu)-K_s.                     \tag{4}
$$
The average input loss in this atom is $d$. For $|u|\le t\le2/3$,
$$
 (1+u)\ln(1+u)+(1-u)\ln(1-u)
 =\sum_{j\ge1}\frac{u^{2j}}{j(2j-1)}
 \le u^2\left(1+\frac{t^2}{6(1-t^2)}\right).
$$
Consequently
$$
                  d\le (t^2 V/3)(1+2x^2/15).                         \tag{5}
$$

## 2. The product gain

For a pair of original atoms, average optimal couplings for the new pairs of laws. The averaged coupling is feasible for the old pair since both supports are fixed and both marginals average correctly. Entropy is concave, so the mean product rate cannot increase. This treats all off-diagonal interactions at once.

On the diagonal something stronger happens. With two laws on the same support $A$, the product alphabet is $A$. Any output is above each input, so for the first input law $\eta$ we have
$$
               H(Z)\le\mathbb E[-\ln\eta(Z)]
                    \le\mathbb E[-\ln\eta(X)]=H(\eta).
$$
The analogous bound holds for the second input. For identical inputs equality is attained by taking the two rows equal and outputting that row.

For two independent uniform choices of the three tilt parameters, bound the output entropy by (4) for the **larger** parameter. Their maximum equals $-t,0,t$ with probabilities $1/9,3/9,5/9$. Thus the diagonal rate drops by at least
$$
              (4t/9)D(\mu)+(K_{-t}+5K_t)/9
                     \ge (4t/9)D(\mu)+d/3 .
$$
No ordering assumption on the three entropies is needed to use the bound from either input. The crucial difference in scale is that the term in $D$ is linear in the tilt whereas the entropy cost in (5) is quadratic.

Subtracting the input cost, this atom improves $J-cL$ by at least
$$
 \begin{aligned}
 x^2(4t/9)D(\mu)-x(2-x/3)d
 &\ge x^2(4t/9)D(\mu)-2xt^2 V/3\\
 &\ge \tfrac4{27}x^3D(\mu),
 \end{aligned}
$$
since $(1-x/6)(1+2x^2/15)\le1$ on $[0,1]$, and by (3) and $t=2x/3$. Sum over the original atoms to obtain (1).

## 3. Consequences and checks

If a sequence of finite mixtures approaches the infimum of $J-cL$ with fixed frequencies on this ground, its sum $\sum x_\mu^3D(\mu)$ tends to zero. Indeed the new mixture is still feasible and the infimum is finite. Thus any individual atom with mass bounded below has vanishing dispersion along that sequence. Many atoms of vanishing mass can escape this estimate.

Run `python3 -IB check.py | diff -u checked.txt -` with Python 3.10 or later. The [checker](check.py) enumerates sorted probability lists of lengths two through five arising from counts one through four and uses five choices of atom mass. For each nonuniform list it checks the perturbed order and mean, (3), and the net improvement with the full cost coefficient two and the nine diagonal comparisons. It uses rational bounds for the log series after reduction to $[1,2]$. In the [earlier example](../rate_example.json) with mass $1/2$ on the listed law, (1) gives more than $0.001398$ nats of gain from that atom alone. [Replay](checked.txt)

These calculations verify the scalar estimates on a finite grid. They do not compute a positive lower bound for a uniform family or settle (2). The general arguments and software were prepared with AI assistance for independent review.
