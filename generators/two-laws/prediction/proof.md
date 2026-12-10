# Two entropy bounds with overlapping generators

Let $e_1,\ldots,e_g$ be nonempty finite sets, $g>0$, and let $\mathcal F$ consist of their distinct unions, including the empty union. Write $N=|\mathcal F|$, $`I_v=\{i:v\in e_i\}`$ and $p_v=\Pr(v\in U)$ for uniform $U\in\mathcal F$. Logs are natural. An arm at generator $i$ and point $v$ means the set $`I_v\setminus\{i\}`$ of other generators through $v$.

**Theorem.** Suppose nonnegative weights $w_v$ satisfy

$$
 \sum_{v\in e_i}w_v=1,\qquad
 \sum_{v\in e_i\cap e_j}w_v\le 1/r\quad(i\ne j).
$$

Suppose also $|I_v|=d$ whenever $w_v>0$. Each row gives a strict lower bound for $P=\sum_vw_vp_v/\sum_vw_v$. The middle columns give a lower bound on $(\log N)/g$ and an upper bound under $P\le 1/2$.

| $d$ | $r$ | sampling $t$ | lower | upper if $P\le1/2$ | $P>$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 5 | .677 | .552438 | .545233 | .51084 |
| 4 | 6 | .735 | .497102 | .493289 | .50550 |
| 5 | 7 | .774 | .457197 | .456030 | .50166 |
| 6 | 9 | .790 | .446632 | .434091 | .51805 |
| 7 | 10 | .812 | .419588 | .413401 | .50889 |
| 8 | 12 | .823 | .410316 | .402677 | .51103 |
| 9 | 14 | .832 | .400413 | .393791 | .50960 |
| 10 | 16 | .841 | .390488 | .386860 | .50526 |

For example, if all generators have size $k$, each point has degree $d$, and pairwise intersections have size at most $k/r$, take $w_v=1/k$. The theorem allows arbitrary zero-weight points, unequal sizes, and overlaps. For a union-closed family one may take all its nonempty union-irreducibles as generators, adding the empty union if needed. Removing that union increases all positive frequencies.

## A lower bound for any incidence system

Independently omit generator $i$ with probability $t_i\in(0,1)$, producing a set $T$ of omitted indices. Take the union of all generators outside $T$. The set $R$ of indices of generators not contained in this union satisfies

$$
 R=\bigcup_{v:I_v\subseteq T} I_v\subseteq T.
$$

It is determined by the union, so $\log N\ge H(R)=H(T)-H(T\mid R)$.

Decode the bits of $T$ in increasing order of independent uniform priorities. At index $i$, condition on its priority $u$. Let $H$ record earlier bits and which indices were seen. Given $H$, let $q^*$ be the probability that no arm $`I_v\setminus\{i\}`$, $v\in e_i$, is wholly in $T$. This event is independent of $T_i$ conditional on $H$. Using just $R_i$ from the decoder's side information can only increase the conditional entropy. Its value at this history, averaged over $R_i$, is

$$
 F(t_i q^*,1-t_i),\qquad F(x,y)=(x+y)\log(x+y)-x\log x-y\log y.
$$

Indeed $R_i=1$ forces $T_i=1$. For $R_i=0$ the joint masses are $t_iq^*$ and $1-t_i$.

Choose any nonnegative numbers $\alpha_{iv}$ on incidences satisfying
$\sum_{v\in e_i\cap e_j}\alpha_{iv}\le1$ for all $j\ne i$. Use only positive exponents in products. Write $f_{iv}(H)$ for the conditional probability that arm $`I_v\setminus\{i\}`$ is incomplete. Given the history, unseen bits are independent. Finner's inequality gives

$$
 q^*\le\prod_{v\in e_i} f_{iv}(H)^{\alpha_{iv}}.
$$

The form used here bounds the expected product of nonnegative factors raised to powers $\alpha$ by the product of their expectations raised to those powers, provided the powers on each independent input sum to at most one. This follows by integrating one input at a time with Hölder's inequality. Apply it to indicators of incomplete arms. Omitting constraints with exponent zero is an upper bound.

Use $F(x,y)\le1.582x^{2/3}y^{1/3}$, proved below. At fixed $u$ each outside index independently has status earlier zero, earlier one, or unseen. A second application of Finner, now to $f_{iv}^{2/3}$ as functions of these statuses, yields

