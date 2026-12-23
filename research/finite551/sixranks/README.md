# Six free coordinates inside a section

Research draft for independent review, 23 December 2026.

**Conditional result.** Consider a normalized minimum among counterexamples on at most fifteen points, assuming the [previous ceiling](../anchored/README.md) and its prerequisites. The size $m$ is odd and at most 1,015. On the interval $955\le m\le1015$ the [exact objective bound](replay.txt) gives $m<1000.057$. Thus **$m\le999$**. Together with the [579-set draft](../six/README.md), this leaves 211 odd sizes in the restricted problem. There is no upper bound here on the size of an unrestricted counterexample.

## Enumerating the sections

Take a present $a$-set $C$ with $6\le a\le14$. Fix an exterior set $E$ disjoint from $C$ and an $f$-set $D\subset C$ with $f=a-6$. Consider
$$
 \{B\subseteq C\setminus D:E\cup D\cup B\in\mathcal F\}.
$$
When occupied it contains the full six-point trace, by adjoining $C$. Discard the empty trace. What remains is union-closed. Write $n_h$ for its rank counts, $1\le h\le6$. An unoccupied section gives the zero vector.

The [enumerator](rank6.cpp) starts with the full mask and processes ranks five through one in descending order. Within each rank branch on the first remaining mask $i$ included, with a final branch omitting the remaining rank. After including $i$, keep a later candidate $j$ only if $i\cup j$ is already selected. Indeed, this union is $i$ or has strictly larger rank than $i$. Thus the restriction preserves every closed completion and checks every pair by the time both members are included. The table `allowed` reads the selected masks in eight groups of eight to implement this test.

Just before rank three, keep the least prefix under the 720 coordinate permutations. Relabelling gives bijections of completions preserving all rank counts. Multiply the number of completions by the orbit size of the prefix to count labelled sections. To collect distinct profiles, encode ranks one through five in mixed radix with bases $1+\binom6h$ and append the fixed final count one on output.

This gives 75,965,474,236 labelled sections and 11,981 distinct profiles. The [checker](replay.py) evaluates each of the [87 integer forms](facet6.json) on every profile to prove $\sum_h v_h n_h\le0$. No completeness assumption on the list of inequalities is needed.

## Transferring the inequalities

For fixed $C,E$, sum over $D$. A row with exterior $E$ and $j$ points in $C$ contributes zero for $j\le f$, and otherwise contributes $\binom jf v_{j-f}$. Average in the same [two classes](../anchored/README.md#sections-with-a-required-subset) as before, indexed by the predecessor count (321) or the number of one-point extensions and exterior composition (320). Both allow $f=0$ here.

The [generator](fullsix.py) adds 8,059 such inequalities and 1,771 further instances of the earlier anchored inequalities. The [selected indices](extra.json) were chosen using earlier fractional solutions. The [coefficient check](counts.py) counts by choosing $D$ first, using $\binom af\binom{a-f}{j-f}=\binom aj\binom jf$, and compares the full multiset. The updated [join](links.json) and [harmonic](rays.json) lists use the previous constructions. The [transport bound](../transport/README.md) uses 956 for the lower endpoint plus one.

## Replay

Discovery used Gurobi on eight threads. The [integer check](../planes/README.md#exact-bound) uses scale $10^{40}$, 638,870 linear inequalities and 29,119 integer vectors in 7,874 Gram blocks. Run here with C++20 and Python 3.10 or newer. The replay needs no optimizer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB counts.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/paired"
g++ -O3 -std=c++20 -Wall -Wextra rank6.cpp -o "$tmp/ranks"
"$tmp/paired" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB replay.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
```
