# Seven classes of points in the equality case

29 December 2026 · [Profile at thirty](thirty.md) · [Local checks](partners.py)

Assume the [surviving profile](thirty.md) of a smallest normalized strict counterexample with exactly three tight points and thirty unpaired incidences across those points. Keep the notation there. There are $2h+1=8N+19$ rows and $N$ full nonempty bases. Call their family $F$.

**Consequences.** At least seven exterior points have degree $h-1$. The full bases below the three $H_i$ form three nonempty, pairwise disjoint families. On a ground of at most 16 points the profile would yield a counterexample to the [unique-abundance assertion](README.md#a-reduction-to-unique-abundance) on at most 13 points with at most $N+3$ rows. The latter problem is not assumed solved here.

## 1. Four classes from the parity of a projection

For every $J\subseteq\{1,2,3\}$ of size congruent to $N$ modulo two, take

$$
Q_J=F\cup\{H_i:i\in J\}.
$$

These are families of nonempty sets. Each is union-closed. In the original trace description, an output at $H_i$ requires $S_i$ or $H_i$ as an input, since otherwise both inputs have a trace missing $i$. Each input allows the full trace, so a single-trace output is impossible.

Each $Q_J$ is even and smaller than $2h$. Minimality forces a strict majority, since otherwise adjoining the empty set gives a smaller strict failure. For a point $x$ write $a_i,s_i,c_i$ for its signs ($+1$ if present and $-1$ otherwise) at $A_i,S_i,H_i$, with sums $a,s,c$, and let $f$ be its signed sum over $F$. A winner has

$$
g=f+\sum_{i\in J}c_i\ge2,\qquad
O=8f+a+s+4c\le-2.
$$

Consequently

$$
18\le8g-O=-a-s+4\left(\sum_{i\in J}c_i-\sum_{i\notin J}c_i\right)\le18.
$$

Equality forces $O=-2$, $g=2$, and the following pattern. Define $X_J$ to be the entire set of winners. Each belongs to none of the $A_i,S_i$, and belongs to $H_i$ precisely for $i\in J$. Also $f=2-|J|$. The four $X_J$ are nonempty and mutually disjoint.

This calculation is an instance of a general comparison. Suppose an old family has $w_B$ rows above each nonempty projected base and a smaller replacement has $v_B$, with discarded bases counted by zero. For an exterior point of old nonempty signed degree $-2s_x$ and replacement signed degree $g_x$, let $P_x$ denote its containing bases. For any $r>0$ set $b_B=rv_B-w_B$. Then

$$
r g_x+2s_x=\sum_B|b_B|-
2\sum_{B\in P_x\triangle\{B:b_B>0\}}|b_B|.
$$

This is the signed sum of the changes, separating agreements from disagreements. Thus when an even replacement forces an exterior winner with $s_x\ge1$, total absolute change $2r+2$ forces a specific pattern on every changed base. This extends the [one-direction identity](rounding.md) to arbitrary multiplicities.

## 2. Full bases below the outputs

If a full base $B$ lies below $H_i$, then $B\cup S_i=H_i$. Indeed the preceding [full partner proof](thirty.md#2-constraints-on-the-survivor) gives a full $C$ with $C\cup S_i=H_i$. If $B\cup S_i$ were full, joining it with $C$ would make $H_i$ full. The only possible defective output is $H_i$ by its required traces (all four traces containing $i$ are generated).

Thus every such $B$ contains $H_i\setminus S_i$, including every point of each $X_J$ with $i\in J$. For any $i\ne j$ choose an allowed $J$ containing $i$ and missing $j$. Then $B$ is not contained in $H_j$. This proves disjointness. In fact, each family of full bases below $H_i$ is closed under unions and has a largest member, since a full input joined with another full input gives a full output. Its intersection contains at least two distinct points, from the two allowed classes containing $i$.

## 3. Three more classes

Use the last [two-mark replacement](thirty.md#2-constraints-on-the-survivor) for each $i$. It keeps full cubes on two marks $u,v$ over $F$, bare rows at the three $A$ bases, and just $S_i$ carrying $u$ among the singleton bases. It uses the traces containing $u$ over $H_i$ and those containing $v$ over the other $H$ bases. The fresh points balance, and the nonempty row count is $4N+10$.

Write $Y_i$ for the exterior winners. The same calculation with $r=2$ gives $g_i=4f+a+s_i+2c=2$ and $O=-2$. Each winner belongs to all $A$ bases and to $S_i$ alone among the three $S$ bases. This gives three more disjoint nonempty classes of degree $h-1$, disjoint also from all $X_J$. On the other two replacements a member of $Y_i$ has margin zero. A member of any $X_J$ has margin $-2$ on all three replacements by substitution.

Call the exterior points outside these seven classes the remaining points. At least two remain, since only they can distinguish the three $A$ bases. If all seven tests have at least two strict winners, the ground therefore has at least $3+14+2=19$ points. Every winner in these seven tests has margin two on more than two rows, so a unique winner necessarily misses a row.

When $N$ is odd, at least three points remain. In fact $F\cup\{A_l\}$ is union-closed for any $l$, since joining a bare $A_l$ with a full base gives a full base. An exterior winner has $f+a_l\ge2$. Since $8f+a+s+4c\le-2$ and $a+s+4c\ge-18$, odd $f$ is at most one. The winner must lie in $A_l$ and have $f=1$. This excludes all $X$ points, which miss $A_l$, and all $Y$ points, for which $c_i=1$ by $S_i\subseteq H_i$, so $c\ge-1$ and $4f+3+1+2c=2$ force odd $f=-1$. Thus each $A$ contains a remaining point. If only two remain, the three distinct nonempty subsets would include the pair itself, making one $A$ contain every $S_i$, impossible by the trace at that $A$.

## 4. Excluding the smallest allocation of remaining points

Suppose there are only two remaining points and each $Y_i$ is a singleton $\{y_i\}$. The $X_J$ may have arbitrary multiplicity. Write $Y=\{y_1,y_2,y_3\}$ and let $z,w$ be the two remaining points.

Each $A$ base is $Y$ plus a subset of $\{z,w\}$. No such base can contain both, since it would contain $S_i$ and joining with its marked row would produce a forbidden trace. Hence the three $A$ bases are $Y,Y+z,Y+w$. For the same reason $S_i=\{y_i,z,w\}$. In particular both remaining points are in all $H_i$.

The base $D_{ij}=S_i\cup S_j=\{z,w,y_i,y_j\}$ for $i\ne j$ is full. An output at $H_l$ is impossible by the off-diagonal noninclusions $S_t\not\subseteq H_l$ for $t\ne l$. The other defective outputs cannot carry the pair trace. No full base lies strictly below $D_{ij}$, since every proper subset misses a point and hence is contained in $Y+z,Y+w,S_i$ or $S_j$. A full base cannot lie below a single-trace base, as joining with that base would produce multiple traces.

Put $U=Y\cup\{z,w\}$. This is a full base as the union of two $D$ bases. The bases inside $U$ are now determined. A proper subset not equal to a $D$ base is contained in some $A$ or $S$ base, so cannot be full. No $H_i$ is contained in $U$, since it contains points in two $X$ classes.

Replace the trace masks on three marks as in the following table. A mask $m$ represents the traces $t\in\{0,\ldots,7\}$ with bit $t$ set in $m$. Keep all other full cubes.

| Bases in order | Old masks | New masks |
| --- | --- | --- |
| $Y,Y+z,Y+w$ | 1, 1, 1 | 3, 3, 3 |
| $S_1,S_2,S_3$ | 2, 4, 16 | 80, 130, 68 |
| $H_1,H_2,H_3$ | 170, 204, 240 | 240, 170, 204 |
| $D_{12},D_{13},D_{23},U$ | 255, 255, 255, 255 | 243, 85, 207, 255 |

For outputs inside $U$, the [checker](partners.py) checks every union using the displayed bases themselves. For an output $H_i$ the inputs are restricted to $S_i$, $H_i$ and unchanged full bases, since no $A$ lies below $H_i$ and the other $S,H$ are excluded by the off-diagonal restrictions. At least one input must be $S_i$ or $H_i$. Both new masks there require the same mark, and the new mask at $H_i$ allows every trace containing that mark. All other outputs are full.

The table reduces the number of rows from 50 to 48 in the indicated fibres. The signed sums on the three marks become $-2,0,0$ on nonempty rows. The exterior signs on nonempty rows change by $+2$ on every $X$ point, by $-2,+2,-2$ on $y_1,y_2,y_3$, and by $-6$ on each of $z,w$. Indeed only the three $A$, three $S$ and three $D$ sizes change, by $+1,+1,+1$ in each of the first two groups and $-2,-4,-2$ in the last. Each exterior sign started at most $-2$. Adjoining the empty row therefore yields a smaller strict failure, a contradiction.

## 5. Consequences for small grounds

If every $Q_J$ has two or more winners, the four $X$ classes use at least eight exterior points. Together with the three tight points, the three nonempty $Y$ classes and at least two remaining points this requires at least 16 points. Equality would force exactly the allocation excluded in Section 4. Hence on at most 16 points there is a $Q_J$ with a single strict winner. Its ground has at most 13 points and it has at most $N+3$ rows. Its unique winner misses some row since its margin is two and $N>2$.

More generally on at most 18 points Section 3 gives an exceptional family of size at most $4N+10$. These are reductions to unique abundance, not contradictions to minimality for Frankl. They do not eliminate equality at thirty.

Run `python3 -IBS partners.py` for the local calculations. The script checks the sign implications for both parities and the finite replacement table. The proof of the structural reduction is analytic. Independent review is pending.
