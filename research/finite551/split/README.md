# Splitting the fifteen-point calculation by the triple layer

Computer-assisted research draft for independent review, 23 December 2026.

**Conditional result.** If there is a strict counterexample on at most fifteen points, take one of minimum size in that class and normalize as in the [preceding calculation](../labelled/README.md). Under its hypotheses **the minimum has at most 941 members**. With the [579-member lower bound](../six/README.md) there are 182 odd sizes left. This upper bound concerns only that restricted minimum.

## A discrete choice

The preceding ceiling is 955, so it suffices to treat $875\le m\le955$. Write $H$ for the event that the triples are exactly three disjoint triples and $P=\Pr(H)$. This is the [triple-type coordinate](../predecessors/README.md#one-relaxation-for-all-six-triple-layers) for the empty row of type 3. The random labelling of any one family preserves its triple type. Thus $P$ is either zero or one even though the relaxation permits intermediate values.

| Case | Objective bounded above | Linear inequalities | Certified upper bound |
|---|---|---:|---:|
| $P=0$ | $m-300P$ | 638,870 | $<941.385$ |
| $P=1$ | $m+120(P-1)$ | 767,491 | $<941$ |

Each objective equals $m$ in its own case. The three-disjoint-triples case alone gives $m\le939$. Both [integer bounds](replay.txt) are below 943, and $m$ is odd. The first uses the [six-point rank calculation](../sixranks/README.md) on the new interval. The second uses the [labelled calculation](../labelled/README.md) with another 480 labelled squares, 33 triangle inequalities, and the following two additions. Each branch retains 7,874 Gram blocks.

## Centering the incidence counts

For $k=1,2,3$ write $n=\binom{15}k$. For each $k$-set $C$ and $3\le a\le14$ put
$$
 T_a(C)=n N_a(C)-\binom ak N_a ,
$$
where $N_a$ is the total number of members of size $a$ and $N_a(C)$ counts those containing $C$. The sum of $T_a(C)$ over $C$ is zero. Keep the same real coefficients $w_a$ across all six triple types. On $H$ use the vector $S_C$ of [four-set counts and a constant](../labelled/README.md#through-a-common-subset). On every other type take $S_C=(1)$. Allow $u$ to depend on the triple type and on the profile of $C$ under its block symmetries. Each of the 89 new inequalities is
$$
 -\mathbb E\sum_C\left(\sum_a w_a T_a(C)+ u^\mathsf{T} S_C\right)^2\le0 .
$$

To recover the entries in [the generator](centered.py), write $G_{ab}=\mathbb E\sum_C N_a(C)N_b(C)$. The new entry is
$$
 n^2G_{ab}-n\binom ak\binom bk\mathbb E[N_aN_b].
$$
Both terms use the ordered pair counts by intersection size. On $H$ multiply the old mixed entries by $n$, then subtract the contribution of $\binom ak N_a$. For a profile with $q$ possible positions of $C$ and a group with $g$ four-sets per position, this subtraction is
$qg\binom ak\mathbb E[1_H1_{\{A\in\mathcal F\}}N_a]$
for a representative $A$. Sum over all choices of the second row of size $a$ using the [joint coordinates](../fourpairs/README.md#pair-counts). For the constant term set $g=1$ and omit the four-set indicator.

For another triple type and a representative $C$ with block counts $c$ in blocks of sizes $D$, the number of positions of a row with block counts $b$ containing $C$ is $\prod_i\binom{D_i-c_i}{b_i-c_i}$, zero if some $b_i<c_i$. The total number with counts $b$ is $\prod_i\binom{D_i}{b_i}$. Apply the same centering to these counts, multiply by the number of positions of $C$ in its profile and use the joint type and membership probability for $b$. Distinct type and profile indicators for a given $C$ have zero product.

## Four-sets outside the three-triple case

For $t=0,1$ consider present four-sets $A$ with exactly $t$ immediate predecessors. From their expected number subtract the contribution on $H$, where $t=1$ precisely when $A$ contains a triple. Call the result $R$. Likewise let $B_{ij}$ count in expectation the remaining ordered pairs of such an $A$ and a member $B$ with $|A\cap B|=i$, $|B\setminus A|=j$. The [implementation](remainder.py) subtracts the joint counts on $H$ from the [predecessor counts](../predecessors/README.md#rows-classified-by-predecessor-count), with multiplicity $1365\binom4i\binom{11}j$ for the latter. Membership of the empty set, full set and $A$ is known. Singletons and pairs are absent.

For the remaining anchors $R\ge0$ and $B_{ij}\le\binom4i\binom{11}jR$. Apply the [size, coatom, four-set, deficit and degree inequalities](../fourpairs/README.md#pair-counts) to these counts, using the two parts $A$ and its complement. There are at most two triples outside $H$, so $\sum_{i+j=3} B_{ij}\le2R$.

For each fixed exterior size $j$ apply the four-point section inequalities including the predecessor constraints. The normalized entries are scaled by $12\binom{11}j$, giving $12B_{ij}/\binom4i$. Finally for $1\le j\le10$ use
$$
 (11-j)B_{ij}\le j B_{i,j+1}+\binom4i\binom{11}{j+1}R .
$$
Count additions outside $A$. For each possible host at level $j+1$ at most one predecessor is present if the host is absent, since two would generate the host. A present host allows all $j+1$ predecessors.

## Replay

Discovery used Gurobi 14 with six threads for the first case and eight for the second. The exact [objective check](../planes/README.md#exact-bound) uses no optimizer. Run separately from this directory with Python 3.10 or newer and C++20. The three small tests compare formulas against direct counts on example families. The last command verifies both certificates. The inherited mathematical reductions remain prerequisites.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB ctest.py
python3 -IB cother.py
python3 -IB remtest.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/paired"
g++ -O3 -std=c++20 -Wall -Wextra ../sixranks/rank6.cpp -o "$tmp/ranks"
"$tmp/paired" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB replay.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
```
