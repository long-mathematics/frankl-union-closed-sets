# How strong is the three-coordinate transfer question?

Research note for independent review · 11 December 2026 · [Ongoing research](../../ongoing.md)

The [original target A](README.md#1-collective-deletion-and-its-dual-obstruction) is **equivalent to Frankl's conjecture**. This corrects our earlier assessment. Even specifying exactly three maximum-degree points, the tightest possible odd size and no small nonempty members does not by itself give an easier problem. The distinction that matters for our approach is whether the family is minimal. We give a test that uses this distinction below. The conjecture remains open.

## A product test

If a counterexample exists, adjoin the empty member if necessary. Let its size be $M$ and its maximum degree $d<M/2$. Take the direct product of three disjoint copies, meaning all unions formed by choosing one member per copy. Mark one maximum-degree point per copy. The marks have degree $dM^2$ among $M^3$ members, and no point has higher degree. Every union-irreducible member lies in one copy, since a member using two or more copies splits as a union of proper members. This refutes target A conditional on any counterexample. Conversely Frankl implies A, since none of the marks can be abundant.

## Exactly the desired number of tight points

Fix any positive integer $k$. If Frankl fails, there exist counterexamples with all of the following properties simultaneously.

* The family has $m=2D+1$ members including the empty set, exactly $k$ points of degree $D$, and all other degrees at most $D-cm$.
* Each nonempty union-irreducible member meets those $k$ points in at most one point.
* All co-singletons occur, so the columns are distinct and incomparable.
* Every nonempty member has size at least $cm$.

Here $c>0$ can depend on the starting counterexample and $k$. The sizes $m$ are unbounded. In particular the minimum nonempty size can exceed any prescribed sublinear function of $m$. This is a conditional construction, with no claim of such a family existing.

### Step 1. Add the tight points

Suppose $\mathcal B$ is a union-closed family of $b$ **nonempty** sets in which every degree is strictly below $b/2$. On $k$ fresh points $T$ put
$$
\mathcal L=\{\varnothing\}\ \cup\
\{B\cup A:B\in\mathcal B,\ A\subseteq T\}.
$$
This is union-closed. It has $2^k b+1$ members and each new point has degree $D=2^{k-1}b$. Old degrees are multiplied by $2^k$. A member containing at least two marks can be obtained as the union of two rows with the same exterior and different single marks removed. All old co-singletons, if present, lift to co-singletons by adding $T$. The old top gives all new co-singletons. The minimum nonempty size is unchanged.

For this step alone a starting family $\mathcal B$ is easy to obtain. Square the family in the product test and discard its empty member. The degree gap satisfies $M^2-1-2dM\ge M-1>0$. So the three-point question remains equivalent even with $k=3$, exactly three tight columns and $m=2D+1$.

### Step 2. A sparse starting family with large members

To obtain all the asserted properties, start again from the $M$-member example with empty set on $n$ points. Put $\delta=1/2-d/M>0$. Take an even number $r$ of independent copies, with $N=M^r$ product rows. Keep just the rows using at least $r/2$ nonempty factors. They are union-closed, since union cannot deactivate a factor. They number $(1-o(1))N$ by Chebyshev's inequality for a binomial variable with parameters $r,1-1/M$, where $M>2$. Every remaining point has degree at most $(1/2-\delta)N$ and every remaining set has at least $r/2$ points.

Replace each of the $rn$ points by a disjoint block of
$$
l=\left\lfloor\frac{\delta N}{4rn}\right\rfloor
$$
points occurring together. For large $r$ this is at least two. On the new ground of $s=rnl$ points add all $s$ co-singletons. None was already present, and any union involving a co-singleton is that co-singleton or the top. Thus the resulting family $\mathcal B$ of nonempty sets has
$$
b=(1-o(1))N+s,\qquad
\max_i d_i(\mathcal B)\le(1/2-\delta)N+s-1,\qquad
\min_{B\in\mathcal B}|B|\ge s/(2n).
$$
Since $s/N\to\delta/4$, the degree gap $b/2-\max_i d_i(\mathcal B)$ is at least $(7\delta/8-o(1))N$. Both the minimum size and the gap grow at least linearly in $b$. Applying Step 1 proves the assertion for fixed $k$.

The large members here need no assumption on the minimum size of the original example. Such a construction does **not** transfer minimality. Deleting the new coordinates and identifying repeated rows gives $\mathcal B\cup\{\varnothing\}$, already a smaller counterexample.

## A test that uses minimality

Consider a [minimum counterexample](../../../entropy/finite/fourteen/context/frankl_restrictions.md#a-smallest-counterexample) of size $m=2D+1$ with empty set. Choose a nonempty set $T$ of $k$ tight points, meaning degree $D$, and suppose no nonempty member is supported entirely on $T$. This last condition is automatic for one or two points. It also holds if every union-irreducible member meets $T$ at most once, since a member supported there would require a singleton generator. In particular it holds for the [exactly three tight points case](../projection/README.md#exactly-three-tight-columns-of-a-minimum).

Erase $T$ and collapse repeats to obtain $Q$ of size $q$. We have $q<m$ by the directional-edge property of a minimum. Alternatively, if no rows merged then all retained degrees would still be below half, contradicting minimality of the ground. The exterior union is nonempty. For each nonempty base $B\in Q$ let $L_B$ consist of its actual traces on $T$ and count the missing traces by
$$
w_B=2^k-|L_B|,\qquad
W=\sum_{B\ne\varnothing} w_B=2^k(q-1)+1-m.
$$
By tightness, exactly $W/2$ of these missing pairs $(B,A)$ have $i\in A$ for each $i\in T$. In particular $W$ is even.

For a retained point $x$ write $s_x=D-d_x$ for its slack, $e_x=2d_x(Q)-q$ for its projected excess and $W_x=\sum_{B\ni x}w_B$. Counting its occurrences first in the complete fibres and then removing missing traces gives
$$
\boxed{2W_x-W=2^k(1+e_x)+2s_x.}
$$
In fact $d_x=2^k d_x(Q)-W_x$. By minimality some $x$ has $e_x\ge0$. Thus in a minimum with exactly three tight points, taking all three gives **at least 10 missing traces at nonempty bases**, or **at least 18 if $q$ is odd**, since $s_x\ge1$. The construction in Step 1 has zero.

There is a stronger simultaneous constraint. For two distinct abundant points $x,y$ of $Q$, put $W_{xy}=\sum_{B\supseteq\{x,y\}}w_B$. Inclusion-exclusion gives
$$
W_{xy}\ge W_x+W_y-W
=2^{k-1}(2+e_x+e_y)+s_x+s_y .
$$

## A gap for the exact-three case

**Update.** The [replacement proof](replacements.md) uses this gap as its starting point and raises the lower bound to 32 when exactly three points are tight.

**Claim.** With exactly three tight points and all three erased, $W\ge18$. In particular $m\le8(q-1)-17$. The same proof gives $W\ge 2^{k+1}+2$ when all $k$ tight points are erased and every union-irreducible member meets them at most once. For three points this last hypothesis follows by deleting two irreducibles in the original family, as in the [trace-product argument](../projection/README.md#exactly-three-tight-columns-of-a-minimum).

For each base let $U_B=\bigcup L_B$. Then $U_B\subseteq U_C$ when $B\subseteq C$, by taking unions. Moreover $L_B$ is upward closed inside $2^{U_B}$. For any $i\in U_B$, some generating member supporting $i$ lies inside a row over $B$ and meets $T$ only at $i$. Adjoining it to any row over $B$ adds precisely that mark.

At least one nonempty base must have $U_B\ne T$. Otherwise, for any $i\in T$, every nonempty row omitting $i$ can be paired with that row plus $i$. None is supported entirely on $T$. There are exactly $D$ such lower rows and $D$ upper rows, so the pairing is exhaustive. Projecting out just $i$ leaves $D+1$ members, every retained degree at most $D/2$, and nonempty union. This contradicts minimality.

By monotonicity, choose a minimal nonempty base $B$ where some mark is unavailable. It is minimal among **all** nonempty members of $Q$ and $w_B\ge2^{k-1}$. If any point of $Q$ has positive excess $e_x\ge1$, the boxed identity and $W_x\le W$ give the claim immediately since $s_x\ge1$.

Otherwise all abundant points of $Q$ have exact half frequency. Delete $B$ from $Q$, preserving union closure. The remaining union is nonempty, since $B$ misses a mark that is available at the top base. By minimality, some $x$ is abundant after this deletion. As $q$ is even and all degrees were at most $q/2$, necessarily $e_x=0$ and $x\notin B$. Therefore
$$
2^k+2\le 2W_x-W\le W-2w_B\le W-2^k,
$$
as required.

This also gives a bound for a **subset** $T$ of the tight points when every irreducible meets $T$ at most once. The remaining points can have slack zero, so the same proof gives $W\ge 2^{k+1}$. Thus the test can be used for any independent set in the graph on tight points that joins two points when they occur in a common irreducible.

Suppose all tight points are erased and the projected maximum is exactly half. Then **every** minimal nonempty base missing at least $j$ marks gives $W\ge 2^k+2+2(2^k-2^{k-j})$. If $k=3$ and $W=18$ in this case, each such base must have exactly four traces, the full cube on its two available marks. The projected witness avoiding it has original slack one, and every other defective nonempty base contains that witness.

The remaining question is whether the balance of the missing traces, together with minimality in the other projections, forces a contradiction for arbitrary $W$. The proof above supplies a lower bound only. It does not eliminate the exact-three branch or cases with more tight points.

[Finite checks](check_tight.py) · [Output](tight_checks.txt). These check the counting and trace identities on small families. The conditional reduction, its asymptotics and the minimality argument remain mathematical proofs for independent review. This note was prepared with AI assistance.
