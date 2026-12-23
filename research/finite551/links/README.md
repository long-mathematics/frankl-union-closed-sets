# Joint neighbourhood counts on fifteen points

Computer-assisted research draft for independent review, 23 December 2026.

For the minimum **among counterexamples on at most fifteen points**, assume the [predecessor calculation and its prerequisites](../predecessors/README.md), including the conditional ceiling of 1,085 and odd size. The new certificate on $1031\le m\le1085$ gives $m<1072.440$. This excludes all seven odd sizes **1,073 through 1,085**. With the [579-set lower bound](../six/README.md) there remain 247 odd sizes through **1,071**. There is no assertion that any candidate exists or that general counterexamples have a size ceiling.

## One square for the two neighbourhoods

For every $a$-set $A$, present or absent, let $N_{b,h}(A)$ count present $b$-sets $B$ with $|A\cap B|=h$. Use $b=0,3,\ldots,14$. In the same vector put the indicators of the events that $A$ is present and has exactly $d$ present immediate extensions, one coordinate per $d$. At ranks $a>3$ also include the indicators for presence with exactly $t$ present immediate predecessors, one per $t$. All indicators vanish on an absent $A$. The predecessor range uses the inherited rank caps.

Take the sum of the outer products over all $A$. This is positive semidefinite for each family. The following entries agree with [enrich.py](../middle/enrich.py) after uniform relabelling.

* For two counts $N_{b,h},N_{c,j}$ choose $A$, choose $B$ in $\binom ah\binom{15-a}{b-h}$ ways, and choose a $c$-set meeting $B$ in $u$ places inside $A$ and $v$ places outside. There are $\binom hu\binom{a-h}{j-u}\binom{b-h}v\binom{15-a-b+h}{c-j-v}$ such choices. Multiply by the pair probability at intersection $u+v$ and sum.
* A count times a predecessor indicator uses the predecessor probabilities of index 321, with the forced empty and diagonal cases substituted. For an extension indicator, [Yentry](../middle/bands.py) further splits $B\setminus A$ according to which additions give immediate extensions. Summing over all splits recovers the count for the given $b,h$. In both calculations multiply the expectation at a uniform anchor by $\binom{15}a$.
* Within either list of indicators only the diagonal survives. The mixed block uses the joint probability of presence with both counts prescribed, index 310, again multiplied by $\binom{15}a$.

This tests whether the two indicator lists fit the same intersection counts. The [454 additional directions](newjoin.json) were discovered from negative eigenvalues at two earlier trial solutions. Each resulting inequality is the negative of a sum of squares. The [direct test](test_links.py) checks one integer direction per rank by enumerating all anchors in a 343-member example with three disjoint triples, including the absent anchors. The example tests the formula only.

## Reproduction

The [replay](replay.py) pins both earlier generators. It checks 414,736 linear rows and 7,874 Gram blocks by the [integer objective argument](../planes/README.md#exact-bound) at scale $10^{28}$. The [margin](replay.txt) is positive after allowing every nonconstant variable its full unit interval. Discovery used Gurobi on seven threads, with 251 seconds in the final barrier solve. The replay requires only Python 3.10 or newer with assertions enabled. It does not check the mathematical derivation of the earlier reductions.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
python3 -IB test_links.py | diff -u tests.txt -
```
