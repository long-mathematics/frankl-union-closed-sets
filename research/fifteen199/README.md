# Fifteen columns through 198 members

Research draft for independent review · [Ongoing research](../ongoing.md) · [Integer certificates](replay.txt)

> **Correction of 12 December 2026.** Apply the [marked-output supplement](../finite179/notes/MARKED-OUTPUTS.md) and [replacement certificates](../finite179/README.md) first. For the fifteen-column calculation use the old non-big branches only after excluding every center with two or more leaves. The original replay log includes superseded cases. The 179-set manuscript uses this calculation only through size 177.

**Proposed theorem.** A counterexample on at most fifteen distinct nonzero incidence columns needs at least **199 members**. Equivalently, through size 198, a counterexample requires at least sixteen distinct columns. The [161-set result](../finite161/README.md) applies on an arbitrary ground. The unrestricted fifteen-column case is still open.

The proof starts with the [earlier normalization and mathematical inputs](../finite159/proof.md). Minimize size and then ground subject to at most fifteen columns. The fourteen-point result leaves exactly fifteen columns. Every projection, deletion and compression needed for minimality preserves the upper bound on the ground. Count the empty member, which we may assume present. Only odd sizes $m=161,163,\ldots,197$ remain. Write $D=(m-1)/2$, $L=m-17$, $k=D-15$. The degree cap in the ordinary rows is $k$. The same directional lemma gives five full and two ordinary edges in each direction. The [overlap bounds](../../entropy/finite/fourteen/context/frankl_restrictions.md) give disjoint triples at all these sizes.

## A larger star is a separate entropy case

We do not extrapolate the three-vertex star theorem past size 159. In the stable order consider a center with $h$ leaves. The five center edges lift to every choice of leaves. The nonfull choices alone force $5(2^h-1)$ center occurrences. The top and the exterior omission marks add at least $15-h$ full choices. Thus $h\le4$ and four leaves require $D\ge86$. For $h\ge3$ each leaf has ordinary degree at least $5\cdot2^{h-1}-1\ge19$ below the center. The subtraction of one accounts for their different marked degrees.

