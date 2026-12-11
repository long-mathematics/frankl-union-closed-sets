# A triangle inequality for regular linear generators

Continue with the notation and incidence scores of [the nine-element proof](nine.md), with $k$ in place of nine. The fiber identities in Sections 1–3 there hold without change for every $k$. The following correction depends on three generators at a time.

**Theorem.** If distinct $k$-element generators have pairwise intersections of size at most one and each point occurs in $d$ generators, the mean frequency among distinct unions is at least $0.500835$ in the following ranges.

| $k$ | $d$ |
| --- | --- |
| 10 | 12 through 27 |
| 11 | 12 through 17 |

## The triangle count

At a full incidence $(B,e)$ with $b=0$ let $H$ consist of the removable points in $e$ having coverage exactly two at $B$, and let $h=|H|$. For $v\in H$, at most $w_v-1$ other points $u\in H$ can be removed together with $v$. Indeed each such pair belongs to $\mathcal D$, and $\{v\}$ already accounts for one of the $w_v$ omissions. Thus at least $(h-w_v)_+$ ordered pairs starting at $v$ have an inadmissible joint deletion.

Write $N_2$ for the number of full incidences $(A,g)$ at which $g$ has exactly two leaves. We have
\[
 \sum_{B,e:\,b=0}\sum_{v\in H}(h-w_v)_+ \le 2(d-1)N_2. \tag{1}
\]

To prove this, take such an inadmissible ordered pair $(v,u)$ on $e$. There is a point $x\in B\setminus\{v,u\}$ losing all its supports upon their joint removal. Since each deletion alone succeeds, $x$ must have a support $f$ through $v$ avoiding $u$ and a support $g$ through $u$ avoiding $v$. These are the only two supports of $x$ by linearity. In particular $x\notin e$, and the three generators $e,f,g$ meet pairwise at $v,u,x$, respectively for the pairs $(e,f),(e,g),(f,g)$. They are determined by $v,u,e$ at $B$ because $v$ and $u$ each have coverage two. All three are leafless at $B$ by removability of $v,u$.

At $A=B\setminus\{v\}$, exactly $e,f$ cease to be full. The generator $g$ remains full, with exactly two leaves $u,x$. Indeed $e,f$ intersect $g$ only at those two points. This gives a map to incidences counted by $N_2$. Fix one of its values $(A,g)$. Choose a designated leaf of $g$, for example the least in a fixed order. In any preimage this leaf is in one of $e,f$ and that generator lacks exactly $v$ at $A$. There are at most $d-1$ choices for such a generator through the designated leaf other than $g$, each determining $v$ and hence $B$. There are then at most two choices for $u$ among the two leaves, and $e$ is the unique possible generator containing $v,u$. This proves (1).

## Certificate

Use the scores of the nine-element proof at scale $10^6$. The last coefficient $X$ in each tuple of [verify_triangle.py](verify_triangle.py) is nonnegative. The preceding entries are $G,A_1,B_1$ and successive blocks $(A_t,B_t,C_t,D_t,E_t,F_t)$ from $t=2$ onward. Use the last block for all larger $t$ as well.

The ordinary point sums are at most $d(10^6\mathbf1_{v\in A}-500835)$. For each fiber, add
\[
 X\left(\mathbf1_{b=0}\sum_{v\in H}(h-w_v)_+-2(d-1)\mathbf1_{b=2}\right)
\]
to its ordinary total, taking the sum as zero for $b>0$. The correction summed over all fibers is nonpositive by (1). The checker verifies every corrected total is nonnegative. Consequently the ordinary total is nonnegative, and the point bound proves the claim.

For the fiber check at $b=0$, split the $r$ available nonleaves into $h$ points of coverage two and $r-h$ of coverage at least three, for each $0\le h\le r$. At the former points the corrected score is piecewise affine in $w_v$, so one must additionally test $w_v=h$ if feasible. At all other points the score is affine. The independent minima again give a valid lower bound. No search algorithm or floating-point estimates are needed to check these integers.

## Sharpness and a bound for arbitrary overlaps

The factor $2(d-1)$ in (1) is best possible if generator size is unrestricted. Take all two-element subsets of $d+1$ points, with $d$ at least two. The unions have size zero or at least two. Two-point rows give $N_2=\binom{d+1}{2}$, and each three-point row contributes six to the left-hand side. All other rows contribute zero. This gives equality.

For a general finite family of distinct nonempty generators, write $\Delta$ for the maximum point degree and $\ell$ for the maximum size of an intersection of two distinct generators, taking $\ell=0$ if there is only one. Fix $r\ge 2$. Over all rows $B$ and full generators $e$ count ordered pairs $(v,u)$ of distinct points on $e$ such that both are individually removable, their simultaneous deletion is impossible, $t_B(v)\le r$, and $t_B(u)=2$. Write $b_A(g)$ for the number of leaves on a full generator $g$ at $A$. Then the count is at most
\[
  (\Delta-1)\sum_{(A,g):\,g\subseteq A,\ 2\le b_A(g)\le r\ell} b_A(g).
\]

Indeed, choose a point $x$ losing support under joint deletion. A support of $x$ surviving deletion of $v$ must contain $u$, so it is the unique other full generator $g$ through $u$ besides $e$. At $B$ it has no leaves because $u$ is removable and has coverage two. At $A=B\setminus\{v\}$, both $u$ and $x$ become leaves of $g$. Every new leaf of $g$ lies on some generator that lost fullness, hence in one of at most $r$ intersections with $g$, each of size at most $\ell$. To reconstruct a preimage choose a fixed leaf of $g$ at $A$. One of at most $\Delta-1$ other generators there contained that leaf and lacked only $v$ at $A$, determining $v$ and $B$. Choose $u$ among the leaves. Its only full generator at $B$ besides $g$ then gives $e$. This proves the displayed inequality. It does not by itself imply the half-frequency theorem for arbitrary overlaps.