```math
\log N\ge \sum_i\left[h(t_i)-1.582\,t_i^{2/3}(1-t_i)^{1/3}
 \int_0^1\prod_{v\in e_i}(\mathbb E[f_{iv}^{2/3}\mid u])^{\alpha_{iv}}\,du\right]. \tag{1}
```

Here $h(t)=F(t,1-t)$. This bound has no size, regularity or linearity hypothesis.

For the theorem choose $t_i=t$, $\alpha_{iv}=r w_v$, and $n=d-1$. An earlier zero in the arm gives $f_{iv}=1$. Otherwise, with $j$ earlier ones, $f_{iv}=1-t^{n-j}$. Thus the integral in (1) is $`\int_0^1 m_n(u)^r\,du`$, with

$$
 m_n(u)=1-(1-u(1-t))^n+
 \sum_{j=0}^{n-1}\binom nj(ut)^j(1-u)^{n-j}(1-t^{n-j})^{2/3}.
$$

For the bound on $F$, the derivative of $F(x,1)/x^{2/3}$ has the sign of $G(x)=x\log(1+1/x)-2\log(1+x)$. Since $G''(x)=(2x-1)/(x(x+1)^2)$, $G'$ decreases from positive infinity to a negative value, then increases to zero. Also $G(0+)=0$ and $G(\infty)=-\infty$. The unique positive root $`x_*`$ lies in $`(.19099,.191)`$. At this maximum the numerator is $`3\log(1+x_*)`$, so the ratio is at most $3\log(1.191)/.19099^{2/3}<1.582$. Homogeneity and continuity finish the proof.

## A matching upper estimate without regularity

For any numbers $y_v\ge0$ with $\sum_{v\in e_i}y_v\le1$ for every $i$, a strict counterexample would satisfy

$$
 \log N\le g\log2-\sum_v y_v\left[
 d_v\log2-\log2-\tfrac12\log(2^{d_v}-1)\right],
 \qquad d_v=|I_v|.
 \tag{1a}
$$

The inequality is strict if any $y_v>0$. To prove it, take a uniform union and the $g$ bits recording which generators are contained in it. They determine the union and have entropy $\log N$. At $v$, the bits indexed by $I_v$ are all zero exactly when $v$ is absent. Their entropy is at most $h(p_v)+p_v\log(2^{d_v}-1)$, increasing for $0\le p_v\le1/2$. Weight these groups by $y_v$ and add each individual bit with weight $1-\sum_{v\in e_i}y_v$, bounding its entropy by $\log2$. The weighted sum bounds the full entropy above, since in a common chain-rule order each grouped bit conditions on at most its entire past and each bit has total weight one. Substituting $p_v\le1/2$ gives (1a).

For an arbitrary system, the lower bound in (1) reaching the right side of (1a) with a nonzero feasible $y$ proves Frankl's conclusion. The comparison may have a gap of the opposite sign. The next argument sharpens the upper estimate when all positive-weight points have common degree.

## Upper bound by predicting from earlier bits

For the uniform union $U$, set $C_i=1_{e_i\subseteq U}$. The union of the selected generators equals $U$, so $H(C)=\log N$. At each point $v$, the sum $\ell_v=\sum_{i\in I_v} C_i$ is positive exactly when $v\in U$.

Again use independent uniform priorities, this time revealing $C$. Partition $[0,1]$ into $K$ equal intervals. For index $i$ of priority $u$, use a score table $z$ depending only on its interval. For each positive-weight point $v\in e_i$, let $a,b$ count earlier ones and earlier zeros among its other $d-1$ indices, and write $Z_v=z(a,b)$. Predict $C_i=1$ with probability $e^Z/(1+e^Z)$, where $Z=\sum_{v\in e_i}w_v Z_v$. The entropy chain rule bounds $\log N$ by the sum of expected logarithmic losses. Indeed the ranks are independent of $C$ and expected logarithmic loss dominates conditional entropy.

Fix $C$ and $u$. If the arm has exactly $j$ ones, its score has mean

$$
 m_j^z(u)=\sum_{a=0}^j\sum_{b=0}^{n-j}
 \binom ja\binom{n-j}b u^{a+b}(1-u)^{n-a-b}z(a,b).
$$

Its second moment $M_j^z$ uses squared entries. At these fixed $C,u$,

```math
\mathop{\mathrm{Var}}\nolimits(Z)\le \frac1r\sum_v w_v\mathop{\mathrm{Var}}\nolimits(Z_v).
```

