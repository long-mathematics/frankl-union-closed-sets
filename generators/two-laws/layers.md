# A finite theorem from the first layers of the generator cube

Write $g$ for the number of nonempty generators, $m$ for the number of distinct unions including $\varnothing$, and $I_v$ for the generators containing point $v$. Let $\mu$ be a probability measure on the points. The weighted mean frequency is $P=\sum_v\mu_v p_v$.

**Theorem.** Suppose $1\le r<g$ is an integer and the following three conditions hold.

1. No generator is contained in the union of at most $r$ other generators.
2. Every union of $r+1$ distinct generators has $\mu$-mass at least $1/2$.
3. Each point of positive mass has degree at least $(g+r)/(r+1)$.

Then $P\ge1/2$, strictly if $r\ge2$.

**Proof.** Put $B(n,r)=\sum_{j=0}^r\binom nj$ with the usual zero convention. For any set of at most $r$ generator indices, the corresponding union contains exactly the selected generators by condition 1. Thus these $B(g,r)$ selections give distinct unions. Conditioning the uniform union on this portion of the family gives exactly the uniform law on selections of size at most $r$.

For a positive-mass point of degree $d$ put $a=\lceil(g+r)/(r+1)\rceil\le d$. Its absence probability under this conditional law satisfies

$$
 \frac{B(g-d,r)}{B(g,r)}
 \le \frac{B(g-a,r)}{B(g,r)}\le \prod_{i=0}^{a-1}\frac{g-i}{g+r-i}
 =\prod_{j=1}^r\left(1-\frac a{g+j}\right)
 \le \left(\frac r{r+1}\right)^r\le\frac12 . \tag{1}
$$

For the product estimate use $B(n,r)=B(n-1,r)+B(n-1,r-1)$ and $B(n-1,r)\le(n/r)B(n-1,r-1)$ when $n\ge r$. The latter follows by comparing the last binomial term with $\binom{n-1}{r-1}$. Since $a\le g-r+1$ for $r<g$, every step has $n\ge r$. The penultimate inequality uses $a\ge(g+r)/(r+1)$. The last follows by expanding $(1+1/r)^r$, strictly for $r\ge2$.

Every other union contains at least $r+1$ generators and has mass at least half by condition 2. Averaging the two parts gives the result.

## Equal pairwise intersections

**Corollary.** Suppose each generator has size $k$, every point has degree $d$, and any two distinct generators intersect in exactly $\lambda$ points. The mean point frequency is at least half. No bound on $d$, $k$ or $\lambda$ is needed.

If $d=1$, the generators are disjoint and the mean is exactly half. Otherwise $1<d<g$ for distinct equal-sized generators, and double counting through one generator gives

$$
 \frac{k}{\lambda}=\frac{g-1}{d-1}.
$$

Set $r=\lceil k/\lambda\rceil-1$. At most $r$ other generators cover at most $r\lambda<k$ points of a given generator. A union of $r+1$ generators contains at least

$$
 (r+1)k-\binom{r+1}{2}\lambda > (r+1)k/2
$$

points by the first two terms of inclusion-exclusion. There are $gk/d$ points altogether and $(r+1)d\ge g+r$, so the union contains more than half. These inequalities verify all three conditions with uniform $\mu$. In fact the mean is strictly above half for $d>1$, since the full union belongs to the remaining portion and has mass one.

The proof also works with pairwise intersections **at most** $\lambda$ whenever $(r+1)d\ge g+r$ for this choice of $r$. In particular, the equal-intersection case includes the duals of arbitrary balanced incomplete block designs with distinct generator columns.
