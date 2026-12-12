# A five-element restriction and a proposed 177-member bound

> **Correction, 12 December 2026.** Use this draft with the supplement `MARKED-OUTPUTS.md` and its separate verification archive `Frankl-marked-outputs-and-341-verification.zip`. That calculation supersedes the indicated star cases on 15 through 17 columns, including the corresponding repository cases. Apply the remaining certificates only after those exclusions, when the omitted marked terms vanish. Historical replay counts include superseded cases.

Research draft for independent review · 12 December 2026

**Claim.** In a union-closed family of at most 176 distinct finite sets with nonempty union, some element belongs to at least half the sets. The empty set counts if present. The proof is computer-assisted and depends on earlier research drafts.

## Reduction

The previous proposed minimum of 175 is the starting point. The argument in `columns.md` also rules out up to 236 members on at most fifteen distinct nonzero incidence columns. We need only this input about small grounds here. Its predecessors `rank-products.md` and `crossed-splits.md` give the earlier methods and dependencies. Their certificates and those for `columns.md` are separate packages. We use the [rank and entropy reduction](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md) and the [overlap and stable compression results](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen/context/frankl_restrictions.md) with their stated inputs.

If the minimum were even, deleting a minimal member would preserve closure, a nonempty union and strict failure. Thus only 175 remains. Minimize the number $n$ of nonzero columns after minimizing size. As before, normalize to include the empty set and stabilize the order on columns. The degree cap is 87. Removing the empty set and the $n+1$ marks leaves $L=173-n$ ordinary rows, with degrees between two and $k=87-n$. It follows that $16\le n\le85$. Five leaves at one center are impossible since $5(2^5-1)+n-5>87$. Triple members are disjoint and isolated in the column order by the earlier results.

## What changes at 175

Use the two- and three-point alternatives in `columns.md` with the same thresholds and the new populations. At each applicable root the checker regenerates the lists of pair and triple types. The original properties continue to hold. In particular closeness is an equivalence relation, every point of a third class has a singleton trace relative to a pair of distant points, and a four-element row cannot split any class. The last assertion uses $88>9\cdot8$. The forced large rows, bounds on nonuniform rows and four-element trace counts apply as before.

There is an additional restriction in the low-score antichain case. For a close pair $x,y$ at most five ordinary rows contain $x$ without $y$. If their class has size at least three, at most four do, and their distance is at most eight. The first assertion follows from the pair table. For the latter two, adjoin any third point of the class and enumerate all three pair intersections and the full feasible integer interval for the triple intersection. The extra loop in `scores.cpp` checks both inequalities on every triple whose three distances are at most twelve and whose three-point score lies below the threshold. The distance and difference maxima are symmetric under relabeling, using the larger degree minus each pair intersection for the maximum one-sided difference.

Suppose a five-element row $A$ contains $x$ but misses a close point $y$. Write $q$ for the total number of members containing $x$ but not $y$. Exactly one mark misses $y$ in an antichain. Hence $q\le6$, or $q\le5$ in a larger class. There are at least 88 members missing $y$. Each of the ones missing both points is sent by union with $A$ to one of the $q$ members. For a fixed image there are at most $2^4=16$ preimages because their entries outside $A$ are fixed and they omit $x$.

If $q\le5$ this gives at most $5+5\cdot16=85$ members missing $y$. Thus the class has size two and $q=6$. If any of the six were missing from the image there would be at most $6+5\cdot16=86$ members missing $y$. Consequently **every** one of the six contains $A$. In particular $A$ is the unique five-element row splitting this pair in that orientation.

For a partition $p=(h_1,\ldots,h_g)$ of class sizes it follows that
$$
 F_5\le [z^5]\prod_{i=1}^g (1+z^{h_i}) + 2\#\{i:h_i=2\}.
$$
Indeed the coefficient counts unions of whole classes. Each nonuniform row uses at least one of the counted orientations. Also the bound on the total number of nonuniform rows can use $4h_i$ for a class of size $h_i\ge3$, by the same separation count as before. These improvements are used in mode 1 for antichains. The four-point trace constraints themselves can retain the looser distance bound.

## Coverage

The verifier generates 88 initial cases on 16 through 25 columns. Eighteen of them each have three alternatives, yielding 124 roots before subdivisions. At 18 columns with five triples the computation includes the earlier triple-fibre inequalities with five disjoint triples. The exterior then has three points. The occupancy and fibre counts of `fibres.py` use the actual exterior size $n-3T$, and their total rounding bounds are $m$ and $5m$ respectively. The remaining initial cases follow the coverage rule of `columns.md`. The check expands 1,490 small-star cases with triple counts and ten large-star cases.

The proof tree has 116 rank-product subdivisions and 356 leaves. The longest path has ten subdivisions, for twenty columns, comparable order and no triples. The recorded integral vectors need no optimality assumption. Every middle child imposes the linear expansion of the quadratic inequality for the exact rank products, and both integer tails are checked. The 356 leaves consist of 200 high-score, 36 low-score with at most seven classes, 18 low-score with at least eight classes, and 102 leaves without the new alternatives.

The remaining ground range is handled by the unsharded prefix calculation with arguments `26 87 175 175 5`. The ordinary population plus one is at most 148. The initial cell is at most 87, the pair product at most 7,569, a full cell at most 175, the largest odd diagonal bin at most 173 and the largest setup logarithm argument at most 295. As before the C++ checks use the undefined-behavior sanitizer.

## Replay

From the extracted archive root on Linux with Python 3.10 or newer, GNU C++17 and the undefined-behavior sanitizer, run

```sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB check.py -j 10
```

The verifier needs no network or optimizer. MOSEK was used to find candidate certificates. The replay uses directed integer bounds, checks the rank-product subdivisions and verifies the positive dual margins. It also regenerates the local trace profiles in dimensions four through seven. Lower the worker count if memory is limited.

All 356 leaves passed. The least numerator was $25313462475465709393895492601690000000000000000$ with denominator $10^{48}$ in the 22-column strong antichain case with one triple. The prefix check also passed. Subject to the mathematical inputs, this excludes 175 and therefore 176. The proof was developed with AI assistance. Independent review of the mathematics, implementation and previous results remains necessary. Neither the 201-member target nor the unconditional sixteen-element target follows.
