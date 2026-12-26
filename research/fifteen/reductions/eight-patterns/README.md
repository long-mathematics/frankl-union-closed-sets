# Excluding four disjoint triples by coupling block and rank counts

Computer-assisted research draft for independent review, 13 December 2026

Suppose a strict counterexample to Frankl's conjecture exists on at most fifteen points. Minimize the number of members within that class and use the [stable normalization](../../../finite203/companions/Frankl-centers.md). Let $N_j$ count members of size $j$, and let $m$ count all members, including the empty set.

**Proposed result.** The normalized minimum has at most **three triples** and **68 four-sets**. Its size is odd with $401\le m\le1499$. There are eight possible triple patterns up to relabeling.

| Triples | Patterns | Upper bound on $m$ | Upper bound on $N_4$ |
|---:|---|---:|---:|
| 0 | Empty layer | 1,379 | 67 |
| 1 | A single triple | 1,489 | 67 |
| 2 | Disjoint, one common point or two common points | 1,495 | 68 |
| 3 | Three disjoint, or either intersecting pair and a disjoint triple | 1,499 | 68 |

The [401-member argument](../../../finite401/README.md) supplies the lower bound. For an intersecting pair the [previous lower bounds](../intersecting-triples/README.md) of 467 or 551 apply for one or two common points respectively. The zero-triple ceiling comes from the [extension and partner proof](../extension-partners/README.md). The table gives necessary conditions only.

## 1. The last four-triple pattern

By the [nine-pattern reduction](../nine-patterns/README.md), the only remaining way to have four triples is a disjoint layer $T_1,\ldots,T_4$. Assume it occurs. Each block uses three points. Write $R$ for the other three points. The earlier proof gives $N_4\le69$ and $m\le1511$. By the [disjoint-triples proof](../disjoint-triples/README.md) we have $m\ge467$. Thus one test on $[467,1511]$ suffices.

Write $x_S$ for the membership indicator. Relabel uniformly within each block and within $R$, and permute the four blocks uniformly. Set $X(S)=E x_S$ and $Q(A,S)=E x_A x_S$. Membership is determined in this average by the sorted four block sizes followed by the count on $R$. For joint membership, use the sorted list of triples
$$
 (|A\cap T_j|,|S\cap T_j|,|A\cap S\cap T_j|)
$$
followed by the same data on $R$. These classify ordered pairs up to the group, as they recover all four region sizes within each block. Exchange the entire two arguments if necessary to give the smaller of the two keys. Fix membership to one on the empty set, all unions of the $T_j$ and the full ground $V$. Fix it to zero on every other set of size at most three.

### Inequalities before averaging

Use strict failure $2d_i-m\le-1$ for every point of degree $d_i$, the stated size and four-set bounds, and $N_{14}\ge12$. As in §1 of the disjoint-triples proof, all eight traces on $T_1$ occur over a common exterior that contains the other three triples. For each trace require at least one of the eight possible choices on $R$. Use the five local inequalities from that section on each individual triple. The checker verifies these on all 90 occupied fibres. Joining a row with a prescribed triple preserves membership.

Here are two further inequalities. Write $C_i=V\setminus\{i\}$. By [normalization and the edge bound](../../../finite203/companions/Frankl-centers.md), a center is exactly a point $i$ with $C_i$ absent, and each center can be assigned a distinct leaf whose column is strictly below its own. No point belonging to a triple can be a leaf. A superior would belong to the same triple, but the singleton trace lemma gives a member containing the point and missing its proposed superior.

All chosen leaves are therefore in $R$. At least five members contain each center without its chosen leaf, since the five upper endpoints of the edges in the center direction have this property. Thus each chosen leaf has degree at most $(m-1)/2-5$, giving
$$
 \sum_{j\in R}(2d_j-m)+3+10(15-N_{14})\le0.
$$
Also, for a member $S$, each center outside $S$ requires a distinct missing leaf. In particular, for $I=(V\setminus R)\setminus S$,
$$
 (|I|-|R\setminus S|)x_S\le\sum_{i\in I}x_{C_i}.
$$
This holds trivially when $S$ is absent.

### Conditioning on an anchor

For each unfixed anchor $A$ of rank four, five or six, multiply the inequalities by $x_A$ and $1-x_A$ separately and average. The checker uses representatives and may omit redundant tests. Include the elementary joint probability bounds, and $Q(A,S)\le Q(A,A\cup S)$ and $Q(A,S)\le Q(A\cup S,S)$ where retained. There are 10, 13 and 15 unfixed anchor orbits in the respective ranks.

