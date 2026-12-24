# Free sets in the remaining fifteen-point interval

Computer-assisted research draft for independent review, 23 December 2026.

If there is a strict counterexample on at most fifteen points, take a size minimum within this class and normalize. The [601 bound](../README.md) and [restricted ceiling](../../finite551/residual/README.md) give exactly fifteen distinct nonzero columns and odd size $601\le m\le929$. A set is free if it contains no nonempty member.

**In this minimum there is a free eight, every thirteen points contain a free seven, and every twelve points contain a free six.** Equivalently, a hitting set for the nonempty members can be chosen with seven points, with eight points including any prescribed pair, or with nine points including any prescribed triple. This restricts the entire interval without further subdivision. It does not exclude every family in the interval.

## General counts

Use the [deletion and extension proof](../count.md) for a strict counterexample containing the empty set. Start with $n$ points and assume there is no free $k$-set among them. Adjoin the whole $n$-set if absent. The initial hitting number is at least $n-k+1$. At each deletion lower this requirement by one. On all sets of size at least eight use only the unconditional free-size lower bound five. The corresponding minimum union sizes for hitting numbers seven and eight are at least twelve and thirteen. No deduction in the table uses another entry of the table.

Use the same integer inequalities and prices. In the two incidence calculations multiply the objective term at each rank by that rank. The [checker](check.py) proves the following integer lower bounds, with the full cost of a possible added row removed in the final column.

| $n$ | $k$ | Quantity inside the $n$-set | After adjoining | Before adjoining |
|---:|---:|---|---:|---:|
| 12 | 6 | incidences | 6,300 | 6,288 |
| 13 | 7 | nonempty members | 546 | 545 |
| 14 | 7 | incidences | 12,125 | 12,111 |
| 15 | 8 | nonempty members | 957 | 956 |

For the restricted minimum there are at most 928 nonempty members and at most 464 incidences per point. This gives the free eight and the free six on every twelve points. More generally, the incidence rows imply a free six on every twelve points through size 1,048 and a free seven on every fourteen points through size 1,732, by strict failure. The last row alone gives a free eight on every fifteen points through size 956 when the empty set is present.

## A free seven avoiding any pair

Here use the restricted minimum, including the [inherited bounds](../../finite551/predecessors/README.md) of at most three triples, at most 68 four-sets and at least twelve coatoms (members of size fourteen). Suppose $V$ is a thirteen-set with no free seven. For each nonempty member $A$ define its score
$$
 s(A)=100|A\cap V|-487.
$$
By strict failure the total score is at most
$$
 (650-487)(m-1)\le151264.
$$

**Inside.** In the thirteen-point calculation above include the bounds of three triples and 68 four-sets at every node. These hold for all restrictions by inheritance and adjoining a thirteen-set cannot change either rank. Use the objective $\sum_{j=3}^{13}(100j-487)\binom{13}j P_{(13)}(0,j,0)$. The [inside multipliers](inside.json) give a lower bound strictly above 152500. Subtract at most $1300-487=813$ for the artificial row. The inside members alone contribute more than 151687.

**Outside.** There are $N\le929-1-545=383$ members meeting the exterior pair, including the top. Let $z_i$ be the fraction of these members meeting $V$ in $i$ points. Then $\sum_{i=1}^{13}z_i=1$ since no singleton or pair is present. At least ten coatoms omit a point in $V$. Thus $383z_{12}\ge10$ and $383z_{13}\ge1$.

Take any outside member with trace $A$ on $V$, $|A|=a<13$. Fix its nonempty exterior trace. Consider the extension sets $X\subseteq V\setminus A$ such that the same exterior trace with $A\cup X$ is present. They form a union-closed family and include every projection off $A$ of a member contained in $V$, by union with the chosen outside member. Their hitting number is therefore at least $l=7-a+f_a$, where $f_a$ is the guaranteed free size in the counting proof. Indeed a hitting set for these extensions supplemented by $a-f_a$ points in $A$ hits every nonempty member contained in $V$.

Put $r=13-a$ and use $l>0$. Suppose each $u$-subset of the remaining $r$ points contains at least $D$ extensions of size at least $v$. Counting over all starting members and all such subsets gives
$$
 D\binom ru z_a\le\sum_{i=v}^u \binom{r-i}{u-i}\binom{a+i}i z_{a+i}.
$$
Each final member allows at most $\binom{a+i}i$ starting traces of size $a$ with that same exterior, and a fixed extension fits in $\binom{r-i}{u-i}$ hosts. Use two choices.

* For $1\le j\le l$, take $u=r-l+j$, $D=2^j-1$ and $v=1$ by the hitting-number bound on restriction.
* For $a<b<13$ with $b\ge7$ take $u=b-a$. The $b$-set consisting of $A$ and the host contains a member of size at least $m_{b-6}$ in the notation of the counting proof. Its union with the starting outside member gives $D=1$ and $v=m_{b-6}-a$ when positive.

The [outside multipliers](outside.json) give $\sum_i(100i-487)z_i>0$. Thus the outside members have positive total score. This contradicts the upper bound on the combined score and proves the claim.

## Replay

Run the [twelve-point price check](../interior.py) first. The new checks use the same bound on variables and nonnegative integer multipliers as that calculation. The [general log](replay.txt) and [restricted log](outside.txt) give the exact lower bounds before rounding and removal of a possible added member. No solver is required.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB ../interior.py | diff -u ../interior.txt -
python3 -IB check.py | diff -u replay.txt -
python3 -IB outside.py | diff -u outside.txt -
~~~