The branch called **big** requires a mark of size 11 or, when possible, 10. Reserve the center and a leaf. Their joint count is the leaf degree. Minimize the [two-bit score](../finite159/proof.md#threshold-test) over $2\le a\le b-19$, $b\le k$. Use the ordinary two-edge correction with the [late empty-weight refinement](../finite161/README.md#3-keeping-the-empty-weight-in-late-projections). The rank constraints use the degree-cap model with marks allowed down to size ten and no prescribed order. The smallest possible mark controls where complementary splits have ordinary proper submembers. The prefix argument uses the numerical degree gap alone and is valid in the presence of several large stars.

All other branches then have stars of size at most three. The earlier order masks, marked Gram matrices, principal filters and entropy alternatives apply. Triple points are isolated by the [size-independent support lemma](../feedback/triple-support.md). The linear avoidance rows use the earlier lower bound of 29 nonempty disjoint members. For the low-score tests at 197 we use the [sharper bound of 32](../../entropy/finite/fifteen/avoidance/README.md). The [25 small-support refutations](../../entropy/finite/fifteen/avoidance/README.md#reproduction) are an additional input to that step. Their [DRAT replay](avoidance.txt) passed.

## Counting several triples together

Suppose the complete triple layer consists of $T$ disjoint triples. The following constraints apply independently of the entropy argument. They use all rows, including marks and the empty member. A generalization to any ground is immediate with the appropriate marked counts.

Describe a row by the sorted list $x$ of its $T$ intersection sizes with the triples and the number $s$ of its points outside them. If $m_i$ counts entries equal to $i$, the number of physical masks of this type is

$$
C_T(x,s)=\binom{15-3T}{s}\frac{T!}{\prod_i m_i!}\prod_i\binom3i^{m_i}.
$$

The variable $O(x,s)$ counting actual rows is bounded by this expression. Equality holds when $s=0$ and only zero and three occur, by closure under unions of triples and the empty row. Summing by total size gives the ordinary and marked populations, with one extra row at zero. Summing with weight $m_i$ at rank $a\ge3$ counts exactly the ordered pairs of a triple and a rank-$a$ row with union size $a+3-i$.

Now distinguish one of the triples $B$. Fix the **exact exterior mask** outside $B$ and consider the traces inside $B$. A nonempty fibre is union-closed and contains its top by adjoining $B$. The [enumerator](fibres.py) tests all 128 candidate families containing that top. It retains the four trace populations and the numbers of ordered pairs of distinct traces by the three sizes of the two inputs and their union. There are 28 different such profiles, storing one orientation when the input sizes differ.

Group the fibres by the exterior's other $T-1$ occupancy sizes $x$, the same exterior count $s$ beyond the triple layer, and the profile. Sum over the $T$ choices of $B$. At most $T C_{T-1}(x,s)$ bases are possible, where the exterior binomial still uses $15-3T$ unrestricted points. Forbid any profile producing a row of size one or two, or a three-set different from the listed triples. For each $i$, the sum of its trace counts in those fibres equals

$$
m_i(y)\,O(y,s),\qquad y=\operatorname{sort}(x\cup\{i\})
$$

with multiset insertion. Each row on the right chooses exactly one distinguished triple with the specified intersection.

The extra information comes from **ordered pairs in the same fibre**. For two distinct rows in one fibre the nonempty symmetric difference lies entirely in $B$. No other triple can contain it. Thus their profile counts, summed over all bases and distinguished triples, are at most the corresponding full-family pair counts. Add the exterior size to each of the three local sizes. We omit pairs involving the empty member. For input sizes $a\le b$ and output size $u$ the full count is

$$
Y_{abu}+W_{abu}+W_{bau}+M_{abu},
$$

where absent ranks contribute zero and $M$ counts ordered pairs of marks directly from the selected mask list. For equal input sizes the two mixed orientations both count. The same accounting gives the triple-versus-row equality above. The rounding checker uses $\sum O=m$ and at most $Tm\le5m$ occupied fibres. A single row contributes once per distinguished triple to the trace counts.

## Two leaves give a stronger entropy bound

For any two points the ordinary Hamming distance of their columns is at least two. Indeed there are at least two ordinary edges in the first direction. Each has one endpoint on which the two columns disagree, and these endpoints are distinct. This works for any choice of the second point. The full-edge count gives a different argument for the stronger distance of three used in antichains.

If the order has at least two leaves, choose two of them, even if their centers coincide. Their ordinary degrees are both at most $k-4$. For $m=195$ we have $k=82$. Reserving these leaves gives a two-bit gain at least
$$
\min_{2\le a\le b\le78,\ 0\le i\le a,\ a+b-2i\ge2}G_2(a,b,i)=1180
$$
using the directed lower scores in [two.py](../finite159/two.py). The bound from reserving a leaf with its center was 929. The improvement of 251 is enough to finish the multiple-leaf branch at one triple. The only remaining comparable shape is a single two-vertex star and thirteen isolated points. Fixing that shape gives an independent contradiction.

More generally, $s$ low-degree columns of ordinary degree at most $b$ give the option of reserving a low-degree pair as soon as $s\ge2$. This test uses the ordinary edge floor as a distance bound before enumerating the allowed pair scores. It is independent of how those columns were obtained.

### A stronger distance bound for two different stars

At 197 members we can go further. If there is a three-vertex star, both leaves have ordinary degree at most $k-9$, by promoting the five center edges through the other leaf. Their column distance is at least two. Otherwise, if there are at least two leaves, take leaves $i,j$ of different two-vertex stars with centers $x,y$. Write $A$ for the number of ordinary rows with $i$ but without $j$ and $B$ for the reverse count. Then
$$
A+\lfloor B/2\rfloor\ge2,\qquad B+\lfloor A/2\rfloor\ge2 .
$$
Indeed, at least four of the five full $x$-edges are ordinary. Their lower endpoints omit $x$ and $i$. The only marked lower endpoint possible is $M_x$, and the only marked upper endpoint missing $i$ but containing $x$ is $M_i$. They form the same edge. The empty member is never an endpoint. Among the ordinary edges at most $\lfloor B/2\rfloor$ contain $j$, since both endpoints then contribute to $B$. For every other such edge, promote its upper endpoint by adding $i$. These distinct images contain $i$ but omit $j$, and only $M_j$ and $M_y$ among the marks omit $j$. This gives $4\le\lfloor B/2\rfloor+A+2$. Interchanging the stars proves the other inequality.

In particular $A+B\ge3$. At 197 members the two alternatives give gains at least 2219 and 1442 respectively. We use the smaller value, an improvement of 501 over the old comparable-pair bound of 941.

### Revealing the one remaining triple

At size 197 with one triple and either one leaf or an antichain, use [the triple prefix alternative](../finite161/README.md#2-revealing-a-triple) with empty weight one. Set the two-bit and three-bit thresholds $(P,H)$ to $(1130,1318)$ with one leaf and $(680,804)$ with an antichain. In each case $H=P+D_2-D_3$ for the corresponding entropy price. The high branch reserves a constituent pair or the triple. This replaces the original pair score in the one-leaf case. In the antichain case it also changes the correction from $D_0$ to $D_2$ when expressed at score $P$.

In the low branch we keep the original entropy bound. The enumeration uses $m=197$, $N=181$, $k=83$, at least 32 nonempty disjoint rows and the same injection into triple supersets. All three points are isolated, so each constituent pair has ordinary distance at least three. Maximize the earlier linear expressions over the resulting table for coefficients $-8\le r\le8$, $1\le s\le6$. Direct convolution reproduces the 610 and 196 retained summaries, respectively.

## Case coverage

Every size also has the large-star case. The table describes the other cases in [verify15.py](verify15.py).

| Odd sizes | Orders and triple layers |
| --- | --- |
| 161–173 | One case covering all orders with stars of size at most three |
| 175–177 | Comparable columns and antichains separately |
| 179–197 | Exact triple counts 0 through 5 for antichains, 0 through 4 for comparable orders |

Five isolated triples occupy the whole ground, precluding a comparison. Every branch uses the [seven-point calculation](../finite161/README.md#1-what-seven-point-unions-force) and the [eight-point and sampled split counts](../finite159/proof.md#3-complementary-partitions). Sampling stops at size 10 for large stars and 12 otherwise. The fibre constraints enter for exact positive counts. Empty weight is one. The entropy price is 30 except for the comparable one-triple cases at 193, 195 and 197, where it is 46. The unused threshold field in the earlier certificate format is fixed at 390.

## Feedback on fifteen columns

At maximum degree $D\le98$ on at most fifteen columns, at most $2D$ members are possible for a nonempty union. Otherwise trim to $2D+1$ members by deleting minimal members. Consequently every counterexample on fifteen columns would have **third-largest degree at least 99** by the [same two-point deletion argument](../finite161/README.md#feedback). Trimming can reduce the number of distinct columns, which is why the result for all smaller grounds matters.

## Replay

Run the [earlier replays](../finite161/README.md#4-coverage-and-replay) and check the [additional avoidance input](../../entropy/finite/fifteen/avoidance/README.md). From the repository root run

```sh
cd research/fifteen199
sha256sum -c SHA256SUMS
python3 -IB verify15.py
python3 -IB audit15.py
```

The [main replay](replay.txt) checks 144 integer certificates. The [separate diagnostic](audit.txt) computes the actual occupancy and fibre counts of 65 generated families and evaluates 47,745 inequalities directly. It also reconstructs the two low-score tables for 197 by explicit union of traces. These examples test the encoding. They do not replace the general counting proof. [search15.py](search15.py) is optional numerical discovery code using MOSEK Fusion. Run it in a copy to avoid overwriting the supplied certificates. The mathematics and the implementation need independent review. This work was prepared with AI assistance.
