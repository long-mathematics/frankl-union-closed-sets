# Joint counts across intermediate sets on fifteen points

Computational research note for independent review, 23 December 2026.

## Scope

Consider the moment relaxation of a **normalized minimum on at most fifteen points** restricted to odd size $1151\le m\le1299$. We assume fifteen distinct columns, an empty row and top row, no singletons or pairs, stable column compression, at least five edges per direction, and the earlier reductions to at most three triples, pairwise disjoint if there are three. In particular this is a conditional calculation. Interpreting it as an upper bound on a minimum requires the previous reductions and previous exclusions above 1,299 separately. No upper bound on the unrestricted minimum follows.

The code uses probabilities in $[0,1]$ of membership events after random relabelling and deletion, with the empty tuple denoting the constant one. We describe the added constraints here. The inherited inequalities and reductions require independent review.

## Smaller supports

Use [Liu's result on nine points](https://hexagonmath.org/pdf/2612.04284v2#page=20) to bound the number of four-sets on nine points by fifteen. For a smaller support the eight-point cap already suffices. The recurrence $c(a,k)\le\lfloor kc(a,k-1)/(k-a)\rfloor$ then bounds the number of four-sets through dimension fifteen by $15,25,39,58,83,116,158$ starting in dimension nine. This follows by summing over the $k$ one-point deletions. The three-triple assumption limits the number of triples on fewer than nine points to two.

At each path of recursive deletions ending on $k\ge5$ points, let $P$ be its probability. Write $N$ for the number of triples on that outcome and $A,B$ for the numbers of unordered disjoint and intersecting pairs of distinct triples. The possible $(N,A,B)$ are
$$
 (0,0,0),(1,0,0),(2,1,0),(2,0,1),(3,3,0).
$$
The six linear inequalities in `rankcross.py` follow by substitution, then multiplying by the path indicator and averaging. The coefficients for intersection size $h$ are $\binom k3\binom3h\binom{k-3}{3-h}/2$. On five points a specified present triple forbids simultaneous presence of all three four-sets omitting one of its elements by the [free-five calculation](../README.md#finding-five-points). This gives the seventh inequality after averaging over the five points and triple. It needs no assumption that an induced family is itself a strict failure.

## Rank moments

For a uniform $r$-set $C$, let $J(C)$ be the largest member inside it. Put $N_a=|\{A\in\mathcal F:A\subseteq C, |A|=a\}|$ and $U_b=|\{B\in\mathcal F:C\subseteq B, |B|=b\}|$. For present $C$ set $d=U_{r+1}$ and $t=N_{r-1}$. A joint second moment matrix of any list of these statistics and indicators is positive semidefinite, since its quadratic forms are expectations of squares.

For $7\le r\le13$, `sandwich.py` uses three groups of coordinates.

* On present $C$, take $N_3,\ldots,N_{r-2}$ and indicators of the individual values of $d$ and positive values of $t$. Use zero on absent $C$.
* On $|J(C)|=k<r$, take $N_a$ for $a=0$ and $3\le a<k$, with only the indicator when $k=0$. Use zero off this class. All inside members lie in $J(C)$. Hence the existing pair counts in a maximum of size $k$ supply the within-class block after multiplying by $\binom rk$. Different classes have zero products.
* Take $U_b$ for $r<b<15$ on all $C$. The products of these upper counts follow by fixing the intersection of their portions outside $C$. The mixed entries count a present $b$-set $B$ with a uniform $r$-subset $C$. Multiply by $\binom{15-r}{b-r}$.

For the last count follow a uniform ordered deletion from the whole ground down to $C$, requiring that the intermediate host of size $b$ be present. A path of successive maximal member sizes must visit $b$ at that time. In each deletion from size $l$ with current maximum size $k$, there are $l-k$ choices leaving the maximum unchanged and $k$ choices invoking the next random deletion inside the maximum. This gives `weight` down to $b$ and `wait` from $b$ to $r$, divided by the two falling factorials counting the respective ordered deletions. The path variables already include the probability of each successive maximum and the local membership tests. The number of possible tested $a$-subsets inside the last maximum is $\binom ka$. The entries for present $C$ can also be read directly from the existing marked counts, recording the positions of its immediate extensions in $B$ and its predecessor class. The verifier retains a principal submatrix and clears denominators. Rank fourteen retains its original interior matrix.

For $6\le r\le13$, `split.py` uses the rank counts $N_3,\ldots,N_{r-1}$ and degree-class indicators on present $C$ with nonnegative weights $d$ or $15-r-d$. With $s=15-r$, the latter weighted rank product equals $s$ times the unweighted product restricted to a uniformly chosen immediate extension being absent. That event has $C$ as the maximum of the enlarged host, giving the $Q(r,1,a,b)$ formula. Subtraction from $s$ times the ordinary product gives the former weight. All these averages include the probability of the indicated event.

The independent count test constructs six explicit union-closed families, evaluates every new matrix entry by direct enumeration, and compares with the formulas. The examples test identities only.

## What the certificate proves

The exact calculation proves infeasibility of the supplied interval relaxation. Subject to the previous fifteen-point reductions, it eliminates all 75 odd sizes from 1,151 through 1,299 at once. With the earlier conditional upper bound of 1,299, this would give **at most 1,149** for the normalized minimum on at most fifteen points. Together with the [561 lower bound](../exchange/README.md) it leaves 295 odd sizes. Neither endpoint is an example.

The inherited model uses the rank and pair inequalities, recursive and marked deletion, the six-pattern reduction, ambient host deletion and interior moments of the December 13–14 working drafts. The earlier mathematical arguments and their separate certificates are not reproduced in this directory. In particular, treating the three-triple classification or the earlier ceiling as a consequence of the present replay would be circular. Assess the new interval separately from those prerequisites. The principal inherited generators can be located as follows.

| Constraints | Code |
|---|---|
| Rank probabilities, caps, local pairs and recursive deletion | `limits.py`, `local.py`, `constraints.py`, `psdm.py` |
| Mark classes and predecessor counts | `marks.py`, `pred.py`, `lifted.py`, `bridge.py` |
| Ambient hosts, interior counts and unions | `probe.py`, `hostcuts.py`, `inside.py`, `unioncuts.py` |
| Assembly and additional moment blocks | `check.py`, `compact.py`, `replay.py` |

MOSEK returned an ill-posed status. An initial attempt to read the weights as an objective bound failed. The supplied proof instead uses just the integer multipliers and Gram vectors as a homogeneous contradiction. No solver status or objective value enters it.

For the generated linear forms $a_i(x)\le0$ and matrix forms $G_j(x)\succeq0$, the weights give
$$
 \sum_i w_i a_i(x)-\sum_j\sum_{v\in D_j}v^T G_j(x)v\le0.
$$
The replay checks nonnegative integer $w_i$ and integer vectors of the required lengths. In the expansion the constant exceeds the sum of the absolute values of all negative nonconstant coefficients, even allowing every variable its entire unit interval. The [exact log](replay.txt) gives the positive margin. Reusing the identical weights with lower endpoint 1,149 fails this margin test. That does not show feasibility.

Use Python 3.10 or newer with assertions enabled. The [direct count test](test_middle.py) is separate from the replay and uses only the standard library.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
python3 -IB test_middle.py | diff -u check-middle.txt -
```
