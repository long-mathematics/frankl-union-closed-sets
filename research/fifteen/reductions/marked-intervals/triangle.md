# Projection loss from canonical triples

Research draft for review · 12 December 2026

**Claim.** In the normalized minimum on fifteen points used in the [marked interval calculation](../marked-intervals/README.md), projection away from any $k$ points, followed by identification of repeats, loses at least $3k$ members. This holds at every family size in that normalization. Equivalently, for $J$ a set of retained points,
$$
 |\pi_J\mathcal F|\le m-3(15-|J|). \tag{1}
$$
The proof also gives a restriction on the incidence graph of the canonical omission witnesses for every common letter order.

## 1. A five-edge direction cannot lie in a three-dimensional cube

Assume that $i$ is the direction of exactly five complete edges. Write $P_i$ for the five lower endpoints and $M_i$ for the largest member missing $i$. By the [five-edge argument, Sections 1–2](https://github.com/long-mathematics/frankl-union-closed-sets/blob/af828267cd7a7c44d8a87d156d3dc92b8de2e4b6/research/full-conjecture/projection/five-edges.md), the inclusion order of these endpoints is
$$
 L\subsetneq N\subsetneq B,C\subsetneq M_i,
 \qquad B\cup C=M_i,
$$
where $B,C$ are incomparable. Its projection hypothesis holds here by the fourteen-point theorem, including for union-closed subfamilies of a projection.

If $i,j,k$ were the axes of a cube, $P_i$ would contain a square $A,A+j,A+k,A+j+k$. The incomparable pair must be $B,C$, so $A+j+k=M_i$. Each point of $A$ occurs in at least four lower endpoints. Each of $j,k$ occurs in at least two. Each point outside $M_i$ other than $i$ occurs only with $i$ and misses all five upper endpoints.

Write $m=2D+1$. The projection off $i$ has $2(D-2)$ rows. At any remaining point the degree drops by exactly its number of occurrences in $P_i$. Hence $j,k$ have degree at most $D-2$ and every other point has degree at most $D-4$. The projection includes the empty member and has exterior points. Apply the [two-mark trace completion theorem](https://github.com/long-mathematics/frankl-union-closed-sets/blob/af828267cd7a7c44d8a87d156d3dc92b8de2e4b6/research/full-conjecture/projection/completion.md#1-available-traces) to $j,k$. It would give a strict failure on a subset of the fourteen remaining points, a contradiction. Only the two-mark theorem is used. The separate global-minimum application of that theorem is unnecessary.

## 2. Canonical witnesses

For any fixed ordering let $K$ contain the least representative of every distinct function $x_S(A)=\mathbf1_{S\cap A=\varnothing}$, using the order by binary integer of the set of indices. As in the [normal forms argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/af828267cd7a7c44d8a87d156d3dc92b8de2e4b6/research/full-conjecture/normal-forms/README.md), each function is indexed by the largest member avoiding $S$. This gives a bijection from $K$ to the family. If a subset of a representative could be replaced by an earlier equivalent subset, multiplying by the other indicators would yield an earlier representative of the same function. Thus $K$ is a downset.

Let $b_i$ count the sets of $K$ containing $i$. Every lower endpoint of an $i$-edge must have a representative containing $i$, since any omissions avoiding the lower endpoint but not the upper must include $i$ in the omission list. Thus $b_i\ge5$ by the directional bound. When $b_i=5$, these five representatives correspond exactly to the five lower endpoints.

In particular **no triple of $K$ has all three letter counts equal to five**. Otherwise the member corresponding to that triple is a lower endpoint in all three directions, and union closure supplies the forbidden cube.

## 3. Assigning a weight of three to each letter

Let $p_i$ and $q_i$ be the numbers of pairs and triples of $K$ incident with $i$. We have $p_i\ge3$ since $p_i\le2$ would imply $b_i\le2^{p_i}\le4$. At $p_i=3$ there is at least one incident triple. If there is exactly one, the letter belongs to exactly five members of $K$ since a larger member would already force three triples through it.

Assign the following amounts to each letter from incident members of $K$.

* Its singleton contributes one.
* Each incident pair contributes one half.
* At $p_i=3$ and $q_i=1$ the unique incident triple contributes one half. At $p_i=3$ and $q_i\ge2$ each incident triple contributes one quarter. No triple contribution is needed at $p_i\ge4$.

Each letter receives at least three. No set pays more than one. To see the latter for triples, three half payments are impossible by Section 2. Two halves and a quarter would require the quarter recipient to have only three neighbors and at least two incident triples. Another such triple must share a neighbor with the first. That neighbor then has at least two incident triples and cannot receive a half. All other payment patterns cost at most one.

It follows that the number of members of $K$ meeting any set of $k$ letters is at least $3k$. This counts sets of sizes at most three alone. Put the letters of $J$ first in the order, at the least significant positions. Every subset of $J$ precedes every set using an outside letter. Thus $K\cap2^J$ indexes all distinct avoidance functions using just $J$. Their number equals $|\pi_J\mathcal F|$, since the projected family is union-closed and each of its rows is the largest projected row avoiding its complement in $J$. Subtracting the count proves (1).

For a general letter order the same $3k$ lower bound on the number of canonical sets meeting a specified set of letters still holds. This is the form used in the rank recursion.
