# Pairs with a single exterior point

These counting lemmas are used in the fifteen-column calculation. The earlier 181-set computation is superseded by the [203-set proof](../README.md).

## 1. Setting

Use the ordinary rows $R$ and input weights of [the principal-ideal argument](../../finite179/notes/README.md), with weight $c$ on the empty set. Let $w_B$ count weighted ordered input pairs producing the nonempty output $B$. For an upper ordinary row $U$ of rank $u\ge b=n-6$, put $s=n-u\ge2$, $T=T_U$ and $\delta=\delta_U$ as in that argument. Thus $T$ counts ordinary inputs contained in $U$ and $\delta$ sums ordinary degree deficits at points outside $U$. For each $i\notin U$ write $g_i$ for the number of ordinary inputs with exterior exactly $\{i\}$, and $g=\sum_i g_i$. In this note the subscript $i$ denotes a point. The earlier gap count of size one is $g$.

## 2. The first exterior layer

The total output mass with one exterior point is exactly
$$
 W_1(U)=\sum_{|B\setminus U|=1}w_B=2(T+c)g+\sum_i g_i^2.
$$
To see this, the nonempty exteriors at the two inputs can only be the same singleton. Counting omissions outside $U$ gives
$$
 (s-1)g\le s(Q-T)+\delta,\qquad
 T+g_i\le Q+\delta/(s-1).
$$
The second follows by summing the omissions over the other $s-1$ points. Consequently
$$
 W_1\le(Q+T+2c)g+\delta g/(s-1).
$$
Insert $T\le Q+\delta/s-(s-1)g/s$, use $g\le L$ on the error term and $g^2\ge2vg-v^2$. For $v=0,15,\ldots,75$ this gives the constraints called `w1`,
$$
 s(s-1)W_1\le 2s(s-1)(Q+c)g-(s-1)^2(2vg-v^2)+(2s-1)L\delta.
$$

There is a joint bound on $W_1$ and the mass $T^2+2cT$ in the ideal. For $K=15$,
$$
 (s-1)(T-K)g\le s(Q-T)(T-K)+\delta(T-K)_++s(Q-1)(K-T)_+ .
$$
For $T\ge K$ multiply the first omission inequality by $T-K$. For $T<K$ the left side is nonpositive and the right side is $s(T-1)(K-T)\ge0$. Insert this into the earlier estimate for $W_1$ and use $g+(T-K)_+\le L$ to get `joint`,
$$
 (s-1)W_1+sT^2\le(s-1)(Q+K+2c)g+s(Q+K)T-sQK+L\delta+s(Q-1)(K-T)_+.
$$
Use the same rank sums of $T^2$ in this inequality and in (2) of [the earlier note](../../finite179/notes/README.md). All other terms are first moments in the ordinary rank counts or pair counts, apart from the deficit handled below.

## 3. Allocating the output mass

Only the small-star cases use this refinement. Marks have rank at least $n-3$. For each rank $7\le a\le n-2$ partition every output fractionally among three groups. Let $H$ bound the number of upper rows in the current interval. Set $f=1$ when $a\ge b$ and the rank is guaranteed mark-free by $a<n-3$ or an antichain column order, and $f=0$ otherwise. In the first case set aside each output's diagonal incidence $U=B$ and add its mass directly to the ideal sum. For the remaining incidences take the fractions
$$
 \frac{\#\{U: B\subseteq U\}-f}{\max(1,H-f)},\qquad
 \frac{\#\{U:|B\setminus U|=1\}}{\max(1,H-f)}
$$
and the unused fraction. The counts are over upper ordinary rows. The first two events are disjoint, so the fractions are feasible. Both the population and the mass use the same fractions. Their populations are computed from ordinary pairs and, at possible marked ranks, also the mixed pairs of an ordinary upper row with a mark. Multiply each of the first two group masses by its denominator to recover contributions to the respective sums. Drop ranks $n-1,n$ on the left. Below rank seven use $w_B\ge1+2c$ on ordinary outputs. These lower estimates are bounded above by the corresponding sums of $T^2+2cT$ and $W_1$.

In each group of upper rank, split off the ordinary outputs with $T_B<K$. For this part let $p,v,z$ count fractional population, mass and sum of $K-T_B$. Then
$$
 (2K-1+2c)p-2z\le v\le(K(K-1)+1+2c)p-Kz,\qquad 0\le z\le(K-1)p.
$$
The lower bound counts the pairs with $B$ itself as at least one input. The upper bound is the earlier chord estimate after removing the proper submembers. Summing $z$ over the groups gives the required deficit at each upper rank. The same convex entropy argument applies to the refined groups. The mass variables `um` and population variables `up` are bounded in aggregate by $4m^2$ and $4m$, respectively, since the two selected groups combined, the small parts and residual copies each count at most one family of mass or population. The two sets of `tsq` variables total at most $2m^3$, and `rem` totals at most $m^2$.
