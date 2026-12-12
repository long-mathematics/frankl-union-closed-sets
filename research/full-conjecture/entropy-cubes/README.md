# Near-capacity input laws force Boolean cubes

Research draft · 11 December 2026 · [Height and sparsity](asymptotic.md) · [Conditional frequency transfer](transfer.md)

**Update.** The [chain and partition proof](cutoff.md) gives a finite size cutoff at every fixed height. A [projection argument](supersets.md) strengthens the count of comparable pairs.

The [low-rank counting argument](trimming.md) reduces the cutoff at height seven from [the previous $2^{80}$](collision.md) to fewer than $2^{32}$ nonempty members. The [adaptive thresholds](adaptive.md) also give a bound using the mean chain length.

The [overlap bound](profiles.md) limits the sizes of several subfamilies at once. It also gives a five-column test near the top of the remaining height-seven range.

The [tournament examples](tournaments.md) test how strongly the height estimate depends on uniform counting.

Let $\mathcal F$ be union-closed, with $m$ distinct members and nonempty union. A join-embedded Boolean cube of dimension $d$ is an injection from subsets of a $d$-set to members of $\mathcal F$ preserving unions. It gives a chain of at least $d$ nonempty members. All logarithms here are natural.

**Theorem.** For every fixed $p<1/2$ there is $c(p)>0$ such that if every element occurs in at most $pm$ members, the family contains a join-embedded Boolean cube of dimension at least $c(p)\ln m$. The same asymptotic conclusion holds for any law on the family of entropy $(1-o(1))\ln m$ with all occurrence marginals at most $p$, allowing an $o(\ln m)$ error in the dimension. In particular, for families with $m\to\infty$ and height $o(\ln m)$ the maximum uniform frequency has lower limit at least one half.

The conclusion concerns a projection containing a full face with a compatible choice of lifts. Varying one bit can change several coordinates outside that projection. The argument does not require the computer-assisted frequency claims in the companion note.

## Proof

Write $h$ for binary entropy in nats and $\varphi=(1+\sqrt 5)/2$. Draw $X$ from the given law and $Y$ independently with the same law. Set $H=H(X)$, $\Delta=\ln m-H$ and $s=1-p$. We can assume $0<p<1/2$. Choose $0.8\le q<1$ so that
$$
\tau=s h(q)/q<\ln2,\qquad
g=s\,h(q^2)/(q h(q))-1>0.
$$
Such $q$ exists since the ratio $h(q^2)/(q h(q))$ tends to two. Set $b=\max(0,1-\varphi s)$. Use any $0<a<1/2$ with $(a+p)h(a/(a+p))<\tau$.

Repeatedly delete a coordinate whose conditional entropy given all the others still present is at most $\tau$. Write $V$ for the remainder. Read first $V$ in any order and then the deleted coordinates in reverse deletion order. For a coordinate in this read let $Q$ be the conditional absence probability given the earlier bits of $X$, and $Q'$ its independent copy from $Y$. Put $e=\mathbb E h(Q)$ and $u=\mathbb E h(QQ')$. Conditioning each union bit on both input histories gives
$$
\ln m\ge H(X\cup Y)\ge \sum_i u_i,\qquad H=\sum_i e_i.
$$

