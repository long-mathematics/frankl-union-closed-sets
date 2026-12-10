# How much dependence can the entropy comparison require?

There is a precise obstruction even if one computes the output entropy **exactly**, optimizes every generator probability separately, and allows arbitrary dependence within independent groups. It applies to the comparison with an upper bound obtained by relaxing the uniform law to arbitrary laws subject to the counterexample frequency cap and the same support. An upper bound using identities specific to the uniform law can escape this obstruction.

## The obstruction

Let $n\ge48$, $`\mathcal F=\{\varnothing\}\cup\{A\subseteq[n]:|A|\ge3\}`$ and $m=2^n-n(n+1)/2$. The irreducibles are all triples. The family itself satisfies Frankl strictly. At each coordinate the number of sets containing it is $2^{n-1}-n$, which exceeds $m/2$ by $n(n-3)/4$.

Let $H_*$ be the largest entropy of a law on this family with each point frequency at most $1/2-1/m$. This even uses the full integer rounding for even $m$. For odd $m$ the cap used here is stronger than the integer constraint, making the obstruction stronger.

**Theorem.** Suppose $Z_1,\ldots,Z_s$ are independent random members of $\mathcal F$, and $Q$ is the law of their union. If $H(Q)\ge H_*$, there is a *single* index $j$ such that

```math
\Pr(Z_j=e)>0.46\,\Pr(Z_j=\varnothing)>0
 \qquad\text{for every triple }e.
 \tag{1}
```

In particular, for $n=48$ one block must be able to produce all $17{,}296$ irreducibles. This rules out every proper partition of the generators into independent blocks, even when the choices inside each block have arbitrary dependence. It also applies to overlapping lists of generators. It does not exclude adaptive choices, mixing dependent laws, or comparing entropy after imposing extra restrictions on the uniform distribution.

### Near-maximal entropy controls each atom

Let $U$ denote the uniform law on $\mathcal F$. Write $S=|A|$, $b=n(n+1)/2$, $\mu=\mathbb E_U S$, $`\sigma^2=\mathop{\mathrm{Var}}\nolimits_U S`$ and $a=\mu-n/2+n/m$. We have

```math
0\lt a\le n(b+2)/(2m),\qquad \sigma^2\ge n/8.
```

Indeed the full cube has mean $n/2$ and variance $n/4$. Removing $b$ sets changes the mean by at most $nb/(2m)$, and removes at most $bn^2/4$ from the sum of the squared deviations about $n/2$. Thus $\sigma^2\ge n/4-bn^2/(4m)-(nb/(2m))^2$. For $n\ge48$ we have $m\ge 2^{n-1}$ and $n(b+2)/m<1/16$. These coarse bounds imply the claims.

The law $R$ with density $1-a(S-\mu)/\sigma^2$ relative to $U$ is positive since $an/\sigma^2\le 4n(b+2)/m<1$. Its mean size is $n/2-n/m$, and symmetry gives each coordinate the desired cap. By $\log x\le x-1$,

$$
 m D(Q\Vert U)\le mD(R\Vert U)
 \le ma^2/\sigma^2\le 2n(b+2)^2/m<10^{-6}.
$$

For the numerical inequalities one may replace $m$ by $2^{n-1}$ throughout. At $48$ the last bound is below $10^{-6}$ and each resulting ratio decreases, since $(b(n+1)+2)/(b(n)+2)\le (n+2)/n$ with $b(n)=n(n+1)/2$.

For $x_A=m Q(A)$, the sum of $x_A\log x_A-x_A+1$ over $A$ equals $mD(Q\Vert U)$. Each summand is nonnegative and at least $(x_A-1)^2/(2\max(1,x_A))$ by integration of the second derivative. Consequently $|x_A-1|<0.004$ for every $A$. In particular $Q(\varnothing)>0$, and

$$
 r=0.99\ <\ Q(A)/Q(\varnothing)\ <\ 1.01=R_0. \tag{2}
$$

### Four points force a common block

Put $w_{je}=\Pr(Z_j=e)/\Pr(Z_j=\varnothing)$ for triples $e$. All denominators are positive by independence. A nonempty input contained in a triple must be that triple itself. Hence

$$
 \prod_j(1+w_{je})=1+Q(e)/Q(\varnothing),\qquad
 W_e:=\sum_j w_{je}\ge\log(1+r)>0.68,\qquad w_{je}\le R_0 .
$$

Fix a four-set $T$ with its four triples. If all their weights in all blocks were at most $0.35$, then the normalized probability $Q(T)/Q(\varnothing)$ from outcomes with exactly two nonempty blocks producing different triples would be at least

