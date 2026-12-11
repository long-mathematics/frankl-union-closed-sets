# Independent unweighted check for 18 points and 149 members

Two unweighted conic inputs exclude all 172 non-antichain orders left by integer packing in the normalized triple-free case. The first covers all orders whenever the entropy gain below is at least 700. If the gain is smaller, the only possible order has one two-point star and 16 isolated points. The second input excludes this order for the full four-set range. MOSEK 12.0.1 reported primal infeasibility for both inputs. The prefix calculations and case coverage use integer arithmetic. The two conic decisions use floating point. The primary weighted proof covers this entire case in one input. [Primary proof](../weighted/) · [Receipts](runs.json.gz)

## Prefix calculations

The residual family has $L=129$ rows. Each residual degree $d_i$ satisfies $2\le d_i\le k=56$, and $q=L-k=73$. We sample two independent uniform residual rows $X,X'$ and let $Z=X\cup X'$. All gains are in units of $L^2H(Z)$ above the original integer lower bound plus $4.48\sum_i(k-d_i)$. A high-gain family satisfies the first conic input as soon as any single point, pair, three-point fork, or pair of two-point stars gives gain at least 700 in a valid reveal order. [Rank inequalities](../../../rank-entropy/rank.tex) · [Comparable-pair inequality](../../universal147/ground19/README.md)

For a prefix of $b$ coordinates, let $x_A$ count the input patterns and $y_C=\sum_{A\cup B=C}x_Ax_B$ the ordered union patterns. Add the exact prefix gain
$$
\sum_C y_C\log(L^2/y_C)-\varphi q\sum_A x_A\log(L/x_A)
      -4.48\sum_{i\text{ in prefix}}(k-d_i)
$$
to the change in the original forced-absence recurrence when reserving these $b$ coordinates until the end of the reverse deletion. Empty cells contribute zero. The checker evaluates the logarithms outwards. At $s$ remaining coordinates the smallest free edge count is at most $V(L-j)/(s-b)$, where $j$ rows have been identified. The previous-deletion lower bound still applies to all remaining free coordinates. At the switch to the protected block there are at most $2^b$ distinct rows and $L-2^b\ge q$ for $b\le4$. The forced-absence sum has then stopped. For a known cell table, free edges lie within individual cells. If cell $A$ has $t_A$ projected rows, the total free edge count is at most $\sum_A V(t_A)$. The checker maximizes this over $1\le t_A\le\min(x_A,2^{s-b})$ for occupied cells, with total $L-j$. This gives a sharper upper bound on the next free edge count. [Integer calculation](prefixes.py)

Suppose all these gains are below 700. The one-coordinate calculation gives $d_i\ge51$ for every point. For a center and leaf of residual degrees $c,l$, the prefix counts are $(L-c,c-l,l)$, with $c-l\ge4$. The one- and two-point calculations leave only $(56,52),(56,51),(55,51)$. Recomputing the two-coordinate recurrence with the three cell caps shared by this list gives gain at least 585. For a general point pair, its two degrees and intersection determine its four cell counts. We retain only the triples of counts giving gain below 700. Each direction has at least five distinct full-family edges. One endpoint from each such edge distinguishes that direction from any other point. Removing the marks can remove at most two distinguishing rows for two centers, three for a center and a leaf in different stars, and four for leaves in different stars. Thus the corresponding residual column distances are at least three, two, and one. Leaves in a common star have distance at least three because the mark omitting their center misses both. [Edge and marked-row bounds](../../../rank-entropy/rank.tex)

* If a center has two leaves of residual degrees $l,r$, let $z$ count residual rows containing both. The five prefix populations are $(L-c,c-l-r+z,l-z,r-z,z)$. Each center-only row can be promoted by adding either leaf. In the full family the two middle classes with only one leaf each have exactly one additional marked row, and the center-only class has none. Thus $c-l-r+z\le\min(l-z,r-z)+1$. This and the distance bound leave 13 tables. Their smallest three-bit gain is **878**.
* For two different two-point stars, the prefix table is a $3\times3$ contingency table with the comparable-pair margins above. The lower right $2\times2$ cells and the margins determine every entry. Check all four cross-star pairs against the two-bit gain and distance bounds. There are 26 surviving tables. Their four-bit gains are all **at least 700**, using the cell-specific free-edge recurrence when needed.

Every non-antichain order with a larger star contains the first configuration. Every remaining order with multiple nontrivial components contains the second. This leaves the single two-point star.

## The single two-point star

Let $B$ be a member containing the center and missing a leaf. Suppose it misses $h\ge1$ leaves in this component and has $j$ points outside the component. The full-family degree difference of the center and chosen missing leaf is $g=c-l+1\le6$. Adjoin $B$ to every center-avoiding member. There are at least 75 of these input rows, each entirely outside the star. All image rows have the same intersection with the star as $B$. Each image has $2^{h-1}$ distinct stable promotions still missing the chosen leaf, so there are at most $p=\lfloor g/2^{h-1}\rfloor$ images. Different images have different exteriors. The image $B$ has at most $1+\sum_{r=4}^j\binom{j}{r}$ possible preimages, since all input rows are empty or have rank at least four. Every other image has at most $2^j$ preimages, since outside $B$ its preimage is fixed. This rules out the pattern of $B$ whenever
$$
1+\sum_{r=4}^j\binom{j}{r}+(p-1)2^j < 75.
$$
In particular, a four-set cannot meet a proper nonempty part of the star. For the second input we enumerate the allowed row orbits, also requiring each row to meet at least three component centers. The orbit populations bound the counts of rows and their possible unions with omission marks. [Three-center lemma](../../size139/README.md) · [Exporter](stars.py)

The exporter includes residual degree counts $N_d$, incidences by rank and degree, and counts of unordered point pairs by both degrees and their intersection. Seven moment identities link those counts to ranks and residual ordered-pair union ranks. In particular the degree marginal of the point-pair table is $(n-1)N_d$. The previously established five points of full degree 74 must be centers and have residual degree 56, so $N_{56}\ge5$ and at least ten pairs have both degrees 56. For a rank-$b$ omission mark missing a nontrivial star of size $s=n-b$, the union with a residual row has size $u>b$ exactly when the row meets the center. In this case $u-b-1$ is the number of selected leaves. Thus sums of the marked union counts recover the center and leaf incidence totals, to which the listed center/leaf degree bounds apply. [Pair moments](../../universal147/higher/two_points.py) · [Five saturated columns](../../universal147/higher/runner-up/)

## Reproduction

From this directory the first command recomputes all prefix bounds and checks the partition and receipt coverage. The second also generates both inputs with MOSEK Fusion and verifies each SHA-256 digest. The solver reports are archived separately from the integer calculations.

```sh
python3 -B check.py
python3 -B check.py --rebuild
```