At all reads $u\ge\varphi s e$ by [Chase and Lovett, Corollary 3.2](https://arxiv.org/abs/2211.11689). At a deleted read $e\le\tau$ implies $u\ge(1+g)e$. Here are the scalar details. Set $A(x)=h(x)/x$, $z=\mathbb E Q\ge s$ and let $A(t)=e/z$. The independent product fit gives $u\ge z^2 A(t^2)$. Indeed, under size bias by $Q/z$ the mean of $A(Q)$ is $e/z$, and $A(yA^{-1}(v))$ is convex in $v$ for fixed $0<y\le1$. Its derivative at $v=A(x)$ is $\ln(1-xy)/(y\ln(1-x))$, a decreasing function of $x$ by expanding the logarithms and taking the mean of $y^{j-1}$ with weights proportional to $x^j/j$. Apply Jensen twice. Since $A$ decreases, $t\ge q$. The ratio $A(t^2)/A(t)$ is increasing for $t\ge0.8$ by the elementary derivative estimate in [Yang and Zhang, Lemma 3.4, step 3](https://hexagonmath.org/pdf/2612.01098v1#page=6), giving the claim when $e>0$. At $e=0$ it is immediate. This calculation uses the product fit of [Pebody](https://arxiv.org/abs/2211.13139).

Writing $H_V=H(X_V)$ and $v=|V|$, we have proved
$$
gH-\Delta\le (g+b)H_V\le(g+b)h(p)v . \tag{1}
$$

For each $i\in V$, let $a_i$ be the probability that the projected input omits $i$ and has a partner in the projected input support differing only by adding $i$. Write $b_i$ for the analogous probability of an occupied bit with a lower partner, so $b_i\le p$. Given all other projected bits we know whether both options occur. On a single-option fibre the conditional entropy is zero. On the double fibres Jensen's inequality bounds the average entropy by that of their aggregate binary law. Thus
$$
\tau < H(X_i\mid X_{V\setminus\{i\}})\le(a_i+b_i)h(a_i/(a_i+b_i))\le(a_i+p)h(a_i/(a_i+p)).
$$
The two-mass expression increases in each argument, as its first partial derivative is $\ln(1+b_i/a_i)$, and similarly for the second. Hence $a_i>a$.

There is a projected row $B$ with a set $I$ of at least $av$ such available additions. Choose one original row over $B$ and one over each $B\cup\{i\}$ for $i\in I$. To lift $J\subseteq I$, unite the first row with the rows selected for $i\in J$. Projection recovers $B\cup J$ and the lift preserves union. This proves the finite dimension bound
$$
d\ \ge\ \frac{a\,(gH-\Delta)}{(g+b)h(p)} .
$$
When the right hand side is positive, the chosen projection is nonempty. The proof works more generally if the input support is contained in a union-closed output space of size $m$.

The [average version](extensions.md) permits the bottom of the cube to be the actual sampled row. It forces many comparable pairs and strengthens the height restriction using the average number of independent additions.

## Numerical choices

The table gives conservative lower bounds for $c(p)=ag/((g+b)h(p))$.

| $p$ | $q$ | $a$ | Lower bound |
| ---: | ---: | ---: | ---: |
| .38880 | .886 | .098 | .076 |
| .390 | .898 | .085 | .063 |
| .400 | .951 | .0355 | .0195 |
| .410 | .975 | .0167 | .007 |
| .420 | .9876 | .0078 | .00247 |
| .430 | .9945 | .00333 | .0008 |
| .440 | .9979 | .00122 | .00021 |
| .450 | .9994 | .000339 | .00004 |

For example, in a separating strict counterexample with $m\le6n+1$ remove the top and the $n$ maximal omission members. Every maximal column occurs in $n$ removed rows, and every remaining column is dominated by a maximal one. In the $N=m-n-1$ remaining rows each degree is at most $(N-n)/2\le .4N$. Here $N\ge n$ since a maximal column has degree at least $n$. Apply the theorem with the uniform residual law. Its $\Delta=\ln(m/N)$ is bounded by $\ln3$. Thus along any such sequence there are cubes of dimension at least $.0195\ln m-O(1)$. This implication does not assume a uniform frequency bound of $.4$ in the original family.

The argument loses strength as $p$ approaches half, and does not settle Frankl at fixed height. Run `python3 -IB check.py` here to reproduce the [rational scalar checks](checks.txt). The logarithms use the positive odd series for the inverse hyperbolic tangent after scaling by powers of two. The script also checks the numerical constants of the companion note. The mathematical deductions and their implementation were prepared with AI assistance and require independent review.
