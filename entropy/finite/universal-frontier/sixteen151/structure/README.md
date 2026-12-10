# Reducing the number of solver cases

| Situation | Reduction | Observed result |
| --- | --- | --- |
| A unique triple $T$ | Use the largest member $B$ disjoint from $T$. Every $B\cup S$ for $S\subseteq T$ is a member. Count partners against those eight rows by rank. | At 147 members on sixteen points, six possible values of $\lvert B\rvert$ suffice across all column orders. Each of the six cases has an exact integer certificate. The original grouped and fixed-order verification used 53 successful models for the same branch. [Argument, checker and solver records](../one-triple/disjoint-cube/README.md) |
| Two or more triples | Reuse nonnegative certificate multipliers at another odd size on the same ground. Account for self-pairs, triple partners and fixed masses by rank, and recompute the entropy bound at the target size. | Four price lists found at 149 members replay exactly for 32 size/triple-count combinations on sixteen points. [Certificate transfer](transfer.md) |
| A small member in a star order | If $k$ outside leaves lie below its centers, each disjoint row forces $2^k$ distinct supersets. Marked omissions and the ranks of the disjoint partners sharpen the count. | At 16 points and 147 members, 956 of 2,331 candidate four-set placements are impossible. These inequalities can also be imposed before selecting an order. [Leaf bounds and rank inequalities](leaf_cubes.md) |
| A specified star order | Assign integer weights to centers. Bound the number of low-weight eligible residual rows by counting possible supports and leaves. | At 17 points and 141 members the test eliminates 130 of the 252 eligible triple-free orders without a solver. [Packing inequality and examples](packing.md) |

The placement and packing counts can overlap other exclusions. Each is an independent way to screen a candidate before constructing a conic model. The one-triple and multiple-triple methods above cover their stated branches in full.
