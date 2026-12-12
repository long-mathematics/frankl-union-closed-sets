# Marked outputs and the fifteen-point problem

Correction and extension for independent review · 12 December 2026

This note supplies a missing step in the finite arguments and a new restriction on fifteen points. A strict counterexample is a union-closed family of distinct finite sets with nonempty union in which every element occurs in fewer than half the members. The empty set counts if present. We work after merging identical nonzero incidence columns.

## What needs correction

When two proper members have union $U$ and are disjoint, they split $U$ into two sides. The earlier proofs sample several such splits, close the chosen sides under unions and count resulting pairs in each rank bin. The top $U$ of this local family may itself be a marked row.

Two omissions in the earlier implementation require attention. First, the atom bound in `cuts.py` dropped the marked population for rank $n-5$, although a star with four leaves has an omission mark of that size. Second, `bundle.py` dropped some marked output populations and counted only ordinary partners in bins ending in the local top. Simply changing those coefficients invalidates some previous dual multipliers. This supplement **replaces the affected cases**. Use it together with the earlier notes and certificates. The earlier large-star files in the replaced range are redundant.

Write $F_u,S_u$ for ordinary and marked populations, $Y_{bcu}$ for the ordered ordinary pairs and $W_{bcu}$ for ordered pairs consisting of an ordinary row and a mark. The new systems do the following.

* The atom inequalities retain $S_u$ with exactly the coefficient of $F_u$ whenever a mark of size $u$ can occur. In this calculation the lowest possible marked rank is at least $n-5$.
* The sampled profile population at $u$ is $F_u+S_u$ whenever a mark can occur. A generated pair with partner of rank $u$ has that partner equal to $U$. The available count is $Y_{b,u,u}+W_{b,u,u}$. Both terms enter with the same coefficient. Every proper input in the sampled calculation is ordinary, since its size is strictly below the minimum permitted mark size. Thus no other bins change.

These changes preserve the sampling proof of the [rank inequalities](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md). The counted sides are proper and determine their splits. A sampled pair whose smallest side has the chosen rank still requires that side to be sampled. The program checks the corrected coefficients while replaying the duals.

## Which earlier branches this replaces

