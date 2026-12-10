# Second point frequencies in avoidance cells

In a fifteen-point, 151-member union-closed family containing the empty set and with minimum nonempty size four, let $C$ consist of the members disjoint from any prescribed set of points. If $C$ has at least **10 members**, at least **two distinct points each occur in six or more**. An eleven-point union-closed cell with nine members and minimum nonempty size four attains the cap of five on all but one point. The table gives the two other sharp thresholds.

| Cap on every point but one | Largest possible size of a union-closed family | Largest size with the empty set and no singleton |
| --- | ---: | ---: |
| 3 | 6 | **5** |
| 4 | 9 | **8** |
| 5 | 10 | **9** |

The middle column is Correia’s one-exception calculation in Appendix E.3. The last column is the refinement checked here and holds in every dimension. All three bounds in the last column are attained with minimum nonempty size four on at most eleven points. The two frequent points can have the same column within the cell. The no-singleton hypothesis concerns the original points of the cell, before identifying equal columns. [Correia’s paper and source archive](https://doi.org/10.5281/zenodo.24870551) · [Exact enumeration and witnesses](check_avoidance_cells.py)

## Use in a fifteen-point search

Write $n_C=|C|$ and let $d_i(C)$ count the rows of $C$ containing point $i$. With $M=5,8,9$ for $k=3,4,5$, respectively, $n_C>M$ forces two residual points with $d_i(C)\ge k+1$. A strict counterexample of size 151 has point cap 75. For example, if every residual point except possibly one already occurs at least 70 times **outside** $C$, then $n_C\le9$. At outside counts of 71 and 72 the analogous bounds are eight and five. These tests apply to a four-set anchor’s all-absent cell and to any further all-absent restrictions. This provides a conditional branch cut. The feasibility of the complete 151-member branch remains a separate question.

For a membership MIP one can use binary variables $z,y_i$ and the inequalities

$$
 n_C\le M+(151-M)z,\qquad
 (k+1)y_i\le d_i(C),\qquad
 \sum_i y_i\ge2z .
$$

The sum is over original residual points. In a cell with some marked points fixed **present**, erasing those points can create a singleton or remove the empty row. The middle column of the table still applies because every fixed-pattern cell remains union-closed on erasing its fixed coordinates. In particular any four marked points give at most 16 cells. In a 151-member family some cell has at least ten rows and hence two residual frequencies of at least five, even without the minimum-four assumption.

## Why the enumeration suffices

It is enough to test sizes $n=6,9,10$ for the respective caps. Deleting inclusion-minimal nonempty rows preserves the empty row, union closure and the absence of singletons. The small-family frequency bounds give a point of degree at least $4,5,6$ respectively. It must be the sole point $u$ above the imposed cap $k$. Write $P$ for the sets containing $u$ after erasing $u$, and $Q$ for the sets missing it. Both are union-closed, $P$ omits the empty set, $Q$ contains it, and $p\cup q\in P$ for each $p\in P,\ q\in Q$. [Renaud, §4, p. 282](https://doi.org/10.1017/S1446788700034236) · [Peng, Theorem 1.1 and Lemma 2.3](https://doi.org/10.5281/zenodo.24386036)

Since $|P|>k$, no regular point appears in every row of $P$. A point missing from every row of $P$ is also absent from $Q$, by the mixed-union condition. If two points have identical columns on $P$, choose a row in $P$ missing both. Its union with a distinguishing row of $Q$ would distinguish the two points in $P$. Thus retaining one representative per distinct nonempty column of $P$ preserves all row distinctions in both fibres. This mixed-union argument follows Correia’s one-exception search. The extra restriction here is that the present fibre omits the empty set.

Let $g(n)$ be the lower bound for maximum frequency on $n$ rows. The values used at $n=1,\ldots,10$ are $0,1,2,2,3,4,4,4,5,6$, allowing the empty row. The family $P\cup\{\varnothing\}$ has size $N=|P|+1$ and maximum frequency $a\le k$. Its size is at most $2k$ by the small-family half-frequency theorem (delete down to $2k+1$ rows if necessary). Peng’s staircase lemma gives normalized rank at most $a+1-g(N-a)$. For each admissible $|P|$ the checker enumerates all nonempty masks up to this rank that can form $P$, including its top row. It enumerates the rows compatible with all mixed unions and the remaining degree budgets, and tests every choice of $Q$ of the required size. No pair survives at any of the three thresholds. The checker separately constructs and verifies the lower examples, including their minimum nonempty size and their point degrees. Run it with the Python standard library using `python3 check_avoidance_cells.py`.

## What the two deposits prove

- Yancheng Jason Peng's 20 November 2026 preprint proves half-frequency through **62 distinct members** with nonempty union. Its staircase lemma bounds the rank of an avoiding family and the overlap of maximal point columns. Its top-fibre and rank classifications also apply to certain 31–33-row subfamilies of a larger family. We have already used these results on fifteen points. On this workstation the author's verification driver reproduced the chain through 62, and its separate binary-LRAT checker accepted all 77 proofs. [Peng’s deposit](https://doi.org/10.5281/zenodo.24386036) · [Fifteen-point use](../triple-cuts/)
- Tomás Correia’s 5 December 2026 version 2 extends the member bound to **66**. It imports Peng’s results through 62, excludes 63 and 65 by structural reductions and computational leaves, and passes from odd to even sizes by minimal-row deletion. Appendix E.3 supplies the small local degree tables used above. Lemma 2 supplies a different cut: a 33-row family containing the empty set with normalized rank six or seven and maximum degree 17 has two distinct degree-17 columns with overlap at most nine. Our surviving 33-row disjoint-triple cases have maximum degree 18, outside that lemma's hypotheses. [Correia’s deposit](https://doi.org/10.5281/zenodo.24870551) · [Disjoint-triple case list](../triple-cuts/)

Both thresholds count **sets in the family**. Their numerical values impose no new global lower bound in the 151-member search. The local frequency and overlap results can apply within a much larger family.

## Correia certificate replay

We downloaded the PDF, source archive, metadata and 60,800,010-byte certificate archive from the versioned record and matched their deposited MD5 values. The certificate archive’s SHA-256 is `3b0eb73a3d03caaa6f15d50265f0f59258edcf510539580068304162c6cb8347`. The author's unmodified `replay.sh` matched all 86 entries of its SHA-256 manifest and completed on one logical CPU in 20.50 seconds wall time. It regenerated the seven through-64 CNFs, the size-65 cube CNF and sixteen overlap CNFs, checked all 24 LRAT proofs, and repeated the weighted, lift and tuple checks. The one-exception Python search also found the published sharp witnesses at sizes 6, 9 and 10. The author describes the mathematical reductions as machine-reviewed only. The LRAT checks certify the generated finite formulas; the reduction from families to those formulas also uses the written arguments and cited theorems. [Versioned PDF, sources and replay package](https://zenodo.org/records/24870551)
