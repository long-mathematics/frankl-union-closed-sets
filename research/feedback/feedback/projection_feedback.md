# Feedback through projections, density, and full faces

These deductions use the existing repository proofs and elementary counting. They do not change the existing certificate bundle or prove Frankl's conjecture.

## Exact transfer of cap and density bounds

Let $B(D)$ be any established upper bound on the cardinality of every union-closed family with nonempty union and maximum degree at most $D$. Suppose every strict counterexample on $d$ distinct nonzero columns has fewer than $\alpha 2^d$ members. The repository supplies $\alpha=17/48$. Put
$$
Q_d=\lceil\alpha2^d\rceil-1,\qquad A_d=\left\lfloor\frac{Q_d+1}{2}\right\rfloor.
$$
Every such family with degree cap $D$ satisfies
$$
|\mathcal F|\le C(d,D):=\min\{2^d,\ B(D),\ D+\max(D,A_d)\}.
$$
Use any available terms in this minimum. Through fourteen points also include $2D$.

The additional density term follows by padding a strict counterexample of size $M>2D$. Adjoin $M-2D-1$ missing rows in decreasing inclusion order. Closure is preserved, the resulting size is $2(M-D)-1$, and the maximum degree is at most $M-D-1$. There are enough missing rows because an omission section has size at most $2^{d-1}$, giving $M-D\le2^{d-1}$. The density ceiling gives $M-D\le A_d$. If $M\le2D$, the other branch applies. This is the padding argument in `density/one-third/README.md`, stated as a bound on a degree-capped family.

Now let a family on $n$ points have $m$ rows, degree cap $D$, and all co-singletons. Consider a projection deleting $k$ coordinates. Suppose its exact row count is $m-k-s$, and every retained point loses at least $k+u$ occurrences. Its degree cap is at most $D-k-u$ and its ground remains separated, because all retained co-singletons remain. If the retained union is nonempty and $D-k-u\ge1$, then
$$
\boxed{\quad s\ge m-k-C(n-k,D-k-u).\quad} \tag{1}
$$
The bound applies whether or not the projected family is a counterexample. A nonpositive projected cap is already impossible.

For the witness compression in `entropy/face-compression/compression.md`, one may take $u=0$ and $s\le K_I$, where $K_I$ counts residual rows containing all selected witnesses. Thus (1) gives an unconditional lower bound on that joint containment event. A better cap bound, a better density ceiling, or a smaller retained ground immediately strengthens the same witness moment constraints. Conversely, upper bounds on $K_I$ from the incidence structure can exclude an entire compression branch.

If $B(c)=2c+b(c)$ and $\sigma=m-2D$, the cap part of (1) becomes
$$
\boxed{\quad s-2u\ge\sigma+k-b(D-k-u).\quad} \tag{2}
$$
This is directly usable as a cut when the projection loss statistics are represented by variables. It retains the extra degree losses that a maximum-frequency-only analysis discards.

## The scalar sparse-entropy loop has a precise cancellation

Let $N=m-n-1$ be the number of rows outside the co-singleton shell, and put $a=D-n$. With the Chase–Lovett constant $\varphi=(1+\sqrt5)/2$, the elementary residual calculation gives
$$
\varphi(1-a/N)\log N\le\log m.
$$
Its leading large-size feasibility expression is
$$
P=\varphi a-(\varphi-1)N.
$$
Under the projection described above, $N'=N-s$. Using the transported degree cap $D'=D-k-u$ gives residual cap $a'=a-u$. The corresponding scalar expression satisfies
$$
\boxed{\quad P'-P=(\varphi-1)s-\varphi u.\quad} \tag{3}
$$
If only the shell redundancies are removed, $s=u=0$, this expression is exactly invariant. If only the conservative cap $D-k$ is retained, then $u=0$ and exceptional collisions worsen the leading scalar estimate. A smaller maximum frequency by itself therefore does not improve the asymptotic scalar sparsity constant through this operation. The finite estimate still improves when $s=0$, because its output bound decreases from $\log m$ to $\log(m-k)$ while $N$ and $a$ are unchanged.

A strict leading-order gain requires
$$
u>(1-1/\varphi)s=\frac{3-\sqrt5}{2}s.
$$
This gives a concrete target for a stronger projection model. It should keep a lower bound on the common incidence loss among the additional discarded rows. The threshold is approximately $0.381966$.

Combining (2) with this requirement is also informative. If $b$ is nondecreasing and $\delta=\sigma-b(D-k)>0$, a favorable projection must have
$$
s>(2+\sqrt5)(k+\delta).
$$
Thus the feedback sought here requires a substantial population of redundant rows with controlled incidences. The existing criteria that bound only a small exceptional population do not automatically supply it.

## A higher-dimensional face bootstrap

There is a direct cap feedback for full faces, without the co-singleton assumption. Suppose $\mathcal F$ has degree cap $D$ and contains the full top face
$$
\{U\setminus S:S\subseteq T\},\qquad |T|=b<|U|.
$$
Put $r_0=2^b-1$ and let
$$
R_T=m-|\pi_{U\setminus T}\mathcal F|
$$
count all collisions on deleting $T$. The top fiber has exactly $2^b$ members. It contributes $r_0$ collisions, and every retained point loses these $r_0$ occurrences. Hence the projected cap is at most $D-r_0\ge1$, and
$$
\boxed{\quad R_T\ge m-B(D-r_0).\quad} \tag{4}
$$
If $B(c)=2c+b(c)$ and $\sigma=m-2D$, this reads
$$
R_T\ge 2(2^b-1)+\sigma-b(D-2^b+1).
$$
Consequently the other fibers contribute at least
$$
2^b-1+\sigma-b(D-2^b+1)
$$
additional collisions. The same argument permits replacing $B$ by the cap and density combination $C$ on the projected ground, after identifying equal or vanishing columns if needed. For an upper bound based only on ambient dimension, use the ambient retained dimension in the density term. Identification can only increase density, so the ceiling remains valid.

For example, the established cap bound $B(c)\le2c$ for $c\le74$ shows that a hypothetical 153-member family of degree at most 75 containing a full top three-face has at least 17 collisions on deleting those three directions. The known face itself accounts for seven, leaving at least ten additional collisions. A top five-face would force at least 65 total collisions, including at least 34 outside that face.

This is a proved higher-dimensional extension of the cap feedback. Improved lower-cap bounds strengthen whole-face collision floors. Those floors constrain projected multiplicities in the recursive entropy calculation and can be included in a higher-order incidence model. A sharper entropy exclusion can then improve the cap bound used in (4).

## Scope of the proposed continuation

Equations (1), (2), and (4) are exact necessary conditions. Equation (3) identifies both the cancellation in a purely scalar iteration and the additional incidence statistic needed to overcome it. A full global theorem still needs a structural mechanism producing suitable projections or enough full faces. The repository's known face packing hypotheses and witness moment inequalities do not yet provide that mechanism universally.
