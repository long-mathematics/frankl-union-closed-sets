# Directional edges from a sequence of capped-degree bounds

Let $D\ge1$ be an integer. Suppose that every union-closed family with
nonempty union and maximum degree at most $c<D$ has at most $2c+b(c)$
members, where $b(c)$ is nondecreasing. Fix an integer
$s\ge1$ with $s>\max_{1\le c<D}b(c)$. Suppose a family of size $m=2D+s$ has all
degrees at most $D$. Among all such families choose one with the fewest
distinct nonzero incidence columns, then apply the stable column compression.
It contains the empty set after replacing a minimal member if necessary.

For every direction $i$ this normalized family has at least
$$
r_i\ge s-b(D-2)+4
$$
edges in the full family and at least
$$
e_i\ge s-b(D-2)+1
$$
edges with both endpoints outside the empty set, the top and all maximal
omissions. These formulas use $D\ge3$. For the smaller values the same
proof works by retaining $b(D-d)$ without bounding its argument by $D-2$.

## Proof

Write $f_z$ for the full degree and $\delta_z=D-f_z\ge0$. Fix $i$ and
write $P$ for the lower endpoints of all $r$ edges in direction $i$.
Let $j_z$ count members of $P$ containing $z$ and put
$d=\min_{z\ne i}(\delta_z+j_z)$.

First $r\ge1$. Otherwise deleting $i$ preserves all rows and the cap $D$,
contradicting the choice of the number of distinct columns. The projected
top remains nonempty. Joining any edge to the maximal omission $M_i$
shows that $M_i\in P$.

If $j_z=0$, every row containing $z$ also contains $i$ and the $r$ upper
endpoints all omit $z$. Hence $\delta_z\ge\delta_i+r$. In particular
$d\ge1$. The projection has $m-r$ distinct rows and maximum degree
$D-d$. This cap is strictly smaller than $D$ and is at least one since
the projected top is nonempty. The inductive bound therefore gives
$$
r\ge 2d+s-b(D-d)\ge2d+1. \tag{1}
$$

Suppose a minimizer $z$ has $j_z=1$. Its only lower endpoint containing
$z$ is $M_i$. Let $\mathcal D$ consist of rows containing $z$ properly
contained in $M_i$. Since the $r-1$ other upper endpoints contain $i$
and omit $z$,
$$
|\mathcal D|\ge r-2+\delta_i-\delta_z.
$$
For every $A\in\mathcal D$ and $B\in P$, joining $A$ to both endpoints
above $B$ gives another lower endpoint containing $z$, so $A\cup B=M_i$.
Consequently any $y\ne i$ with $\delta_y+j_y<r$ belongs to every
$A\in\mathcal D$. Indeed the zero case shows $y\in M_i$, and the strict
inequality implies $j_y<r$, giving a $B$ that omits $y$.

If $|\mathcal D|\ge h=r-2d$, delete the first $h$ members of $\mathcal D$
in increasing size from the projected family. This preserves union closure.
No member of $\mathcal D$ has a lift containing $i$, since such a lift
would give a second lower endpoint containing $z$. No proper projected
subset of it has such a lift either, by union with that member. Thus in a
representation as a union of proper projected subsets, one subset contains
$z$ and was already deleted. The nonempty top survives since every deleted
row is a proper subset of $M_i$.

The new maximum degree is at most $c=D-r+d$. A point with
$\delta_y+j_y<r$ loses $h$ occurrences and ends at degree at most
$D-d-h=c$. Other points already have degree at most $D-r\le c$.
The new size is $m-r-h=2c+s$. If $c\le0$ this contradicts the surviving
nonempty top. If $c\ge1$, then $c<D$ by (1), so the earlier cap bound
and $s>b(c)$ give a contradiction. Therefore
$|\mathcal D|\le r-2d-1$ and
$\delta_z\ge\delta_i+2d-1$.
For a minimizer with $j_z=1$, $\delta_z=d-1$, which is impossible.
Every minimizer has $j_z\ge2$, hence $d\ge2$.

Choose a minimizer $z$ maximal in the column order among minimizers.
Every column dominating $z$ other than $i$ is also a minimizer, so it
must equal $z$. There are $r-j_z$ edges whose lower endpoints omit $z$.
Neither endpoint can be the top or $M_i$. No lower endpoint is another
maximal omission, since its upper neighbor would be a strictly larger
row avoiding the same point. An upper endpoint $M_k$ missing $z$ implies
$k$ dominates $z$ and $k\ne i$, hence $k=z$, which costs at most one edge.
No edge meets the empty set because a singleton would give an abundant
point. Thus at least
$$
e_i\ge r-j_z-1\ge r-d-1\ge d+s-b(D-d)-1
$$
edges are residual. Use $d\ge2$ and monotonicity of $b$ to obtain the
claimed formulas for $r_i$ and $e_i$.

## Residual degree cap and applicability

Put $k=D-n$. A maximal column occurs in $n$ marked members and so has
residual degree at most $k$. A leaf below its center has at least $r_i$
full-family lower endpoints containing the center and omitting the leaf.
Its full degree is at most $D-r_i$. Exactly $n-1$ marked rows contain it,
so its residual degree is at most
$$
 k-(r_i-1)\le k-[s-b(D-2)+3].
$$

The lemma is an induction on the degree cap. It does not assume Frankl's
conjecture for arbitrary smaller projections. The required lower-cap
bound is applied only after its cap has been proved strictly below $D$.
For example, $b(c)=0$ for $c\le74$ together with $D=75,m=153$ gives
$r_i\ge7$, $e_i\ge4$ and a leaf residual cap of $75-n-6$.