The starting inputs include the [161-member argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite161/README.md), the [fourteen-point result](https://github.com/long-mathematics/frankl-union-closed-sets/tree/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen) and the rank proof above with its stated dependencies. At 159 the earlier sampled computations in `model.py` use $n\ge17$, marks of rank at least $n-3$ and sampled ranks at most 13. There is no marked local top there.

For the next steps use the established reductions **at the size being proved**. In particular the [earlier overlap argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen/context/frankl_restrictions.md) and the extensions in the proof notes supply disjointness up to the required odd size. The overlap proofs need no rank certificates for that same size. The [triple support lemma](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/feedback/triple-support.md) supplies isolation.

Apply the following replacements before using any other cases of the [fifteen-column calculation](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/fifteen199/README.md) or the subsequent local drafts. All intervals in this table use odd sizes.

| Distinct columns | Sizes | Cases proved separately here | Minimum mark size left over |
|---:|---|---|---:|
| 15 | 161–237 | Any center with at least two leaves | 13 |
| 16 | 161–175 | Any center with at least two leaves | 14 |
| 17 | 161–175 | Any center with at least three leaves | 14 |

In the first row the largest sampled rank in the other cases is 12. In the next two rows it is 13. From 18 columns onwards at these sizes, four leaves would require $75+n-4>87$ occurrences of their center. Thus marks have size at least 14 there too. The old sampled constraints are consequently valid on **every remaining branch**, since no sampled output is a mark. Missing terms are zero. A certificate for a broader order range still applies to this restricted range. This also explains exactly which older replays should be used. In each row of the table one may disregard all old `big` files and apply the other files only after the replacement. No published or concurrent checkout was changed.

## Why the new star cases suffice

Normalize the order by stable compression as in the rank proof. Use $m=2D+1$, $L=m-n-2$ and $k=D-n$. A center with $h$ leaves has at least five complete edges. Its upper endpoints lack all leaves since each lower endpoint omits the center. Every choice of leaves can be adjoined by stability. This gives $5(2^h-1)$ center occurrences on nonfull choices and at least $n-h$ marked occurrences with every leaf. Consequently $h\le4$ throughout the finite checks through 329. Apply the estimate to the actual $h$, noting that it is increasing for $h\ge1$.

For two leaves of the same star each of the five cubes has $2^{h-1}$ members containing a particular leaf and $2^{h-1}$ distinguishing the two leaves. A center belongs to one more mark than a leaf, and only two marks distinguish the pair. Hence ordinary leaf degrees are at most $k-(5\cdot2^{h-1}-1)$ and their ordinary distance is at least $5\cdot2^{h-1}-2$.

* Mode 9 takes $h\ge3$, uses the large-star model and requires a mark from a star of size at least four. It uses the two-leaf entropy bound with degree cap $k-19$ and distance at least 18.
* Mode 8 takes $h=2$ with no larger star. It requires $S_{n-3}\ge1$ in the small-star model. Its degree cap is $k-9$ and its distance lower bound is eight. The integer two-bit score is minimized over all degrees and intersections obeying these two inequalities. In replacing the unreserved correction, the checker subtracts the original correction at the actual minimum rank and uses the two-bit correction with the empty-weight refinement. The latter can always use the weaker minimum rank three.

The systems use the same rank-product, trace, entropy, degree and order arguments as the earlier notes. The two-leaf branch on fifteen columns splits into zero through five triples from 223 onwards. Where five disjoint triples would exhaust all fifteen points, isolation alone also makes two leaves impossible. The 142 initial cases require just three subdivisions, in the large-star cases at 233, 235 and 237.

## A new restriction on fifteen points

**Proposed additional result.** If every nonempty member has size at least five, a strict counterexample on fifteen points has at least **341 members**. Thus through 340 members a fifteen-point counterexample must have a triple or a four-element member. The minimum-size-five restriction in this conclusion cannot be dropped on the strength of these calculations.

Start from the corrected 239-member bound. If needed replace a minimal member by the empty set, or delete a minimal nonempty member at even size. These operations preserve strict failure and cannot introduce a nonempty member of size below five. Stable compression only enlarges changed members. No loss of a column or identification of two columns can result in a strict failure, by the fourteen-point result. All projections needed for the ordinary edge floor have at most fourteen points, so this use of the rank argument does not assume that smaller families on fifteen points with triples or fours have been excluded.

For each odd size from 239 through 339, mode 5 covers all small-star orders together and all larger stars separately. The additional inequality is $F_3+F_4\le0$. In these cases all marks have size at least ten. At 331 through 339 this uses the exterior incidence argument below, which permits the additional constraint $S_9=0$. Disjointness and isolation of triple members hold vacuously without extending any overlap theorem. The large-star entropy estimate uses two leaves as in mode 9. These calculations impose no lower bound on the number of five-sets.

### A restriction independent of the upper limit on size

In the same normalized minimum-five setting there cannot be a center with five or more leaves **at any size**. Here is a separate argument. The members missing the center live on at most nine exterior points. There are at least $D+1$ of them. From the [local caps used in the moment calculations](https://github.com/long-mathematics/frankl-union-closed-sets/tree/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fifteen/moments) there are at most 13 five-sets on seven points and 25 six-sets on eight points. Double counting the one-point deletions gives at most $\lfloor8\cdot13/3\rfloor=34$ five-sets on eight points and at most $\lfloor9\cdot34/4\rfloor=76$ on nine. There are at most $\lfloor9\cdot25/3\rfloor=75$ six-sets on nine. Including the possible empty set, the number of members missing the center is therefore at most
$$
1+76+75+36+9+1=198.
$$
Thus $D\le197$. On the other hand these members contribute at least $5D$ exterior incidences. The lower member of each center edge is nonempty because a singleton is impossible. Each of its at least $2^5$ lifts containing the center has the same exterior of size at least five. The five distinct edge bases yield disjoint collections of lifts. There are therefore at least $5D+5\cdot32\cdot5$ exterior incidences, at most $9D$ by the degree bound. This requires $D\ge200$, a contradiction.

### Stronger restrictions from exterior traces

The accompanying [star argument](stars.md) now removes the minimum-five assumption from the exclusion of centers with at least five leaves on fifteen points. It also excludes four leaves at every size, including families with triples and four-element members. Neither improvement is needed by the certificates above. Run `python3 -IB stars.py` in this archive’s root for the numerical checks.

## Replay

From the extracted archive root with Linux, Python 3.10 or newer, GNU C++17 and the undefined-behavior sanitizer, run

```sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB check.py -j 12
```

Use fewer workers if memory is limited. Replay uses the Python standard library and the C++ profile enumerators. It needs neither network access nor an optimizer. MOSEK was used for discovery. The rank cases depend on the earlier mathematical reductions. The hand arguments and implementation need independent review. This work was developed with AI assistance.

The clean replay passed all 250 leaves, including 148 for the replacements and 102 for the minimum-five extension. The least positive numerator was $333311138752700617370204910438590000000000000000$ at denominator $10^{48}$ in `9@16-161--1-big-1-35-518_.gz`. The attached log reports the individual margins.
