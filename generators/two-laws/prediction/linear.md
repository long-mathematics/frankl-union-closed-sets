# Sharper comparison for linear generators

Use the notation of [the overlapping case](proof.md). Assume all $g$ generators have size $k$, any two meet in at most one point, and each point occurs in exactly $d$ generators. Put $P=|V|^{-1}\sum_v p_v$ and $J=(\log N)/g$.

**Theorem.** If $4\le d\le9$ and $k\ge d+1$, if $d=10$ and $k\ge12$, or if $d=11$ and $k\ge17$, then $P>1/2$. The lower column bounds $J$ from below and the upper column bounds $J$ from above under $P\le1/2$. The final column gives strict bounds on the mean.

| $d$ | $k$ | $t$ | lower | upper | $P>$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 5 | .750 | .482005 | .481243 | .50109 |
| 4 | ≥6 | .728 | .517662 | .491687 | .53726 |
| 5 | 6 | .785 | .447505 | .442214 | .50767 |
| 5 | ≥7 | .768 | .476773 | .456664 | .52868 |
| 6 | 7 | .810 | .420946 | .414100 | .51011 |
| 6 | ≥8 | .796 | .445133 | .432341 | .51831 |
| 7 | 8 | .828 | .399509 | .393442 | .50912 |
| 7 | ≥9 | .818 | .419756 | .415265 | .50646 |
| 8 | 9 | .843 | .381596 | .377821 | .50577 |
| 8 | 10 | .834 | .398783 | .378985 | .53010 |
| 8 | ≥11 | .826 | .413859 | .402300 | .51666 |
| 9 | 10 | .854 | .366249 | .365646 | .50093 |
| 9 | 11 | .847 | .381016 | .367264 | .52126 |
| 9 | 12 | .840 | .394157 | .368487 | .53948 |
| 9 | ≥13 | .834 | .405956 | .393207 | .51849 |
| 10 | 12 | .858 | .365668 | .359373 | .50985 |
| 10 | 13 | .852 | .377224 | .360570 | .52591 |
| 10 | 14 | .847 | .387697 | .362110 | .53951 |
| 10 | ≥15 | .842 | .397259 | .387364 | .51435 |
| 11 | ≥17 | .849 | .388360 | .382307 | .50879 |

## Lower estimate from an erased neighbor

This extends the first-complete-pair argument for point degree three to arbitrary degree. Use independent omissions $T_i$ of probability $t$ and the resulting indices $R$ of generators not contained in the sampled union. Call an omitted index outside $R$ erased. Fix $s\le k$ and retain any $s$ points of each generator. Write

$$
 n=d-1,\quad q=1-t^n,\quad
 \rho=\left(\frac{t(1-t^{n-1})}{q}\right)^n,\quad
 B=nt^nq^{s-1}\sum_{j=0}^{s-1}(1-\rho)^j.
$$

We prove

```math
J\ge h(t)-\int_0^1 F(tq^s,(1-t)(q^s+Bu))\,du. \tag{3}
```

Decode $T$ in increasing order of independent uniform priorities, given $R$ and the order. At index $i$, with priority $1-u$, the known omitted indices include $R$ and all earlier omissions. If $i\in R$, its bit is determined. Also, if a retained arm $`I_v\setminus\{i\}`$ is wholly among the known omitted indices and $i\notin R$, then $T_i=0$. Let $E$ be the remaining observable event. All probabilities below condition on the priority of $i$.

The mass of $E,T_i=1$ is at most $tq^s$, since no retained arm can be full, meaning wholly omitted. These arms are disjoint by linearity. Given $T_i=0$, no retained arm is full with probability $q^s$. Otherwise take the first full arm in a fixed ordering. For $E$ at least one of its $n$ indices, say $j$, must be erased and later.

For one proposed arm and $j$ in it, fullness costs $t^n$ and the later priority costs $u$. Erasure requires that the arms of $j$ through any $s-1$ other points of $e_j$ are incomplete. These $s-1$ groups are disjoint and avoid the fixed arm and $i$, by linearity. This costs $q^{s-1}$.

Under these conditions the remaining bits are a product of independent blocks. Each block is either a single Bernoulli bit or $n$ Bernoulli bits conditioned not to be all one. In such a conditioned block, decreasing functions $f,g$ on disjoint coordinates have nonpositive covariance. Indeed, writing the expectations on the right under the original product law and $a=t^n$, the conditional covariance equals