When $A$ is present, in a fixed fibre with exterior disjoint from $A$ let $n_i$ count traces of size $i$ inside $A$ and $a=|A|$. Then
$$
 (a-i)n_i\le i n_{i+1}+\binom{a}{i+1} n_a\quad(1\le i<a).
$$
Every occupied fibre contains the full trace. Each host of size $i+1$ contains at most one present $i$-trace unless the host itself is present, by union closure. Counting incidences proves the inequality, which we average after multiplication by $x_A$.

## 2. Coupling to recursive deletion

Separately consider the rank probabilities $P(a,b,h)$, averaging over **all** permutations of the fifteen points. These are the root variables in the [recursive deletion calculation](../../../finite203/companions/Frankl-deletion.md), with the [normalized bounds](../../../finite203/companions/Frankl-normalized-upper.md), [marked deletion](../marked-deletion/README.md) and [marked intervals](../marked-intervals/README.md). The generator `rankrows` takes the linear rows of the four-set calculation in the nine-pattern proof with endpoints 467 and 1,511, omitting the additional triple cap and the semidefinite blocks.

Both averages refer to the same family. For each rank $a\in\{0,3,4,5,6\}$, take one representative $A$ from every orbit in that rank except those fixed absent. Include the forced orbit of two-triple unions in rank six. If $o_A$ is the orbit size, the double count is
$$
 \sum_A o_A \sum_{|S|=b,\ |S\cap A|=h} Q(A,S)
 =\binom{15}{a}\binom{a}{h}\binom{15-a}{b-h}P(a,b,h).
$$
Both sides count the same ordered pairs of members. In particular the coefficient on the right counts **all candidate pairs**, even when some are forbidden on the left. For fixed-present $A$ use $Q(A,S)=X(S)$. Disjointness gives $P(3,3,1)=P(3,3,2)=0$.

The verifier reconstructs these identities in `links`, checks orbit coverage against all 32,768 sets, and writes equalities as two inequalities. It removes duplicate rows. All expressions have right hand side zero. The integer certificate uses 983,608 positive multipliers on 1,068,084 distinct rows. The constant after summation is 99,999,999,999,906,170. All variables lie in the unit interval. Summing the negative coefficients gives a worst contribution of $-2,189,122,791$, leaving **99,999,997,810,783,379** strictly positive. This contradiction excludes the last four-triple pattern.

## 3. Consequences for the size and four-set bounds

Apply §3 of the nine-pattern argument, first with the triple cap three. The previous ceiling 1,511 justifies the first interval for every size large enough to need testing. Apply the same argument on a shorter interval using the resulting ceiling. The last two lines are separate refinements for fewer triples. In each line sizes below the interval already satisfy the conclusion. The two retained aggregate inequalities were proved on intervals containing each one used here.

| Triple cap | Interval | Floor of rational upper bound | Odd ceiling |
|---:|---:|---:|---:|
| 3 | 1,491–1,535 | 1,504 | 1,503 |
| 3 | 1,499–1,503 | 1,500 | 1,499 |
| 2 | 1,491–1,503 | 1,495 | 1,495 |
| 1 | 1,481–1,497 | 1,490 | 1,489 |

The four-set certificate in the nine-pattern calculation ends with $455X_3-4\le0$ using average rank-three membership $X_3$. Its scaled multiplier is $w=17126602485695203328/37252902984619140625$. Thus replacing four by $t$ improves that upper bound by $(4-t)w$ without reoptimizing. At $t=3$ the new bound is below 68.884, and at $t=1$ it is below 67.964. The replay gives all exact fractions.

This leaves 550 odd sizes in the outer interval from 401 to 1,499. The eight patterns are classes of possible families. The proof does not settle the sixteen-element bound.

## 4. Replay

From this directory, use Python 3.10 or later with assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
~~~

The optional argument `4` runs the four programs concurrently. The [expected output](replay.txt) includes a diagnostic check of 478 coupling rows on two explicit union-closed families. The diagnostic uses direct counts of ordered pairs and multinomial orbit sizes. Its examples have frequent points. It tests only the identities.

Gurobi and MOSEK were used for discovery. The replay needs only the Python standard library. The mathematical inputs from the cited proofs, the derivation and the implementation require independent review. This is an AI-assisted research draft.
