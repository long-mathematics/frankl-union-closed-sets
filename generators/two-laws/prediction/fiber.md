# Combining the canonical predictor and edge fibers

Use the assumptions and notation of [the linear comparison](linear.md). In particular, the regularity parameters are point degree $d$ and generator size $k$. The family consists of all distinct unions, including the empty one.

**Theorem.** The following fifteen further cases satisfy Frankl's conjecture. The middle columns bound $J=(\log N)/g$ from below and from above under $P\le1/2$. The last column is a strict lower bound for the mean frequency.

| $d$ | $k$ | $t$ | lower | upper | $P>$ |
|---:|---:|---:|---:|---:|---:|
| 9 | 9 | .862 | .349487 | .345979 | .50081 |
| 10 | 9 | .878 | .322201 | .307918 | .51029 |
| 10 | 10 | .870 | .338460 | .314208 | .52108 |
| 10 | 11 | .864 | .352839 | .346812 | .50894 |
| 11 | 9 | .891 | .298776 | .297360 | .50105 |
| 11 | 10 | .884 | .314521 | .305147 | .50804 |
| 11 | 11 | .878 | .328463 | .309123 | .51798 |
| 11 | 12 | .872 | .340950 | .313402 | .52702 |
| 11 | 13 | .867 | .352207 | .317891 | .53457 |
| 11 | 14 | .862 | .362443 | .320760 | .54280 |
| 11 | 15 | .857 | .371805 | .323134 | .55070 |
| 11 | 16 | .853 | .380410 | .324944 | .55824 |
| 12 | 11 | .889 | .307219 | .303135 | .50383 |
| 12 | 12 | .884 | .319330 | .308774 | .51006 |
| 13 | 13 | .889 | .310926 | .308561 | .50234 |

Take $s=k$ in (3) of the linear comparison for the lower bound. We give the full argument for the additional information used in the upper bound.

## Two counts of single-point changes

In a row $A\in\mathcal F$ call a missing point addable if it can be adjoined while staying in $\mathcal F$, and blocked otherwise. A present point is removable if it can be deleted while staying in $\mathcal F$. Let $Q,L,M$ denote the expected fractions of all points that are addable, blocked and present but nonremovable, respectively, for the uniform row. Each valid single-point addition pairs with a removal. Hence

$$
 Q+L=1-P,\qquad M=P-Q.
$$

A generator is full if it is contained in $A$, near-full if it lacks one point. A leaf of a full generator is a point in it covered by no other full generator. Let $N_e$ indicate a near-full generator, and $T_e$ a full generator with exactly one leaf. For a uniform row and generator,

```math
2Q\le (d/k)\,\mathbb E(N_e+T_e). \tag{5}
```

An addable point has at least one near-full generator missing just that point. If it has only one, adding the point makes this generator full with exactly one leaf, since every previously present point had support already. This association is injective because the unique leaf identifies the addition. The factor $d/k$ is the number of generators divided by the number of points.

For a full generator $e$ having $b>0$ leaves, let $r$ count its nonleaves that lie in no other full generator with a leaf. Set $u_e=r+b\mathbf{1}_{b>1}$ in this case and zero otherwise. Every counted nonleaf is nonremovable because deleting it would leave a leaf of $e$ unsupported. If $b>1$, deleting any leaf also leaves another unsupported. These counted points are disjoint across generators by definition, whence

```math
(d/k)\,\mathbb E u_e\le M. \tag{6}
```

## Fiber data

Fix $e$ and $B=A\cup e$, and vary the row $A$ in this fiber. The full row $B$ occurs once. Let $b$ be the number of leaves of $e$ there. For $b>0$ take $r$ as above at $B$, and for $b=0$ put $r=k$.

