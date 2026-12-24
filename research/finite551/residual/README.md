# Four-set pair counts on every triple type

Computer-assisted research draft for independent review, 23 December 2026.

**Conditional result.** If a strict counterexample exists on at most fifteen points, minimize its size within that class and normalize as in the [previous split](../split/README.md). Under the same prerequisites **the minimum has at most 929 members**. The [579-member lower bound](../six/README.md) leaves 176 odd sizes. The ceiling applies only to this restricted minimum.

The previous ceiling is 941, so it suffices to test the odd sizes in $835\le m\le941$. Let $P$ be the probability that the triples are exactly three disjoint sets under random labelling of this one family. Fix $P$ to its indicated value in each calculation. The objective in each case then equals $m$.

| Triple type | Objective | Linear inequalities | Integer certificate |
|---|---|---:|---:|
| All other types ($P=0$) | $m-300P$ | 721,369 | $m<931$ |
| Three disjoint triples ($P=1$) | $m+120(P-1)$ | 768,463 | $m<923$ |

Both [certificates](replay.txt) retain 7,874 Gram blocks. For $P=1$ use the preceding calculation with 45 more [centered squares](../split/README.md#centering-the-incidence-counts), 474 more [labelled squares and 452 more triangle inequalities](../labelled/README.md). This case gives $m\le921$ by oddness.

## The five other types

For $P=0$ start with the [six-point rank calculation](../sixranks/README.md). Apply the [four-set conditioning argument](../fourpairs/README.md#pair-counts) separately on each of the five remaining [triple types](../predecessors/shapes.py). Each type has a block decomposition. With zero, one or two disjoint triples take each triple as a block and put all remaining points together. With two intersecting triples take their intersection, the two differences and the remaining points. Order interchangeable triples uniformly and label uniformly within each block.

Fix a type $L$ with block sizes $D$. For a four-set $A$ and a set $B$ write $a,h,j$ for the block counts of $A$, $A\cap B$, $B\setminus A$. Write $X(B)$ for the joint probability of type $L$ and presence of $B$. In the [generator](residual19.py), $Y$ is the probability of type $L$ with both sets present and $Z=X(B)-Y$. Use one variable per orbit of $(a,h+j,h)$, allowing exchange of the sets when both have size four. The empty row, full row, diagonal, singletons, pairs and prescribed triple layer give direct substitutions.

Use the same bounds and union implications as in the four-set conditioning argument. In particular, adjoining any prescribed triple to $B$ preserves both the presence and absence conditions on the fixed anchor $A$. Sum the size, coatom, four-set, deficit and degree inequalities separately on these two events, with multiplicity
$$
 \prod_i\binom{a_i}{h_i}\binom{D_i-a_i}{j_i}.
$$
On the presence event, fix the exterior of $B$ off $A$. For each rank $u$ of its trace on $A$ use
$$
 \frac{12}{\binom4u}\sum_{|h|=u}Y\prod_i\binom{a_i}{h_i}
$$
in the [section inequalities](../predecessors/flagged.py). The number $t$ of immediate predecessors of $A$ is the number of prescribed triples contained in it, which can now be two. Apply the same caps on the number of present anchors, overall and inside each present $B$, as in the [earlier pair calculation](../fourpairs/README.md#coupling-to-the-other-counts).

Finally sum the expected pair counts over all five types and all anchor positions. For each representative $a$ the anchor multiplicity is the number of distinct block permutations of $a$ times $\prod_i\binom{D_i}{a_i}$. For $3\le s=|B|\le14$, $B\ne A$ and $u=|A\cap B|$, the count with fixed $t,s,u$ equals
$$
 \binom{15}4\binom4u\binom{11}{s-u} x_{321,4,s,u,t}.
$$
Both inequalities of this equality hold because the five types exhaust the case $P=0$.

## Replay

Discovery used Gurobi 14 with six threads for the first case and eight for the second. The [integer objective check](../planes/README.md#exact-bound) needs no optimizer. Use Python 3.10 or newer and C++20. The [direct test](residualtest.py) checks the new rows on five example families, omitting the deficit and strict degree assumptions on those examples. The inherited mathematical reductions remain prerequisites.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB residualtest.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/paired"
g++ -O3 -std=c++20 -Wall -Wextra ../sixranks/rank6.cpp -o "$tmp/ranks"
"$tmp/paired" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB replay.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
```