$$
 -\frac{a}{(1-a)^2}\big(f(\mathbf{1})-\mathbb E f\big)\big(g(\mathbf{1})-\mathbb E g\big)\le0.
$$

Independent products preserve this property by conditioning on one block and applying the inequality again to the conditional means on the others. Consequently the expected product of nonnegative decreasing functions on disjoint coordinate sets is at most the product of their expectations.

Each earlier retained arm has its $n$ bits in distinct blocks, by linearity. Each bit has conditional mean at least $t(1-t^{n-1})/q$, so the probability the arm is incomplete is at most $1-\rho$. Incompleteness of all $j'$ preceding arms therefore costs at most $(1-\rho)^{j'}$. Sum over positions and proposed erased indices. This gives $\Pr(E,T_i=0)\le(1-t)(q^s+Bu)$. Concavity of binary entropy on $E$, determinism elsewhere, and monotonicity of $F$ in its two arguments bound the conditional entropy of the bit by the integrand of (3). The entropy chain rule gives (3).

## Canonical representations and convexity

Use the uniform law and $C_i=1_{e_i\subseteq U}$. At a fixed index $i$ let $c=C_i$ and let $x_j$ be the fraction of its $k$ arms with exactly $j$ ones in $C$, $0\le j\le n$. If $c=0$, some point of $e_i$ is absent from $U$, so $x_0\ge1/k$. This restriction follows from using the canonical representation throughout.

Predict with the score tables from the overlapping case, averaging the scores on the $k$ arms. For one priority interval use the previous notation $m_j^z,M_j^z$ for the mean and second moment of a single arm score at fixed priority $u$. Put

$$
 f(u)=\sum_j x_jm_j^z(u),\qquad
 \mu=\langle f\rangle,\qquad
 V=\langle f^2\rangle-\mu^2+
 \frac1k\sum_j x_j\left\langle M_j^z-(m_j^z)^2\right\rangle.
$$

Here brackets mean normalized integration over the priority interval. This is the exact variance of the averaged score given the interval and $C$, since the arms are disjoint and independent conditional on the priority. Write $D_c(x)$ for the average over intervals of
$\log(1+e^\mu)-c\mu+V/8$.
As in the overlapping case the expected prediction loss is at most this average, so $J\le\mathbb E D_c(x)$ for a uniform index and union.

For fixed $c$, this function is convex in $x$. The nonlinear variance term is the squared norm of the linear function $f-\langle f\rangle$ in the interval's normalized $L^2$ space. Define

```math
A_j=c(d-j)x_{j-1}-(1-c)jx_j\quad(1\le j\lt d),\qquad Z=(1-c)x_0.
```

Then $\mathbb E A_j=0$ and $\mathbb E Z=1-P$. At a point with $j$ ones among its $d$ indices the selected incidences contribute $j(d-j)$ and the others its negative before normalization. The second identity counts absent points.

For arbitrary real prices $a_j$ and $w>0$, let

$$
 U_0=\max_{c,x}\left[D_c(x)-\sum_{j=1}^{d-1}a_j A_j+w(Z-1/2)\right].
$$

Convexity makes it sufficient to check only $2d$ possibilities. Writing $b_j$ for unit coordinate vectors, use $x=b_j$ for $c=1$, and $x=b_0/k+(1-1/k)b_j$ for $c=0$. The latter are the vertices of the simplex cut by $x_0\ge1/k$. Taking expectations proves

$$
 J\le U_0+w(P-1/2). \tag{4}
$$

## Infinite ranges and verification

In each single-size row take $s=k$ in (3) and use (4). For a range $k\ge s$, use its lower endpoint $s$ in (3) and the upper bound (2) of the overlapping case with $w_v=1/k$ and $r=s$. Indeed $1/k\le1/s$ bounds the shared weight of two generators. This argument needs no monotonicity of the true frequencies.

Run `python3 linear.py` alongside `verify.py` and `linear_scores.json`. Each row records $d,s,1000t$, the price vector $10^7(a_1,\ldots,a_{d-1},-w)$ or an empty list for a range, and four equal-interval score tables at scale 1000. To bound the integral in (3) from above, the checker averages its midpoint values on 32 equal subintervals, using concavity in the affine second mass. It computes scores and bounds logarithms with the same rational routines as in the overlapping case. The last column follows by comparing the certified unrounded lower and upper estimates in (3) and (4), or their analogues for the infinite ranges.
