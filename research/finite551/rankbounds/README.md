# Rank counts on occupied sections

Computer-assisted research draft for independent review, 23 December 2026.

**Conditional result.** Assume the [previous ceiling of 1,035](../fibres6/README.md) and its hypotheses for a normalized minimum among counterexamples on at most fifteen points. Also assume the [rank distribution theorem for prescribed union size](../../../tensor/decision-trees/ranks/README.md#1-three-sharp-bounds). On $985\le m\le1035$ the [integer replay](replay.txt) gives $m<1027.926$. Oddness now gives a ceiling of **1,027**. The [579-set draft](../six/README.md) leaves 225 odd sizes in this restricted problem. There is no corresponding upper bound on unrestricted counterexamples.

## From the rank formula to linear inequalities

Use [the predecessor classes](../predecessors/README.md#rows-classified-by-predecessor-count). Fix a member $C$ of size $6\le a\le14$ with $t$ immediate predecessors. Fix the exterior part $E$ of a row and count its possible nonempty traces on $C$ by $n_h$ at rank $h$. This trace family is union-closed, since the union has the same exterior. If occupied it contains $C$ by adjoining $C$. If no nonempty trace occurs, every count is zero.

In an occupied section put $x=\sum_{h=1}^a n_h$, $y=\sum_{h=1}^b n_h$ for $1\le b\le a-2$. Include the empty trace, whether or not it occurred. This gives a family of $x+1$ traces of union size $a$, of which $y+1$ have size at most $b$. By the cited theorem, set
$$
 n=x+\mathbf1_{x\ge 2^{a-1}},\qquad k=\lceil\log_2 n\rceil.
$$
Then
$$
 y\le \binom{k}{b}+\#\{0\le z<n:\operatorname{popcount}(z)>k-b\}-1.
$$
The [generator](lowerhull.py) takes the upper concave envelope of these bounds at integer $x=1,\dots,2^a-1$. For each retained line $D y\le L x+c$, impose
$$
 \sum_{h=1}^a (D\mathbf1_{h\le b}-L)n_h-c n_a\le0 .
$$
This includes empty sections by homogeneity. Average over relabellings, multiplying by the indicator of the specified predecessor class. The expected count at rank $h$ becomes $\binom ah P(j,h)$ in the notation of the predecessor calculation, where $j=|E|$. We omit lines of slope zero and one.

## Verification

The generator accumulates a histogram of binary weights. The verifier checks all lines by an independent evaluation of the formula. Partition $z<n$ at the highest bit where $z$ differs from $n$. Above that bit the ones are fixed and the lower bits contribute a binomial count. These tests check the reduction to linear inequalities, assuming the rank theorem.

The 22,272 additional inequalities give 625,753 linear rows in all. The 7,874 Gram blocks use additional directions from the previous solution. The [transport calculation](../transport/README.md) now uses 986 in place of 962 for the new lower endpoint plus one. Discovery used Gurobi on eight threads. The [integer objective check](../planes/README.md#exact-bound) uses scale $10^{40}$. Run here with C++20 and Python 3.10 or newer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/profiles"
"$tmp/profiles" > "$tmp/data"
python3 -IB replay.py "$tmp/data" | diff -u replay.txt -
```
