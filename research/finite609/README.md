# How the sixteen-element bound gives a 609-set bound

Computer-assisted research draft, 26 December 2026. Independent mathematical review is pending.

A counterexample is a finite union-closed family of distinct finite sets with nonempty union in which every point belongs to strictly fewer than half the members. The degree of a point is the number of members containing it. Points with identical incidence columns can be identified without changing the number of members, closure or the degrees of the representatives.

**Claim.** Every counterexample has at least **609 members**, counting the empty set if present. Its third-largest degree among distinct nonzero incidence columns is at least **304**.

This is a follow-up to [version 10 of the paper](https://github.com/long-mathematics/frankl-union-closed-sets/tree/1feeb59a6e2cdf69064984d90bc6691aa3b072a5/research/fifteen/manuscript). That manuscript proves the [601-set bound](../finite601/README.md) and the [sixteen-element bound](../fifteen/README.md). We use both as inputs. The new calculation covers the four odd sizes from 601 through 607 in a single interval. The extra point allows us to count members on thirteen points instead of twelve. A separate estimate handles one box by considering both large and small disagreement probabilities.

## The extra point

If there is a counterexample with at most 608 members, minimize the number of members and then the number of points. Use the normalization and directional lemmas of Section 2 of the paper. In particular the minimum is odd, since at even size deleting an inclusion-minimal member preserves strict failure. With $m$ members and $n$ distinct nonzero columns we have

$$
601\le m\le M=607,\qquad 16\le n\le (m-1)/2\le303.
$$

We retain the notation and the master inequality of Sections 3–7. In the size term start with sixteen omission marks and charge for the sixteenth dimension, as in the [earlier dimension calculation](../finite551/frontier/README.md#dimension-and-suffix-selection). The remaining affine adjustment has endpoints zero and $303-16=287$ additional dimensions. For the five-coordinate estimate take eight lightest points among thirteen outside the initial list, bounding the total weight of any $j$ of the eight by $j/(j+5)$. In particular the older cap $0.200$ on a single weight and the cap $0.556$ on the sum of five are conservative. The smaller bound $1/6$ on the lightest of six points also justifies the single-bit estimate at $0.167$.

The free-block lemma of Section 9 still applies. The two comparisons in its twelve-point argument hold at $M$ and hence throughout the interval, since $2784+3(M-300)>6M$ and $2784+9\cdot120>6M$. The fourteen-point argument uses $49322/11>7M$. For the [boundary estimates](../finite551/multiple/README.md), enumerate the exterior fibre sizes anew for each of the four odd values of $m$. The dense suffixes still have length at most $35$ since $606<36\cdot17$. The verifier retains 587 and 591 as lower bounds in the old upper estimates for union probabilities. In each case a smaller denominator weakens the estimate.

## Notation for the two estimates

Use natural logarithms. For the minimizing weights $w_i$ of Section 3, set $S(A)=\sum_{i\in A}w_i$, $F(s)=\exp(-1.78s-3.27s^2)$ and $h=m^{-1}\sum_A F(S(A))$. Draw $X,Y$ independently with law $\nu(A)=F(S(A))/(mh)$ and put $Z=X\cup Y$. Write $p=\mathbb E S(X)$, $q=1-p$ and $W=\mathbb E S(X)^2$. Every active point (one with $w_i>0$) has marginal $p$ under $\nu$. A box gives closed intervals for $p,h,W$, with subscripts $-$ and $+$ denoting their endpoints.

For $\lambda=\phi q$ with $\phi=(1+\sqrt5)/2$, let $G=H(Z)-\lambda H(X)$ and let $G_I$ denote the same difference after restriction to a list $I$ of coordinates. Section 3 gives $0\le G_I\le G$. The master inequality of Section 4 uses $G^\#=G+R+D_J$, where $D_J\ge0$ is the slack in the score bound and $R$ sums the nonnegative divergences against the reference masses $Y_0(S(A))/m$ of that section.

## Counting on thirteen points

For the signed comparisons used in Section 12 we need a uniform lower bound on $G^\#-G_I$. It suffices to consider the empty list and lists of at most three active points containing a pair whose distance $d=\Pr(X_i\ne X_j)/2$ exceeds the comparison threshold $C$. Here $X_i$ denotes the membership bit at $i$. Use the original seven-coordinate estimate when there is a free seven outside the list. A set is free if it contains no nonempty member. For the empty list a free seven exists by the fourteen-point argument.

Suppose there is no free seven outside the list. Choose **thirteen** points $V$ outside it. Let $\mathcal P$ be the nonempty members contained in $V$. Each deletion of one point from $V$ leaves a twelve-set to which the [189-member lemma](../finite601/count.md) applies. Counting a member $A$ once for each deletion outside it gives

$$
13\cdot189\le\sum_{A\in\mathcal P}(13-|A|)\le10|\mathcal P|.
$$

The last inequality uses the exclusion of singletons and pairs. Hence $|\mathcal P|\ge246$.

We show that the divergence on $\mathcal P$ alone supplies the required gain after the empty output has been accounted for. Put $x=1-p_- -C$. The probability of omitting both points of the pair is $1-p-d\le x$. Since every member of $\mathcal P$ omits both points, $\nu(\mathcal P)\le x-1/(mh)$ and $\Pr(Z\in\mathcal P)\le x^2$. The first bound subtracts the empty member. The second requires both inputs to omit the pair.

For $e=0.44,0.46,\ldots,0.90$ let $L_e$ be a nonnegative lower bound on $Y_0(s)+eF(s)/h_+$ for $0\le s\le1$. The checker uses the mesh of width $0.0005$ from Section 12. Then

$$
\sum_{A\in\mathcal P}Y_0(S(A))
\ge 246L_e-e(Mx-1/h_+).
$$

Indeed $\sum_{A\in\mathcal P} F(S(A))/h_+\le m\nu(\mathcal P)\le Mx-1/h_+$. Take the maximum of these lower bounds and call it $Z_0$. For a row with probability $z$ under the law of $Z$ and reference $y=Y_0(s)/m$, the inequality $z\log(z/y)-z+y\ge (1-\exp(-1/4))y-z/4$ follows by minimizing the difference in $z$. Thus the divergence on $\mathcal P$ contributes at least $(0.221 Z_0-Mx^2/4)/m$. The checker verifies $Z_0\ge0$ and a lower bound of $M\gamma$ for the numerator, where $\gamma>0$ is the required gain after accounting for the empty output. Dividing by $m\le M$ gives at least $\gamma$. This avoids the six additional edge estimates used in the corresponding case of Section 12.

## A pair with high disagreement

Let $D$ be the largest distance $d_{ij}=\Pr(X_i\ne X_j)/2$ over active pairs, and put $T=d_{ij}$ for independently sampled indices with law $w$, allowing repeats. Then $0\le T\le D\le p\le1/2$ and $\mathbb E T=\mu=p-W$, since $d_{ij}=p-\Pr(i,j\in X)$.

If $D>0.470$, the gain on a pair attaining $D$ is **greater than $0.080$**. Indeed $q<0.530$. The two input bits are specified by their disagreement indicator and the first bit. The probability of agreement is below $0.060$, so their joint entropy is at most $\log 2+H_2(0.060)<0.922$, where $H_2$ denotes binary entropy in nats. The output probabilities on these two bits are $a=(q-D)^2$, $b=q^2-a$ twice and $c=1-2q^2+a$. Thus

$$
a^2+2b^2+c^2\le0.0036^2+2(0.2809)^2+0.5036^2<\exp(-0.880).
$$

By Jensen's inequality for the negative logarithm the output entropy exceeds $0.880$. The multiplier $\lambda=\phi q$ is below $0.858$, giving gain greater than $0.880-0.858\cdot0.922>0.080$.

We use this only on the box $0.480\le p\le0.482$, $0.189\le h\le0.193$, $0.226\le W\le0.234$ with $B\ge9$. The mode-zero test of the verifier uses $G^\#-B\mathbb E T^2\ge -0.482B\mu$, since $T^2\le0.482 T$. For $D>0.470$ we gain the pair contribution above, since the remaining entropy increments, divergence and slack are nonnegative. For $D\le0.470$ the bound $\mathbb E T^2\le D\mu$ improves that same estimate by at least

$$
(0.482-0.470)\cdot9\cdot(0.480-0.234)>0.020.
$$

The replay needs at most $0.020$ on this box, before any empty-output payment. The two alternatives each suffice.

## Verification

The [checker](verify.py) uses integer arithmetic and requires only the Python standard library. It reads the pinned source and certificates of the [601-set calculation](../finite601/README.md#verification). The 601-set and sixteen-element theorems and their mathematical lemmas are prerequisites. The checker validates the parent indices against the comparison tables from the 521-set proof and replays all 25 Gram comparisons added since then. It also checks the new ranges for dimension and size, the fibre profiles, the arithmetic of the thirteen-point count and the pair estimate. A single mode-one box is split at $h=0.222$. The lower half uses the old coefficients. The upper half has a new vector of integers in the checker. SciPy with HiGHS helped find the vector. The verifier uses only the resulting integers and directed rounding. It needs no solver.

Run these commands in this directory, using Bash and Python 3.10 or later. The first Python command replays the twelve-point count. The last argument to the second command sets the number of workers.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB ../finite601/interior.py | diff -u ../finite601/interior.txt -
python3 -IB verify.py ../finite601 8 | diff -u replay.txt -
~~~

The 25 Gram comparisons cover 2,461,272 tested subboxes. The main calculation excludes all 1,798 parameter boxes. The [recorded output](replay.txt) uses the previous return codes, with 49 for the strengthened seven-coordinate calculation and 50 for the high-disagreement estimate. Each box is checked on the whole size interval. This contradicts the existence of the chosen minimum and proves the size bound.

## The third-largest degree

As in Section 1 of the paper, start with any counterexample and order its distinct nonzero columns by degrees $d_1\ge d_2\ge d_3=c\ge\cdots$. While some degree exceeds $c$, remove a member minimal among those containing that point. Closure survives since any union representing the removed member would need a proper subset containing the point. At most $(d_1-c)+(d_2-c)$ removals are needed, leaving at least $2c+1$ members since $d_1+d_2<m$. Delete inclusion-minimal members until exactly $2c+1$ remain. The union is nonempty and all degrees are at most $c$, so the result is a counterexample. Hence $2d_3+1\ge609$, or $d_3\ge304$. In particular any counterexample of size 609 would have at least three distinct columns of degree exactly 304.
