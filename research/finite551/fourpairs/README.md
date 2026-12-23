# Conditioning the three-triple case on a four-set

Research draft for independent review, 23 December 2026.

**Conditional result.** Assume the [preceding ceiling](../sixranks/README.md) and its prerequisites for a normalized minimum among counterexamples on at most fifteen points. The size is odd and at most 999. On the interval $901\le m\le999$ the [integer certificate](replay.txt) gives $m<991$. Thus **$m\le989$**, leaving 206 odd sizes from 579 through 989 with the [579-set draft](../six/README.md). This ceiling only concerns the restricted minimum.

## Pair counts

Retain all six [triple patterns](../predecessors/README.md#one-relaxation-for-all-six-triple-layers). Introduce the following extra variables only on the event $H$ that the triples are exactly three disjoint sets. Order those triples uniformly, then label within them and on the six remaining points uniformly. These give four blocks of sizes $D=(3,3,3,6)$. Use joint probabilities throughout, including the factor $\Pr(H)$.

Fix a four-set $A$ with block sizes $a$. For any $B$ write $h,j$ for its block sizes inside and outside $A$, and $b=h+j$. Use the existing $X(B)=\Pr(H,B\in\mathcal F)$ and set
$$
 Y(B)=\Pr(H,A\in\mathcal F,B\in\mathcal F),\qquad Z(B)=X(B)-Y(B).
$$
Index 382 records the four triples of numbers $(a_i,b_i,h_i)$, sorting the first three together. If $|B|=4$ exchange $A,B$ when this gives a smaller key. These identifications preserve probability by symmetry. For $B=A$, the full set or any union of the prescribed triples including the empty union, substitute $X(A)$ for $Y(B)$. All other $B$ of size at most three have $Y(B)=0$.

The [generator](flag4.py) uses the following constraints.

* Bound $Y$ by $X(A)$ and $X(B)$, and $Z$ by $\Pr(H)-X(A)$. The variable bounds give nonnegativity of $Y$. Adjoining $A$ cannot decrease $Y$. Adjoining any prescribed triple cannot decrease either $Y$ or $Z$.
* Fix the actual exterior $B\setminus A$ and condition on $A$ present. The occupied section on $A$ contains its full trace. Apply the [four-point inequalities](../predecessors/README.md#rows-classified-by-predecessor-count) to ranks one through four. Here $h$ has multiplicity $\prod_i\binom{a_i}{h_i}$.
* Sum over $B$ separately for $Y$ and $Z$. Multiply the previous multiplicity by $\prod_i\binom{D_i-a_i}{j_i}$. In each event impose the size bounds, at least twelve coatoms, at most 68 four-sets and the inherited deficit inequality $165-10N_{14}+\sum_s(2s-15)N_s\le0$ with $N_s$ the rank counts before averaging. In each of the eight parts of the blocks cut by $A$, add up the strict degree bounds. For a part of size $d$, each row with $u$ points there contributes $2u-d$ and the total is at most $-d$.

## Coupling to the other counts

Multiply by the number of choices for $A$, namely $\prod_i\binom{D_i}{a_i}$ times the number of distinct permutations of its first three counts. The number $t$ of immediate predecessors of $A$ is one when some $a_i=3$ for $i\le3$ and zero otherwise. For $s=|B|$ between 3 and 14 and $l=|A\cap B|$, excluding $A=B$, the sum of these expected ordered pair counts at fixed $t,s,l$ is at most
$$
 \binom{15}4\binom4l\binom{11}{s-l} x_{321,4,s,l,t}.
$$
The right side counts the same pairs over all triple patterns. Also group by the orbit of $B$ alone for $s\ge4$. Each such present $B$ has at most 68 present choices of $A$ and at most the [rank cap](../middle/limits.py) for four-sets on $s$ points when requiring $A\subseteq B$. Multiply each limit by the expected count of such $B$ on $H$.

## Checks

The [mask test](check_pair.py) constructs an 810-member union-closed test family with all ten orbits of four-sets represented. It counts the labelled pairs directly, checking the rank counts and part degrees on all twenty events. The test omits the deficit and strict degree assertions since this example is not a counterexample. The index 321 inequalities hold with equality in this example.

Discovery used Gurobi on eight threads. The [integer objective check](../planes/README.md#exact-bound) uses 706,748 linear inequalities including 67,878 new ones and 7,874 Gram blocks. The [transport estimate](../transport/README.md) uses 902. Use Python 3.10 or newer and C++20. The replay needs no optimizer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB check_pair.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/paired"
g++ -O3 -std=c++20 -Wall -Wextra ../sixranks/rank6.cpp -o "$tmp/ranks"
"$tmp/paired" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB replay.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
```
