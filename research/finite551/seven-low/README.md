# Choosing low bits without a freeness assumption

Research draft for independent review, 23 December 2026.

We give a combinatorial lemma independent of the entropy calculation. It allows the [three-high-bit test](../three-high/README.md) to be used without specifying which bits lie in a free six. We also check the opposite case of seven successively low entropies, with no restriction on the sets among those seven points. The numerical conclusions are for [one parameter box](../empty-input/cell.json) throughout $579\le m\le599$. They do not settle the remaining cases or raise the unconditional size bound.

## Eight designated points

Let a strict counterexample have $m\le647$ sets, including the empty set. Assume that every eight points contain at most four triples and a free five, as in the [five-point argument](../README.md#finding-five-points). A set is free if it contains no nonempty member.

**For any twelve points $V$ and any eight of them $H$, some free six in $V$ contains at least three points of $H$.**

Suppose otherwise. Any absent nine-set contains a free six by the [earlier argument](../six/README.md#finding-six-coordinates). Thus every nine-set in $V$ containing at least six points of $H$ is present, since any six of its points include at least three of $H$. There are $\binom{12}9-\binom85=164$ such nine-sets. Every ten-set contains at least six points of $H$ and has at least two distinct nine-subsets of the required kind. Taking unions gives every set on ranks ten through twelve.

Sum $|A\cap V|-3$ over nonempty members $A$. Strict failure gives an upper bound of $3(m-1)$. The 243 forced members contribute
$$
 6\cdot164+7\cdot66+8\cdot12+9=1551.
$$
If every other nonempty member has at least four points of $V$, the sum is at least $1551+m-244>3(m-1)$.

Otherwise there is a nonempty member with at most three points of $V$. If such a member occurs with **nonempty exterior** $E$, take the section of all rows with this exterior. Extend its intersection with $V$ arbitrarily to three points in $V$. At least $\binom86=28$ of the forced nine-sets contain these three points. Indeed among the $\binom93=84$ ways to omit three points from the remaining nine, at most $\binom83$ omit three points of $H$. Joining the chosen member with all its forced extensions produces distinct rows in the section. Their contribution is at least
$$
 6\cdot28+7\cdot36+8\cdot9+9=501.
$$
All negative contributions on this section total at worst $-(3+2\cdot12+66)=-93$. Thus such a section contributes at least 408, and every other nonempty exterior contributes nonnegatively by the same argument. This contradicts $1551+408>3(m-1)$.

It remains possible that all small nonempty members lie inside $V$. There are no singletons or pairs in a strict counterexample, so these are triples. Each contributes zero. If $T$ counts these triples, at most four occur on any eight points by the [eight-point bound used in the 521 calculation](../../finite521/README.md#four-light-coordinates). Counting triples inside eight-sets gives $T\binom95\le4\binom{12}8$, hence $T\le15$.
Consequently the sum is at least $1551+m-244-15=m+1292>3(m-1)$. This proves the lemma.

In particular, take any initial list of at most three points. If eight points outside it have entropy at least .155 given all other points, extend them to twelve outside it, possible since the normalized minimum has at least fifteen points. Apply the lemma followed by the three-high-bit test.

## Low and middle bits

Keep the notation and hypotheses of the [six-bit calculation](../six/README.md), with $M=599$ and the comparison on the indicated box. Choose final bits backwards, each time prepending a lightest remaining point outside the initial list that has conditional entropy below .018 nats given all other points except those already selected. We can stop at any step through seven. The weights in order of selection are nondecreasing since removing conditioning can only increase an entropy. More generally any sequence with this weight order and these entropy bounds suffices.

After $r$ such selections, suppose one can continue prepending bits outside the initial list, each with entropy in $[.018,.400]$ at its own step. Call these middle bits. The following numbers suffice to pay the residual requirement.

| Low selections | Sufficient middle bits |
|---:|---:|
| 0 | 8 |
| 1 | 7 |
| 2 | 6 |
| 3 | 4 |
| 4 | 3 |
| 5 | 2 |
| 6 | 1 |
| 7 | 0 |

For the middle range, use the [linear corrections](../README.md#conditional-entropies) with forced absence bound zero. On each thousandth interval the minimum of each concave quadratic is attained at an endpoint. At scale 599 the best line on each interval gives at least 1.0736.

For a low bit selected at step $j$ with weight bounded by $u$, apply the [ambiguity estimate](../six/README.md#selecting-the-bits-charged-to-edges) with $j-1$ previous selections and total weight at most $\min(1,ju)$. This only uses the entropy of the remaining suffix and the tilt ratio. It does not assume the all-zero history forces absence.

In each weight bin test an individual price $P$. The inherited slope calculation either gives $\Delta\ge P/599$ directly or gives a slope valid down to entropy zero. Round the latter down to a multiple of .002 and cap it at .224. Use the [edge table](../six/edges.py) at mesh .002 with that slope, requiring a payment of at least $P/m$. In both cases the payment is at least $P/599$. A binary search finds candidate prices in thousandths and the replay checks every retained price explicitly. No assumption about the optimality of that search is needed.

The discount and division of ordinary slack use three charges if $r\le3$, seven otherwise. The only change to the pinned edge code increases the asserted maximum count from six to seven. The [joint-output proof](../../finite501/stages/451/README.md#2-joint-output-entropy) holds for any count. In particular if the empty exterior contains nonempty rows, omit the empty row alone before applying the norm inequality. This decreases unnormalized entropy and removes no complete edges, since singletons are absent. The empty-output credit is therefore available. Extra conditioning on the uncharged coordinates only lowers the charged output entropies.

Let $P_{j,k}$ be the price for selection $j$ in weight bin $k$. The minimum price through step $j$ with last bin $k$ is computed by
$$
 D_{j,k}=P_{j,k}+\min_{l\le k}D_{j-1,l},\qquad D_{0,k}=0 .
$$
Use a consistent bin at shared endpoints. This bound relaxes the requirement that weights sum to at most one. In the seven-low case the scaled gain is at least 8.529 against a requirement below 8.4214.

## Scope and replay

The two tests need not exhaust the orders. In particular a bit can rise from a low initial value past .400 after several other bits have been erased. Thus a large number of initially low bits alone does not establish the seven-low case.

Use the [six-bit prerequisites](../six/README.md#replay) and [three-high-bit proof](../three-high/README.md) where invoked. The [integer replay](replay.txt) checks the low and middle cases with Python 3.10 or newer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
```
