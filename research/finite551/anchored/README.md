# Fixing part of a trace before counting ranks

Research draft for independent review, 23 December 2026.

**Conditional result.** Assume the [rank calculation](../rankbounds/README.md) and its prerequisites for a normalized minimum among counterexamples on at most fifteen points. Its size is odd and at most 1,027. Over $975\le m\le1027$ the [integer certificate](replay.txt) gives $m<1016.011$. Thus the conditional ceiling is **1,015**. Combined with the [579-set draft](../six/README.md), this leaves 219 odd sizes in this restricted problem. The ceiling does not apply to arbitrary counterexamples.

## Sections with a required subset

Take a present $a$-set $C$, $5\le a\le14$, and an exterior set $E$ disjoint from it. Fix $D\subset C$ of size $f$ and look at
$$
 \{A\subseteq C\setminus D : E\cup D\cup A\in\mathcal F\}.
$$
This family is union-closed. Whenever it is occupied, $C\setminus D$ occurs by adjoining $C$. Ignore the empty trace. On three to five remaining points apply the [enumerated inequalities](../predecessors/README.md#rows-classified-by-predecessor-count). On six or more apply the [rank inequalities](../rankbounds/README.md#from-the-rank-formula-to-linear-inequalities). Both have the form $\sum_{h=1}^{a-f}v_h n_h\le0$, with $n_h$ the number of traces of size $h$.

Sum over all $D$. A row with exterior $E$ and $j$ points of $C$ contributes
$$
 \mathbf1_{j>f}\binom jf v_{j-f},
$$
interpreting the contribution as zero when $j\le f$. The calculation conditions on two different statistics of $C$.

* For **299 inequalities**, fix the number of immediate predecessors and average over exterior sets of a given size. The coefficient of the corresponding probability indexed by 321 includes $\binom aj$ as in the previous rank calculation. Here $f\ge1$.
* For **2,361 inequalities**, fix the number $d$ of one-point extensions. Classify $E$ by the number $t$ of these addable points and the number $i$ of other exterior points. Sum over all such $E$. The [existing function Yentry](../middle/bands.py) gives the expected counts at each $j$. Below $j=a$ the probability indexed by 320 has multiplicity $\binom dt\binom{15-a-d}i\binom aj$. At $j=a$ and $i=0$ all choices occur by closure. For $i>0$ the joint probabilities indexed by 306 or 308 already include the exterior classification under a uniform exterior of size $i+t$, so the factor is $\binom{15-a}{i+t}$. For $i=1,t=0$ the section is empty. In this system we also allow $f=0$.

The code uses joint probabilities, so no division by a class probability is needed. The [generator](shifted.py) reconstructs forms from the [selected indices](shift.json). Discovery used violations at two earlier fractional solutions. The [count check](counts.py) reconstructs every coefficient by choosing $D$ first, then choosing $j-f$ of the other points. It checks the whole multiset, including the different normalizations at the top.

## Verification

As in the [rank calculation](../rankbounds/README.md), the replay checks each rank line against the formula and tests the smaller profiles by enumeration. The [transport estimate](../transport/README.md) uses 976 for the new lower endpoint plus one. There are 628,413 linear inequalities and 7,874 Gram blocks. Discovery used Gurobi on eight threads. The [integer objective check](../planes/README.md#exact-bound) uses scale $10^{40}$ and needs no optimizer.

Run here with C++20 and Python 3.10 or newer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB counts.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/profiles"
"$tmp/profiles" > "$tmp/data"
python3 -IB replay.py "$tmp/data" | diff -u replay.txt -
```
