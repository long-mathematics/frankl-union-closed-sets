# Minimal full bases and repeated points at equality

29 December 2026 · [Preceding reduction](partners.md) · [Replacement tables and replay](split_classes.py)

Assume the normalized smallest strict counterexample has exactly three tight points and equality at thirty. Use the [nine defective bases](thirty.md) and the classes $X_J,Y_i$ of [the preceding note](partners.md). All signs below count nonempty rows only. Each of the three marks starts at zero and each exterior point at most $-2$.

We give two restrictions. The first applies regardless of ground size and parity. The second shows that **if only two points remain outside the seven exterior classes and the three marks, the three $Y_i$ together need at least five distinct local incidence patterns**. In particular at least nine exterior points then have degree $h-1$. Both statements concern the surviving equality profile only.

## A prohibition on pairs of minimal full bases

Write $U$ for the union of the six bases $A_i,S_i$. For each point $x$ let $m(x)$ count its occurrences on the six bases. Let $B,C$ be distinct inclusion-minimal members of the family of nonempty full bases. Put $I(D)=\{i:S_i\subseteq D\}$.

The following conditions cannot all hold.

* No $A_i$ is contained in $B$.
* $I(B),I(C)$ are disjoint proper subsets of the three indices.
* $U\subseteq B\cup C$, and each $x$ with $m(x)>4$ belongs to both $B,C$.

Indeed choose distinct marks $b,c$ outside $I(B),I(C)$ respectively, possible by disjointness. Call the third mark $d$. Delete the four traces containing $b$ at $B$ and the four containing $c$ at $C$. Add the singleton trace $b$ at each $A$. At each $S_i$ add the doubleton $\{i,e_i\}$ where $e_i$ is the first of $c,d,b$ different from $i$ and avoiding $b$ for $i\in I(B)$ and $c$ for $i\in I(C)$. This choice exists by disjointness and the choices of $b,c$.

For an output at $B$ or $C$ the only possible full input is the output base itself. No $H_i$ can be below either, since it has a proper full partner below it. The other inputs avoid the deleted mark by construction. Outputs at an $A$ use only $A$ inputs, and those at an $S_i$ use only that base since no $A$ lies below $H_i$ and $S_j$ is excluded for $j\ne i$. Outputs at $H_i$ still require an input $S_i$ or $H_i$, which supplies mark $i$. This proves closure.

Write $n_t$ for the number of extra choices $e_i=t$. Only $i=d$ can be forced to use $b$ (when $i=c$, $d$ is allowed), so $n_b\le1$. Each $n_t\le2$. The changes in signs at $b,c,d$ are respectively
$$
3-1+2n_b-4,\qquad -3-1+2n_c-4,\qquad -3-1+2n_d.
$$
All are nonpositive. Each exterior degree changes by $m(x)-4\mathbf1_{x\in B}-4\mathbf1_{x\in C}\le0$. Since the family loses two rows, each exterior sign increases by at most two. Adjoining the empty row contradicts minimality.

## Two remaining points

Let $Y=Y_1\cup Y_2\cup Y_3$ and suppose just $z,w$ remain. As in [Section 3](partners.md#3-three-more-classes), $N$ is even. Each $A$ contains $Y$ and misses all $X$ points. It cannot contain both $z,w$, since then it would contain an $S_i$. Thus the three $A$ bases are $Y,Y+z,Y+w$. Each $S_i$ must avoid being contained in any of them, so it is $Y_i\cup\{z,w\}$. In particular $U=Y\cup\{z,w\}$.

Count patterns on $Y$ using membership in **all bases contained in $U$ and the three $H_i$**. Each $Y_i$ contributes at least one pattern, distinct across indices. If there are only three, compress each class to one symbol for describing the bases inside $U$. The proof of [Section 4](partners.md#4-excluding-the-smallest-allocation-of-remaining-points) applies unchanged. Every union inside $U$ is a union of whole classes and each point has the degree change of its class. No points are identified in the actual family.

Suppose there are four. Relabel so $Y_3$ splits into two patterns. Use bits $1,2$ for $Y_1,Y_2$, bits $4,8$ for the two parts of $Y_3$, and $16,32$ for $z,w$. Each $H_i$ contains $S_i$ but no other $S_j$, so bits 1 and 2 occur only in their respective $H$ bases. A $Y_i$ point occurs in one or three $H$ bases. Indeed its winning equation is $4f+4+2c=2$, where $f$ is its sign sum over full bases and $c$ over the three $H$ bases. Hence $f=1-\#H$ is even. At most one of bits 4 and 8 can occur in all three, by $S_3\not\subseteq H_1$.

A full base inside $U$ must contain both $z,w$ and meet at least two $Y_i$, since it cannot be contained in a single-trace base. Conversely the three unions of different $S_i$ are full, as is their union. Suppressing $z,w$, the resulting list is

* required $3,13,14,15$,
* possible $5,6,9,10$,
* possible $7,11$.

No $H_i$ is inside $U$ since it contains $X$ points. The swaps of bits 1 and 2, and of 4 and 8, reduce the 16 subsets of $5,6,9,10$ to seven cases. The checker uses three marks for six cases. For the representative $5,6$ it uses **two** marks with a full four-trace cube on every unchanged full base. In both constructions bases $7,11,15$ retain full cubes whenever present.

## Verification

Run `python3 -IBS split_classes.py` and `python3 -IBS partners.py`. The former checks all 25 index pairs in the first proof and 89,040 ordered row pairs in the second. The tables use the [mask convention](partners.md#4-excluding-the-smallest-allocation-of-remaining-points). The search used Z3. Replay uses only integer arithmetic and direct unions.

Including both optional full bases $7,11$ in the closure test is safe. An absent base cannot be generated by present bases, since the old projection is union-closed. Outputs inside $U$ require both inputs inside. For each $H_i$ the checker takes every trace at $S_i,H_i$ against every trace in the new cube. Other outputs outside $U$ are full.

Let $r$ be the new cube size, eight or four. For the listed bases (six single-trace bases, three $H$ bases, and the full bases in the replacement table), let $a_D,b_D$ be old and new trace counts. The checker verifies a strict decrease in their total and nonpositive new mark signs. Other full cubes have zero mark signs and never increase in size. For each exterior point, writing $\epsilon_D$ for its membership sign, the check is
$$
\sum_D(8b_D-r a_D)\epsilon_D\le 2r.
$$
This is eight times the new sign minus $r$ times the old sign, since all other contributions cancel. The four $X$ patterns have even membership sets on the $H$ bases and miss $U$. Together with the six bits above they exhaust the possibilities, with arbitrary multiplicities. Thus the new exterior signs are nonpositive. Every new row has nonempty exterior. Adjoining the empty set again gives a smaller strict failure.

This leaves five or more local patterns, as well as cases with more than two remaining points. Independent review is pending.
