# Six-point sections over disjoint triples

Research draft for independent review, 23 December 2026.

**Conditional result.** Consider a normalized minimum among counterexamples on at most fifteen points. Assume the [previous ceiling of 1,045](../transport/README.md) and its prerequisites. For $943\le m\le1045$ the [integer certificate](replay.txt) gives $m<1036.327$. Oddness now gives **at most 1,035 sets**. Together with the [579-set draft](../six/README.md) this leaves 229 odd sizes, from 579 to 1,035. This ceiling applies only to the restricted minimum. The unrestricted lower bound is unchanged.

## Profiles

Fix two disjoint triples $T_1,T_2$ in the family, put $D=T_1\cup T_2$, and fix any $E$ outside $D$. Consider
$$
 \mathcal B=\{A\subseteq D:E\cup A\in\mathcal F\}.
$$
It is union-closed and stable under adjoining either triple. Thus every occupied section contains $D$. Drop the empty trace, which preserves these properties. We allow all sections with these properties, even if they violate other requirements on $\mathcal F$.

For each nonempty trace sort the two intersection sizes as $a\le b$. Let $n_{ab}$ count these traces, with index $b(b+1)/2+a$ from 1 to 9. The [enumeration](profiles.cpp) gives 14,748,666,157 labelled nonempty sections after dropping the empty trace, with 88,699 distinct profiles. The [checker](profiles.py) tests all [42 integer vectors](valid6.json) against every profile, verifying $w\cdot n\le0$. An unoccupied section contributes zero.

### Exhaustiveness

Number the points from 0 to 5, so the triple masks are 7 and 56. Start with mask 63 selected. Process ranks from five down to one, branching on the first remaining mask $i$ of the current rank that is selected, with a final branch skipping all remaining masks of that rank.

* On skipping $i$, exclude any candidate $j$ with $j\cup T_s=i$. Such a distinct $j$ has lower rank.
* On selecting $i$, keep only future candidates $j$ with $i\cup j$ already selected, counting $i$ itself. Any union different from $i$ has higher rank than $i$ and cannot be added later. The table `allowed` checks this by reading the selected masks eight at a time.

These rules preserve a branch for every valid section and enforce closure under unions of selected masks. For stability, suppose a largest selected $j$ with a missing $i=j\cup T_s$ exists. Explicitly skipping $i$ would have excluded $j$. If $i$ was removed because $i\cup T_r$ was skipped, that skip either removes $j$ directly or concerns the full mask, which is always selected. Otherwise an earlier selected $h$ excluded $i$ because $i\cup h$ was absent. Then $j\cup h$ is selected and larger than $j$ since $|h|\ge|i|>|j|$. Its extension by $T_s$ is missing, a contradiction.

Before rank three, keep only the least selected prefix under exchanges of the triples and permutations within each. The 72 permutations preserve profiles and give bijections between continuations. Multiply the labelled count by the prefix orbit size. Each of the first eight digits has radix one more than its capacity, checked by counting the individual masks. The last digit is always one.

An independent enumeration in descending numerical order, using five bits per count and checking required unions at insertion, gave the same labelled count and profile set. An earlier exploratory packing interchanged the capacities for $(1,1)$ and $(0,2)$. We discarded that run and generated the inequalities again from the independent enumeration. No previous ceiling used those exploratory inequalities.

## Averaging

Use the [orbit probabilities](../predecessors/README.md#one-relaxation-for-all-six-triple-layers) indexed by 380. In type $c=2$ or $3$ disjoint triples, fix the first two. For the exterior fix $j$ unused points and, if $c=3$, a subset of size $u$ of the third triple. Write $U$ for the empty tuple or $(u)$ respectively. Each profile inequality gives
$$
 \sum_{1\le b\le3}\sum_{a=0}^b w_{ab}
 (2-\mathbf1_{a=b})\binom3a\binom3b\,
 x_{380,c,\operatorname{sort}(a,b,U),j}\le0.
$$
The factor counts traces with the indicated intersection sizes. Averaging uses joint probabilities of the type and row membership, so a type of probability zero causes no problem. There are ten exterior choices of counts for two triples and $4\cdot7$ for three. Thus [the generator](twotri.py) adds 1,596 rows. A [separate check](check_rows.py) reproduces every coefficient by listing individual masks. All six triple patterns stay in the same relaxation.

## Reproduction

The calculation uses the [transport model](../transport/README.md) with endpoints 943 and 1,045. In the split bound replace 962 by 944, which is the new lower endpoint plus one. We also supply updated directions for the earlier inequalities. The [integer objective argument](../planes/README.md#exact-bound) uses scale $10^{40}$, 603,481 linear rows and 7,874 Gram blocks. Discovery used Gurobi on eight threads. The replay uses only C++20 and Python 3.10 or newer with the standard library and assertions enabled. It checks the certificate given the inherited structural restrictions and earlier bounds.

Run from this directory.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB check_rows.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra profiles.cpp -o "$tmp/profiles"
"$tmp/profiles" > "$tmp/data"
python3 -IB replay.py "$tmp/data" | diff -u replay.txt -
```