To see this, expand each score in the orthonormal product basis of the other indices' independent indicators of being earlier, using the constant and standardized centered indicator at each coordinate. A nonconstant basis term has nonempty support $A$, so the total weight of scores that can contribute to it is at most $1/r$, by choosing any index in $A$ and using the pairwise load bound. Weighted Cauchy–Schwarz bounds the squared coefficient of the sum by $1/r$ times the weighted sum of squared coefficients. Sum over nonconstant terms. Endpoints of the priority interval have no effect on integrals.

Now average over one priority interval, writing $\langle\cdot\rangle$ for its normalized integral. Put

$$
 \mu_j=\langle m_j^z\rangle,\qquad
 V_j=\left\langle\frac{M_j^z+(r-1)(m_j^z)^2}{r}\right\rangle-\mu_j^2.
$$

By total variance and convexity of the square applied to the centered means, the variance of $Z$ over this interval and all other priorities is at most $\sum_v w_v V_{j_v}$, where $j_v=\ell_v-C_i$. The loss $L_c(x)=\log(1+e^x)-cx$ is convex with second derivative at most $1/4$. Taylor's inequality around the interval mean, followed by convexity, bounds the expected loss by

$$
 \sum_v w_v\left[L_{C_i}(\mu_{j_v})+V_{j_v}/8\right].
$$

Let $B_j^c$ be the average over intervals of $L_c(\mu_j)+V_j/8$.

Each point with $\ell$ ones contributes $\ell$ selected incidences with $\ell-1$ other ones and $d-\ell$ unselected incidences with $\ell$ other ones. Define

$$
 A_\ell=\frac{\ell B_{\ell-1}^1+(d-\ell)B_\ell^0}{d},
$$

omitting zero terms. Since $d\sum_v w_v=g$, summing the losses and averaging over $U$ gives

$$
 \frac{\log N}{g}\le (1-P)A_0 + P\max_{1\le\ell\le d} A_\ell. \tag{2}
$$

The latter maximum exceeds $A_0$ in every row. Comparing (1) and (2) gives the displayed bounds.

## Checking the comparisons

Run `python3 verify.py` beside `scores.json`. Each row contains $d,r,K,1000t$ and then $K$ tables of scores multiplied by 1000, with pairs $(a,b)$ in lexicographic order. The verifier uses rational arithmetic, rounding cube roots upward and integrating polynomials exactly. For the lower bound, each rounded coefficient in the expression for $m_n$ multiplies a nonnegative function on $[0,1]$. Exponentials in the upper bound use the Taylor polynomial through degree 38 and an absolute geometric tail. Logarithms use reduction by powers of two and the series for $`2\mathop{\mathrm{atanh}}\nolimits((x-1)/(x+1))`$ through degree 39 with a geometric remainder. The computations verify strict inequalities for the last column. The conditions on the weights are sufficient conditions. They need not hold for an arbitrary irreducible generating family.

## A nonlinear example

Use the 23 indices in $\mathbb Z/23\mathbb Z$. Let the ground points be all translates of the four triples

```math
\{0,1,3\},\quad \{0,1,6\},\quad \{0,2,10\},\quad \{0,4,11\}.
```

Generator $e_i$ consists of the ground points whose triple contains $i$. The four orbits are distinct, each with 23 members, and $|e_i|=12$. All generators are irreducible by equal size and distinctness. Each point belongs to three generators. Among the twelve within-triple distances on the 23-cycle, distances 1 and 2 occur twice each, distance 9 is absent and the other eight distances occur once. Therefore two generators can meet in zero, one or two points. No points have identical incidence columns.

Taking $w_v=1/12$ gives shared weight at most $1/6$. In particular the row $d=3,r=5$ applies and gives $P>0.51084$. The example also admits a direct count. An omitted-index set $R$ is canonical precisely when every index in $R$ belongs to a triple wholly inside $R$. Indeed this condition is necessary by the formula at the beginning of the proof. Conversely selecting all indices outside such an $R$ reproduces it. A triple is absent precisely when it is contained in $R$.

The script `example.py` tests all $2^{23}$ masks simultaneously using integer bit operations. There are $6,081,432$ distinct unions. The four representative occurrence counts in the order displayed above are

$$
 5,147,422,\quad 5,146,494,\quad 5,141,937,\quad 5,145,294 .
$$

Each is repeated 23 times by cyclic symmetry. This example illustrates the cost of using a single bound for every incidence pattern with the given overlap constraint.
