# Overlap required when union with a member merges sets

**Update.** A [prediction inequality](../../tensor/decision-trees/README.md#4-local-tests-and-limitations) reduces the right side of (1) and excludes the rank example below without fixing any coordinates.

Let $F$ be a finite union-closed family. Mark any coordinates $K$, fix an occupied trace $s$ on $K$, and choose a member $B$. Let $w$ be the number of members with trace $s$. Let $c$ count members containing $B$ whose trace is $s\cup (B\cap K)$. For a uniformly chosen member $X$ in the source trace,
$$
\log_2(w/c)\le 2\,\mathbb E|X\cap(B\setminus K)|. \tag{1}
$$
All quantities refer to distinct members. If a model predicts $c=0$ and $w>0$, union closure already rules it out.

**Proof.** Put $Z=X\cup B$. For each fixed $Z$, the residual patterns $X\cap(B\setminus K)$ are distinct, form a union-closed family, and are uniform conditional on $Z$. Indeed the bits outside $B$ are determined by $Z$, and those in $K$ by $s$. Reimer’s theorem bounds their conditional entropy in bits by twice their expected size. Now $H(X)=H(Z)+H(X\mid Z)$ and $Z$ has at most $c$ possible values. [Reimer, *An Average Set Size Theorem*](https://doi.org/10.1017/S0963548302005230)

For $K=\varnothing$ and $p_i=\Pr(i\in X)$ this gives
$$
\Pr(B\subseteq X)\ \ge\ 2^{-2\sum_{i\in B}p_i}.
$$
If all points of a nonempty member $B$ are below half, its joint occurrence probability strictly exceeds $2^{-|B|}$ and the product of its individual point probabilities. Equality in (1) is possible on the full cube. With $K=\{i\}$, $s=\varnothing$ and $i\in B$, the inequality becomes
$$
(m-d_i)\log_2[(m-d_i)/d_B]
\ \le\ 2\sum_{j\in B\setminus\{i\}} (d_j-d_{ij}).
$$
Here $d_B$ counts members containing the entire anchor. This tests proposed member and pair counts in any dimension.

**Attempt to reach one half.** We tested whether applying (1) to every member and every trace on up to three marked points suffices. On 18 points take all sets with sizes $0,8,13,15,16,17,18$. This family has 53,315 members, every point has degree 26,470, and its density is below $17/48$. It contains the top and all co-singletons. Two eight-sets meeting in seven points have a missing nine-element union. Nevertheless (1) passes for every anchor, all marked sets of size at most three, and every source trace. Four marked coordinates already detect a failure. One has $w=3524$, $c=23$ and total source overlap 12,565.

The computation compares $w^w$ to $c^w 2^{2L}$ for the integer total overlap $L$. At fixed $|K|$, symmetry reduces the tests to the size of $s$, the size of $B$, the size of $B\cap K$ and the size of $B\cap s$. The number of rows containing $u$ required and avoiding $v$ forbidden points is $\sum_{r}\binom{18-u-v}{r-u}$ over the stated ranks. The same obstruction works on arbitrarily large grounds by taking disjoint Cartesian powers. For each occupied trace, source and target counts multiply across factors and expected overlap adds. Each factor then sees at most three marked points. These examples isolate the information lost by this particular test. [Exact checker](check_conditioned_counts.py) · [Output](conditioned-counts.txt)