Every other row omits all $b$ leaves and a subset of the $r$ available nonleaves. Indeed a leaf cannot survive without $e$. A nonleaf in another full generator with a leaf cannot be omitted, since by linearity that other leaf lies outside $e$ and needs its support. Restoring any subset of the omitted nonleaves gives a row again, as each has a supporting generator in $B$ meeting $e$ just at that point. The allowed subsets of omitted nonleaves therefore form a down-set. If $b=0$ this down-set includes the empty omission giving the full row. For $b=1$, the row omitting only the leaf always exists. Every other point has a supporting generator avoiding that leaf, since the only full generator containing it is $e$ and all the other points of $e$ are nonleaves.

For a down-set on $r$ positions, the numbers of members of size $j$, divided by $\binom rj$, are nonincreasing, as follows by counting adjacent pairs between successive levels. Its level sizes are therefore a convex combination of binomial prefixes, including the empty prefix if necessary. A linear score summed over all rows of the fiber can be checked on each prefix. This remains valid for an upper bound on the average by multiplying the proposed bound by the size of the fiber first.

For each tested prefix form counts $n_i$ of rows omitting $i$ points of $e$. Start with $n_0=1$ and the other counts zero, then set

$$
 n_{b+j}=\binom rj\quad (\mathbf{1}_{b=0}\le j\le h).
$$

Test $0\le h\le r$ for $b=0,1$ and $-1\le h\le r$ for $b\ge2$. Write $S=\sum_i n_i$. In every nonfull row missing at least two points of $e$, the omitted leaves are precisely its blocked omissions on $e$. Indeed restoring a leaf alone cannot complete $e$, and no other full generator of $B$ covers it. A sole omission is addable. Consequently the prefix averages for the fractions of present, blocked and addable points on $e$, and their difference corresponding to $M$, are

$$
 p=1-\frac{\sum_i i n_i}{kS},\qquad
 l=\frac{b(S-1-\mathbf{1}_{b=1})}{kS},\qquad
 q=1-p-l,\qquad m=p-q.
$$

The two scaled counts in (6) and (5) are

$$
 U=\frac{d\mathbf{1}_{b>0}(r+b\mathbf{1}_{b>1})}{kS},
 \qquad H=\frac{d(n_1+\mathbf{1}_{b=1})}{kS}.
$$

In the aggregate the point-on-generator fractions average to the corresponding global fractions by regularity.

## Feeding the fiber into the predictor

For the canonical bit $c$ of $e$, the zero-arm fraction $x_0$ from the linear comparison has a fixed value at each level. In the full row $c=1$ and $kx_0=b$, since the points with no other selected generator are exactly the leaves. In any row missing $i>0$ points, $c=0$ and $kx_0=i$, since the points with no other selected generator are exactly the missing points.

Use the loss bound $D_c(x)$ and zero-mean prices $A_j$ from the linear comparison. For fixed real $a_j$ put

$$
 V(c,i)=\max_{x_0=i/k}\left[D_c(x)-\sum_{j=1}^{d-1}a_jA_j\right]
$$

over probability vectors $x$. Convexity reduces this maximum to the $d-1$ vectors with all the remaining mass at a single positive index. For $\alpha,\beta\ge0$ and $w>0$ let $U_0$ be the maximum over the displayed prefix choices of

$$
 \frac{V(1,b)+\sum_{i=1}^k n_i V(0,i)}{S}
 -\alpha(U-m)-\beta(2q-H)-w(p-1/2).
$$

By the prefix argument the same upper bound holds on every actual fiber. Averaging over all row-generator pairs and using (5), (6), and $\mathbb E A_j=0$ gives

$$
 J\le U_0+w(P-1/2).
$$

The entropy bound and both local counts use the same uniform row, making this averaging valid.

Run `python3 fiber_check.py` alongside `fiber_scores.json`, `linear.py` and `verify.py`. Each certificate row records $d,k,1000t$, then $10^7(a_1,\ldots,a_{d-1},\alpha,\beta,w)$, then the integer score tables as in the linear comparison. The checker uses the same rational bounds for all transcendental quantities.
