# Taking sections after fixing four-set membership

Research draft for independent review, 23 December 2026.

**Conditional result.** Suppose there is a counterexample on at most fifteen points. Use a normalized minimum in that restricted problem and assume the [preceding ceiling of 989](../fourpairs/README.md) and its prerequisites. Its size $m$ is odd. The [exact objective check](replay.txt) gives $m<981$ over $911\le m\le989$. Thus **$m\le979$**, leaving 201 odd sizes from 579 through 979 with the [579-set draft](../six/README.md). This gives no upper bound on unrestricted counterexamples.

## Sections

Use the [pair variables](../fourpairs/README.md#pair-counts) for three disjoint triples $T_1,T_2,T_3$ and a specified four-set $A$. The event that these are exactly the triples is always part of the conditioning. Require $A$ to be present or absent. Let $C$ be the union of one or more prescribed triples, possibly also including $A$ if required present. When $A$ is required present, $C=A$ is also allowed.

Take any fixed set $F$. On $D=C\setminus F$ consider
$$
 \{S\subseteq D : F\cup S\in\mathcal F\}.
$$
Every occupied section contains $D$ by adjoining $C$. The section is union-closed, and the empty trace may be dropped. For $3\le|D|\le6$ apply the previously checked [small rank](../predecessors/README.md#rows-classified-by-predecessor-count) and [six-point](../sixranks/README.md) forms. These are homogeneous, so empty sections contribute zero.

The [selected indices](tags.json) record the block sizes of $A$, the union mask (low three bits for triples, fourth bit for $A$), the eight counts of $F$ in the blocks split by $A$, an absence flag and the index of the rank form. For counts $v$ of $D$, an intersection vector $y$ of $S$ has multiplicity $\prod_i\binom{v_i}{y_i}$. Use the joint probability $Y(F\cup S)$ when $A$ is present and $X(F\cup S)-Y(F\cup S)$ otherwise. Thus the [generator](conditional.py) uses no new variables. Selection used violations at the preceding fractional solution. All six triple patterns remain in the same calculation.

The [mask check](masks.py) constructs actual sets $A,C,F,D$ and lists all nonempty subsets of $D$ to compare every coefficient. There are 4,896 additional inequalities on the presence event and 2,674 on the absence event. The [transport calculation](../transport/README.md) uses 912 for the lower endpoint plus one. The integer certificate has 714,318 linear rows and 7,874 Gram blocks. Discovery used Gurobi on eight threads.

## Replay

Run with C++20 and Python 3.10 or newer. No optimizer is needed.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB masks.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/paired"
g++ -O3 -std=c++20 -Wall -Wextra ../sixranks/rank6.cpp -o "$tmp/ranks"
"$tmp/paired" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB replay.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
```