```math
\sum_{\{e,f\}\subseteq\binom{T}{3}}\sum_j w_{je}(W_f-w_{jf})
 >6(0.68)(0.68-0.35)>R_0.
```

This is impossible. Fix any one block $j$ for the next step and write $x_e=w_{je}$ for the four triples. The ratio for the other blocks to produce precisely $f$, relative to all of them being empty, is at least $s(x_f)=(r-x_f)/(1+x_f)$ by the product formula. The events in which block $j$ gives $e$ and the other blocks give a different $f$ are disjoint. Therefore

$$
 R_0\ge \sum_{e\ne f}x_e s(x_f).
$$

Designate any one of the four weights by $x$, and let $y$ be the mean of the other three. Since $s$ is convex and decreasing, this last sum is at least

$$
 G(x,y)=3\big[(x+2y)s(y)+y s(x)\big]. \tag{3}
$$

Indeed the terms with the designated triple follow by Jensen, and the remaining terms use $\sum_{i=1}^3 x_i s(x_i)\le y\sum_{i=1}^3 s(x_i)$ for the other three weights.

For fixed $x\in[0,R_0]$, $G$ is concave in $y$, since the nonlinear term in $(x+2y)s(y)$ is $(x-2)(1+r)/(1+y)$. The following checks exclude both intermediate weights and mixtures of small and large weights.

* For $0.35\le x\le0.46$, $G(x,0)\ge 3(0.35)r>R_0$. Also $G(x,R_0)\ge G(0.46,R_0)>R_0$ since $s(R_0)<0$ and $s$ decreases. Concavity excludes this entire range.
* If $x<0.35$ and some other weight exceeds $0.46$, then $y>0.15$. The endpoint $R_0$ is excluded as above. At $0.15$, $G(x,0.15)\ge G(0,0.15)>R_0$ since $s(0.15)>0.15(1+r)$. Concavity again gives a contradiction.

Thus for each fixed block on any four-set, the four weights are either all below $0.35$ or all above $0.46$. At least one block has the second property. Keep that block fixed. Any triple can be reached from any other by replacing one point at a time. Two consecutive triples lie in a common four-set, so the large weights propagate to every triple, proving (1).

## A dependent law that avoids the obstruction

Here the exact uniform law has a simple conditional construction. With probability $1/m$ output the empty set. Otherwise choose the first three elements $i<j<k$ of the output, assigning the triple unconditional probability $2^{n-k}/m$. Force this triple, and for each $\ell>k$ independently add $`\{i,j,\ell\}`$ with probability $1/2$. Every nonempty member has one such initial triple and is obtained with probability $1/m$.

The dependence needed in this example can therefore be introduced by a single random choice of a triple before using independent bits. An arbitrary family may have very few individually addable points after that first choice. The construction supplies no general bound on how much information the initial choice must carry.

## Two extensions of the obstruction

**Higher uniformity.** The same proof applies to all $k$-sets on $n$ points, with $k\ge3$, whenever $b=\sum_{i=1}^{k-1}\binom ni$, $m=2^n-b$, $n(b+2)/m<1/16$ and $2n(b+2)^2/m<10^{-6}$. The mean size exceeds $n/2$ since these inequalities require $k\le n/2$ (otherwise $b\ge 2^{n-1}-1$). All the removed nonempty layers are strictly below the mean of the cube. The same variance and tilt estimates apply.

In the last step take any four distinct $k$-sets in a common $(k+1)$-set $T$. Any two already have union $T$. Restricting the sums to these four still gives lower bounds on $Q(T)/Q(\varnothing)$. Thus the same block that has weight above $0.46$ on some $k$-set has it on all adjacent $k$-sets, and therefore on every $k$-set. For example $k=12,n=150$ satisfy the numerical conditions. Here each point's exteriors have transversal number $139$, below $(2^{11}-1)/11$. The transversal test on the whole family is therefore insufficient in this example as well.

**Small cube density.** Take the direct product of $h$ disjoint copies of the triple family, with $h$ arbitrary. The density of this product in the Boolean cube is $(m/2^n)^h$, tending to zero. Its irreducibles are the individual triples inside the separate copies. The product law $R^{\otimes h}$ has frequencies at most $1/2-1/m^h$. Any independent-block output beating the corresponding entropy optimum must have entropy at least $hH(R)$. By subadditivity, at least one component has entropy at least $H(R)$. Projecting the independent blocks onto that component preserves their independence, so a single projected block must be able to produce all its triples. Thus this obstacle to independent sampling persists at arbitrarily small density. The product examples are decomposable.
