# Six unpaired rows and the sum over three tight points

29 December 2026 · Computer-assisted argument for independent review · [Projection rounding](rounding.md) · [Trace replacements](../deletion-transport/replacements.md)

Take a smallest normalized strict Frankl counterexample with $2h+1$ members, including the empty set. Call points of degree $h$ tight. Delete the empty row for counting pairs. Let $e_p$ count pairs differing just at $p$, and let $d_p=2h-2e_p$ count the remaining nonempty rows. A row can be counted in several directions.

**Joint bound.** If exactly three points are tight and $T$ consists of those points, then

$$
\sum_{p\in T}d_p\ge30,
\qquad\text{equivalently}\qquad
\sum_{p\in T}e_p\le3h-15.
$$

In particular some tight point has at least ten unpaired nonempty rows. The [four-row result](rounding.md) alone gives six per point. We also obtain restrictions for a single direction without assuming exactly three tight points. We do not know whether equality can occur. These are constraints on a minimum, not a proof of Frankl's conjecture.

## 1. Choosing rows using two partial orders

Use the [rounding notation](rounding.md#the-rounding-inequality) for any point $p$. The paired bases form $E$, the lower-only rows form $D_0$ and the upper-only rows form $D_1$, all after removing $p$. Put $D=D_0\sqcup D_1$. A column $x\ne p$ gives the pattern $P_x$ of rows containing it in $D$. A selection $C\subseteq D$ is tested if $E\cup C$ is union-closed, nonempty, smaller than $2h$, and even in size. There must be a strict majority in this family, since otherwise adjoining the empty set gives a smaller counterexample. Its point satisfies

$$
h-\deg(x)+|C\triangle P_x|\le d_p/2-2. \tag{1}
$$

Here are tests available at **every** $d_p$. Order each part by inclusion. Two rows of $D_0$ with an upper bound there have their union in $D_0$ as least upper bound. Indeed their union has a zero-lift. If it also had a one-lift, joining with the upper bound would give that bound a one-lift. In the absence of an upper bound their union belongs to $E$.

* Select any subset of $D_0$ closed under these existing joins, together with any upset in $D_1$. This preserves union closure with $E$. Joining a paired row with a lower-only row gives a paired row. Any union involving a selected upper-only row has a one-lift and contains that row.
* Each column pattern is an upset on each part. Its complement on $D_0$ is closed under existing joins, since a union of two rows missing a point still misses it.

We need no cross-order relations between the two parts. Ignoring such relations on the column side can allow spurious covers.

## 2. Six rows

Assume $d_p=6$. Put $a=|D_0|$. Then $e_p=h-3$, $|D_1|=6-a$ and $\deg(p)=h+3-a$, so $3\le a\le6$. We use the [earlier size bound](../../../entropy/finite/universal-frontier/universal151/) $2h+1\ge151$ throughout. Only the parity of $|C|$ needs checking in Section 1.

By (1), only degrees $h$ and $h-1$ can supply winners. A degree-$h$ column covers tests at distance exactly one, since $|P_x|\equiv\deg(x)\pmod2$ and $|C|\equiv h-3\pmod2$. A degree-$(h-1)$ column covers only the identical test.

The following are lower bounds on the number of **other** points of the indicated degrees. The last column assumes exactly three tight points in the original family. Each entry lists the results for even and odd $e_p$ in that order.

| $a$ | Degree $h$ or $h-1$ | Degree $h-1$ under the three-point assumption |
|---|---|---|
| 3 | 4, 4 | 6, 6 |
| 4 | 4, 5 | 8, 9 |
| 5 | 6, 6 | 14, 14 |
| 6 | 6, 5 | 16, 14 |

**Separation.** Under the three-point assumption the degree-$(h-1)$ columns distinguish every two rows in $D_0$.

Here is the finite proof in [six.py](six.py). Enumerate the two orders in linear extension order, adjoining each new maximal point above an arbitrary order ideal. Discard a lower order with a bounded pair lacking a least upper bound. Form the selections and possible patterns of Section 1. For the first column of bounds solve the covering problem recursively. Pick the first uncovered test, try each pattern covering it, and recurse on the tests left uncovered. Singleton options contained in another option are redundant.

For the last column use the [two-deletion observation](../projection/README.md#exactly-three-tight-columns-of-a-minimum). Every nonempty union-irreducible row meets $T$ at most once. Otherwise two such rows together cover $T$, and deleting them leaves a smaller strict failure. A row of $D_0$ that is not a join of two strictly smaller rows there is irreducible in the original family. Indeed none of its subrows can contain $p$ or have a one-lift, apart from the irrelevant empty subrow which cannot help generate it.

Try every set of at most two distinct tight patterns when $a=3$ and at most three otherwise, excluding overlaps on those irreducibles. Repeated patterns do not increase coverage. Each remaining test requires its own degree-$(h-1)$ pattern. Reject the choice if any such pattern is impossible under Section 1. In every surviving choice, the membership vectors of the $a$ lower rows across these remaining tests are pairwise different. This proves separation. The [output](six.txt) gives $a$, parity, order pairs before and after the unrestricted feasibility test, the unrestricted minimum, order pairs surviving the tight-pattern test, and the minimum number of remaining tests.

## 3. Passing to three marked points

Now assume exactly three tight points. Delete all three from each original row to form $q$ distinct bases. Write $L_B$ for the traces on $T$ above base $B$. No nonempty member lies entirely in $T$, since it would have a nonempty irreducible subrow there and hence a singleton. Over each nonempty base the traces are upward closed on their available marks. A generator supplying one mark supplies no other mark, so one can add that mark to any trace at the base.

For each mark $p$, count the traces whose $p$-bit cannot be flipped within their fibre. The total over nonempty bases is $d_p$. Exactly half have bit zero, since $p$ is tight and the paired traces cancel. **If $d_p=6$, every nonempty base lacking $p$ altogether has just one trace.** Otherwise two lower-only rows in Section 2 would agree outside $T$, contrary to separation.

We use the [pair support test](../deletion-transport/replacements.md#the-equality-case) as well. If a trace consists of two marks but neither singleton occurs at the base, group the generating rows into two unions carrying one mark each. Their bases are distinct proper subbases, and neither allows the empty trace, since using that trace would give a forbidden singleton at the output. Thus both are defective (not full cubes). Every cross-union of their traces must be allowed at the output.

## 4. Certificate for the joint bound

The [checker](boundary.py) assumes the sum is at most 28. Enumerate nondecreasing even triples starting at six. In the three-cube encode a trace by its three-bit integer $t$ and a trace family by the mask with bits $2^t$. Enumerate multisets of nonempty defective masks by subtracting their six counts (zero and one for each unpaired direction) from the required totals. Each mask costs at least three, so there are at most nine defective bases. Full cubes cost zero and are accounted for separately. Apply the separation and pair support tests above.

For each profile and each parity of $q$ the [certificate file](boundary.jsonl.gz) gives the old masks in a specified order, the parity, a new cube size $R=1,2,4$, and replacement masks. It uses the [replacement lemma](../deletion-transport/replacements.md#the-replacement-lemma). Keep the empty row and use a full new cube over each old full base. At identical old masks assign bases by increasing cardinality, breaking ties arbitrarily. Check closure of the replacement masks on every triple of input and output indices compatible with old trace unions. A repeated defective input can only give itself. An input of the output's type cannot come later than the output if it is a subbase. One sentinel represents all full inputs. A full output needs no check.

The checker verifies nonpositive total signed degree on nonempty rows for every fresh point. For an exterior point take all possible signs $\epsilon_B=\pm1$ on defective bases. Let $f$ be its signed sum on the full nonempty bases and $b$ the number of defective bases. Then

$$
8f+\sum_B\epsilon_B|L_B|\le-2,\qquad f\equiv q-1-b\pmod2.
$$

The inequality holds because the exterior point is not tight. At the greatest such integer $f$, check $Rf+\sum_B\epsilon_B|K_B|\le0$ for the replacement masks $K_B$. The empty row makes every sign strictly negative.

There are at least $150$ nonempty rows originally, so $q-1\ge19$ and there is a nonempty full base. Thus the replacement has nonempty union. It has at most $4(q-1)$ nonempty rows, strictly fewer than the original $8(q-1)-W$, since at most $W\le9\cdot7=63$ traces are missing. This contradicts minimality. The [replay](boundary.txt) records the three certificate counts by $R$ for each triple, totaling 11,546. The proof uses no optimality claim about the replacement search.

## Reproduction

Use Python 3.10 or later with the standard library. Run from this directory with pipeline failure detection enabled.

```sh
set -eo pipefail
python3 -IBS six.py | diff -u six.txt -
python3 -IBS boundary.py | diff -u boundary.txt -
```
