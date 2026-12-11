# One triple on 15 points at 153 members

A normalized smallest counterexample on 15 points with exactly 153 members cannot have exactly one triple. Five integer certificates exclude the possible ranks $8,9,10,11,12$ of the largest member disjoint from that triple. [Saved certificates](certificates.json.gz) · [Standard-Python checker](check.py)

The fourteen-point theorem and the fifteen-point bound of 153 permit the minimal-counterexample normalization at this size. Write $T$ for the unique triple. Each point occurs at most 76 times, and there are $L=153-15-2=136$ residual members after removing the empty set and the 16 marked rows. The normalized 15-point model includes the established lower bound of 30 members of ranks three through five. [Previous fifteen-point bound and normalization](../../README.md) · [Rank inequalities](../../../rank-extension/README.md)

At least 29 nonempty rows avoid $T$. If a center of $T$ had a leaf, adjoining $T$ to each of at least 30 disjoint rows including the empty row, and then adjoining the leaf, would produce at least 60 distinct rows containing all of $T$. The three degrees would then sum to at least $153+3\cdot30=243$, exceeding $3\cdot76=228$. Thus the three points are isolated centers. Every omission contains at least 77 members, while a seven-point set contains at most 66 when the family has only one triple and no smaller nonempty members. [Avoidance and full-fiber lemmas](../../../fourteen/context/frankl_restrictions.md) · [Isolation argument](../../../universal-frontier/sixteen149/one-triple/README.md)

Let $B$ be the union of the rows disjoint from $T$. The full-fiber lemma gives all eight $B\cup P$, $P\subseteq T$. There are 12 exterior points, so $|B|\le12$. If $|B|\le5$, there are fewer than 29 nonempty pure rows of rank at least four. If $|B|$ is six or seven, each point of $B$ must be missed by at least 14 nonempty pure rows. The rank caps bound the summed omissions by 18 or 60, below the required 84 or 98. Hence $|B|\ge8$. The whole-star restrictions apply at 153: $B$ comprises at least five exterior star components, and each internal star has size at most $|B|-7$. Thus the full-exterior partition and harmonic Gram model have the same justification as at smaller odd sizes. [Whole-star theorem](../../../universal-frontier/sixteen151/structure/disjoint-stars/README.md)

Gurobi 14.0.0 found positive multipliers on the first LP at each rank. Existing rank directions were recomputed with $n=15$, $m=153$ and $L=136$. The five successful searches took 8.12 seconds on one CPU thread. The checker reconstructs every inequality and verifies the weighted contradictions using integers. The two-through-five-triple cases have separate exact certificates. [Integer-rank archive](../../integer-ranks/README.md)

```sh
python3 -B check.py
```
