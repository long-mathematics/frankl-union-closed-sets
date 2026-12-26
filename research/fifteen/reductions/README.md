# Reductions on fifteen points through 1,299 members

Computer-assisted research drafts for independent review. The notes date from 12–14 December 2026. This directory provides the intermediate proofs and replay files used by the [next calculation](../../finite551/middle/README.md). The numerical statements in the notes describe successive stages of the argument.

## Scope and starting point

Suppose that a finite union-closed family of distinct sets has nonempty union of size at most fifteen and every point occurs in strictly fewer than half its members. Choose such a family with the least number $m$ of members. Delete unused points and identify identical columns. The [fourteen-point theorem](../../../entropy/finite/fourteen/README.md) leaves fifteen distinct nonzero columns. A minimal member could be removed at even size, so $m$ is odd. If the empty member is absent, replace a minimal member by it. These operations preserve closure and strict failure. The full union remains a member. Perform the [column compression](../../../entropy/finite/rank-entropy/rank.tex) until stable. Throughout the reduction any loss of a column or equality of two columns would contradict the fourteen-point theorem.

All upper bounds here concern this **same normalized minimum on at most fifteen points**. In particular, a size ceiling here gives no upper bound for a minimum over larger grounds. The [601-set theorem](https://hexagonmath.org/2612.01184v9) supplies all smaller numerical lower bounds on size used in these notes. It is enough to use it once at the start. The upper bounds below do not require a family of every intervening size to exist.

The [early companion calculations](../../finite203/companions/README.md) supply these inputs.

* A singleton or a pair gives a frequent point by adjoining it to rows avoiding its points. For the absence of smaller nonempty ranks and the five edges in each direction see also [the 601-set proof](../../finite601/manuscript/main.tex). Its projection argument applies here since deleting points stays within the class of grounds of size at most fifteen.
* The [center certificates](../../finite203/companions/Frankl-four-certificates.md) give at least twelve 14-sets. The [column orders](../../finite203/companions/Frankl-ten-orders.md) have at most two leaves per center. These conclusions concern the stabilized columns.
* The [deletion calculation](../../finite203/companions/Frankl-deletion.md) gives $m\le1826$. The [normalized bound](../../finite203/companions/Frankl-normalized-upper.md) gives $m\le1811$, or $m\le1615$ without triples. Use the local rank bounds in the deletion calculation and the [triple classification](../../../entropy/finite/fifteen/triples/README.md) where indicated.

## Dependency order

Each linked note explains the inequalities in its checker. The last column records a consequence for the next step. All size bounds count the empty member.

| Step | Proof and verification files | Consequence |
|---:|---|---|
| 1 | [Marked deletion](marked-deletion/README.md) | $m\le1633$, or $m\le1495$ without triples |
| 2 | [All marked intervals](marked-intervals/README.md) | $m\le1553$, or $m\le1407$ without triples |
| 3 | [Partners at both ends](extension-partners/README.md) | At most six triples and $m\le1525$ |
| 4 | [Triple paths](paths/README.md) | At most five triples, 17 possible patterns and $m\le1519$ |
| 5 | [Disjoint triples](disjoint-triples/README.md) | Five disjoint triples are impossible |
| 6 | [Intersecting triples](intersecting-triples/README.md) | The complement of the union of two intersecting triples is present |
| 7 | [Nine patterns](nine-patterns/README.md) | At most four triples, at most 69 four-sets and $m\le1511$ |
| 8 | [Eight patterns](eight-patterns/README.md) | At most three triples, at most 68 four-sets and $m\le1499$ |
| 9 | [Six patterns](six-patterns/README.md) | Three triples must be disjoint and $m\le1415$ |
| 10 | [Ambient deletion](host-deletion/README.md) | $m\le1379$ |
| 11 | [Interior counts](interior/README.md) | $m\le1299$ |

The arguments for the two kinds of triple pair in steps 5 and 6 are separate. Their cross-references combine the conclusions. In step 9 the respective lower bounds are 683 for a pair meeting in one point and 881 for a pair meeting in two. After the [paired-input argument](../../finite601/paired/README.md) gives $m\le681$, either kind is impossible. The paired-input certificates allow both kinds and do not need this last inference.

## Verification

From this directory use Python 3.10 or later with assertions enabled. The checkers use the standard library. The driver checks each local manifest, regenerates the integer combinations and compares the outputs byte for byte, including the companion example tests. Run just one stage by giving its directory name as an argument.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB verify.py | diff -u replay.txt -
~~~

The driver covers steps 1–11. Check the [earlier packages](../../finite203/companions/README.md), the [triple classification](../../../entropy/finite/fifteen/triples/README.md) and the later [intermediate-set calculation](../../finite551/middle/README.md) separately. The arithmetic checks do not establish the translation from families to constraints. The proofs and the cited inputs still require mathematical review.
