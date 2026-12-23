# Marking the exterior extensions of a triple

Research draft for independent review, 23 December 2026.

**Conditional result.** For a normalized size minimum among counterexamples on at most fifteen points, assume the [previous ceiling of 971](../pairgrams/README.md) and its prerequisites. On $875\le m\le971$ the [integer replay](replay.txt) gives $m<965$. Oddness gives **$m\le963$**, leaving 193 odd sizes with the [579-set draft](../six/README.md). This ceiling applies only to the restricted minimum.

## Counting a marked point

Use the [four-set coordinates](../fourpairs/README.md#pair-counts) on the event $H$ that the triples are exactly three disjoint sets. Order these uniformly as $T,B,C$. The remaining six points form the exterior. All probabilities below include the factor $\Pr(H)$ unless stated otherwise.

Count choices of a present triple $T$, a present row $R$ of size $s$ meeting it in $j$ points, and one point $x$ outside $T$. Fix the indicators $e=[x\in R]$ and $z=[T\cup\{x\}\in\mathcal F]$. We call $x$ addable when $z=1$.

On $H$, for each block profile $b$ of $R$ use three times its multiplicity, allowing each triple to be first. In each block outside $T$ multiply by the number of choices of $x$ with the specified $e$. For each such choice the probability for $z=1$ is the pair variable $Y$ for $T\cup\{x\}$ and $R$. For $z=0$ use $X(R)-Y$.

This count is at most the count across all six types. To obtain the latter, choose a uniform triple from the 455 positions and let $D$ count its addable points among all twelve others. Let $t$ count addable points of $R$ outside the triple, and put $i=s-j-t$. The existing function `Yentry(3,3,D,i,t,j)` counts rows of this profile in expectation, including the event that the chosen triple is present with this $D$. The case $i=1,t=0$ is impossible by union with the triple. Multiply this entry by 455 and by the appropriate number of positions
$$
 m_{11}=t,\qquad m_{01}=D-t,\qquad m_{10}=i,\qquad m_{00}=12-D-i
$$
and sum over $D,t$. This gives the inequalities in `markmom`.

## Splitting the six exterior points

Let $W$ consist of the addable **exterior** points, $d=|W|$. Relabel uniformly within the five blocks $T,B,C,W,E\setminus W$, where $E$ is the exterior. The 3,360 variables of index 384 record the joint probability $Z_d(j,b,c,t,u)$ of $H$, this value of $d$ and membership of a specified row with these five counts. Here $t$ counts only points in $W$. Exchange $b,c$ freely. The empty row gives the event mass.

For fixed $j,b,c$ and exterior size $r$, take the sum
$$
 \sum_{t+u=r,\ d=0,\ldots,6}\binom dt\binom{6-d}u
 Z_d(j,b,c,t,u)\,(1,t,d-t)
 =\binom6r\big(X(R),rY_{\rm in},(6-r)Y_{\rm out}\big).
$$
On the right, use a specified row with these counts before splitting the exterior. The two pair variables use a specified exterior point inside or outside the row, respectively. Omit terms with zero multiplier. Both sides count rows, then rows marked by one addable exterior point inside or outside.

Within each $d$ impose the [single-row conditions](../predecessors/README.md) for the empty, small and full rows, event bounds, closure under the three triples, the immediate predecessor inequality and the two three-point trace inequalities. If a row contains $T$, adjoining any point of $W$ preserves membership. Adjoining a single exterior point outside $W$ to $T$ itself gives an absent row. The [common conditions](../fourpairs/flag4.py) bound size, coatoms, four-sets, total deficit and the sums of degrees in each of the five blocks.

Finally fix the exterior trace and a trace on one triple. Vary either $B,C$ or $T,B$. These sections are union-closed and stable under adjoining each varying triple, even after conditioning on $d$, since that condition selects whole families. Apply the 42 [six-point inequalities](../fibres6/README.md), weighting counts $a,b$ on the varying triples by $\binom3a\binom3b$. This adds 28,224 inequalities.

The [labelled test](markextra.py) compares the counts and block degree sums with direct enumeration on examples covering all seven values of $d$. These examples test identities and section inequalities. They need not satisfy strict frequency bounds. We also use 66 [rank directions](fg15.json) and 1,258 [event directions](ev15.json) by the [preceding Gram argument](../pairgrams/README.md).

## Replay

The certificate uses 763,807 linear rows and the original 7,874 Gram blocks. The [transport argument](../transport/README.md) uses 876. Discovery used Gurobi on eight threads. The [integer objective check](../planes/README.md#exact-bound) needs no optimizer. Run with C++20 and Python 3.10 or newer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB markextra.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/paired"
g++ -O3 -std=c++20 -Wall -Wextra ../sixranks/rank6.cpp -o "$tmp/ranks"
"$tmp/paired" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB replay.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
```
