# Thirteen-point input to the fourteen-point proof

The fourteen-point proof uses Asaka-Astronage’s `frankl-13-publication.zip` at public revision `f6c5304624a72fa9197aeb635c99405a8d496ed9`. The references below are relative to its `frankl-13/` directory. The reductions and arithmetic checks below cover the thirteen-point case split. The archive’s overview misstates one dependency, and 33 stored margins differ from the replay. All affected leaves still close. [Archive and replay instructions](../README.md)

## Reductions and cases

- **Normalization and the elementary cases.** In `13点の場合の証明.md` lines 7–12 and `PROOF-OVERVIEW.md` lines 3–12, adding the empty set preserves strict failure. Merging identical columns gives a bijection on rows and preserves every retained frequency, so the twelve-point theorem applies if any columns coincide. For a member of size two, writing the four cell sizes as $n_{00},n_{01},n_{10},n_{11}$, adjoining the pair gives $n_{00}\le n_{11}$. The sum of the two frequencies is at least the row count. For minimum rank at least seven, the signed contributions of top and empty cancel, and all other nonempty rows contribute positively, sufficient even if there are no other rows.
- **Minimum rank six.** With a fixed six-set $S$, assign coordinate weights 3 on $S$ and 2 outside. The sum of twice the included coordinate weight minus total weight is strictly negative in any counterexample. The empty exterior fibre contains only $\varnothing$ and $S$ and contributes $-28$. For a nonempty exterior index of size $j$ the occupied fibre contains $S$, is union-closed, and only uses traces $A$ with $|A|+j\ge6$. Its score per trace is $6|A|+4j-32$. The exact minima for $j=1,\ldots,7$ are $8,12,12,10,12,18,28$. The maximal exterior index occurs because the top occurs. This pays the deficit at the empty index. The independent minimization can restrict to closures of the top and chosen negative-score traces because every omitted member of the given fibre outside that closure has nonnegative score. See `大きな最小成員の定理.md` lines 5–22 and `independent/referee_check.py` lines 356–381.
- **Triple cases and the ordering of lemmas.** For a triple $S=\{a,b,c\}$, let $M$ be the union of all members disjoint from $S$. Since the empty set was adjoined, this union is defined and is a member. If $M\cup\{c\}$ is absent, no exterior fibre contains both the empty trace and $\{c\}$. Each nonempty fibre then has at most one trace omitting both $a,b$ and contains at least one trace containing both, namely $S$. This would make $d_a+d_b\ge m$. All three topped singletons therefore exist, and closure gives the full cube over $M$. The fibre above the whole exterior is an upset by union with that cube. Sizes $|M|=0,1,2$ yield a singleton or pair. The five preliminary trees for $3\le |M|\le7$ allow other triples and forbid use of the subsequent $|M|\ge8$ consequence. The later universal row selects one arbitrary trace over each candidate $K$ with $|K|\ge8$, one of which is the actual $M$. See manuscript lines 14–18, `13元の最小成員の検算/certify13.py` lines 28–62 and `independent/referee_check.py` lines 211–216, 232–242, 430–457.
- **Coverage.** Minima four and five are exhausted by fixing one minimum member, using a permutation of points. Exactly two triples have three overlap sizes. For three specified triples, the incidence-pattern multiplicities, minimized over the six permutations of the triples, determine isomorphism. Any triple system can be relabelled to include a fixed first triple. The referee enumerates the other triples and compares its list to the 12 specified representatives. Four cases on at most five points are FC, seven exclusions allow additional triples, and the remaining representative consists of disjoint triples. Thus any family with at least three triples is either already excluded or has three or four disjoint ones. The latter branches legitimately forbid all other triples. For exactly one triple, the three remaining largest-disjoint sizes 8,9,10 exhaust the exterior. See manuscript lines 9–12 and `independent/referee_check.py` lines 385–406, 430–457.

## Soundness of the certificate interpretation

The separating-family staircase asserted in manuscript line 28 uses rows $M_i$ omitting $x_i$ when the columns are ordered by increasing occurrence count. For each later $x_j$, distinct columns ensure some row contains $x_j$ while omitting $x_i$. Otherwise the support of $x_j$ would be properly contained in that of $x_i$, contradicting the order. Thus $M_i$ contains all later points. Hence the $M_i$ are distinct (if $i<j$, $M_i$ contains $x_j$ while $M_j$ omits it), with the top gives an additional row. For a size cutoff $14-k$, the top and $M_1,\ldots,M_{k-1}$ supply $k$ required rows. This justifies lines 217–223 of the referee checker, including ties.

An anchor is a genuine required member. The forced successors, including the common-successor inequalities in lines 193–210 of the referee, follow by taking unions with required members. If $r$ sources of one such inequality occur, all $\binom{r}{2}$ corresponding pairwise union terms are counted with their multiplicities, even when some of those unions coincide. The common successor is present when $r>0$, and $r-\binom r2\le1$. To propagate a forbidden row $f$, let $Z$ be the union of required subsets of $f$. Any $x$ with $f\setminus Z\subseteq x\subseteq f$ would force $f=x\cup Z$. This validates the additional unavailable indicators in lines 103–114.

The stabilizer at each node acts by permutations within equal membership columns of its fixed masks. The referee checks invariance of required, banned and unavailable rows on these orbits. If an orbit is occupied, a permutation sends some present row to the selected representative, and the complementary branch forbids the entire orbit. At a leaf, average the indicator vector of a candidate over the node group. Each of its relabels still obeys the row in question, even if that row distinguishes a point or a particular exterior trace. Grouping coefficients by orbit thus bounds this averaged vector in $[0,1]$ and retains the correct bounds for forced and forbidden entries. See manuscript lines 22–30 and referee lines 87–165, 283–300.

Every anchored occupied fibre is union-closed and contains the full anchor trace. An empty fibre contributes zero. The free-fibre rows need only union closure and include the empty possibility. Referee lines 303–353 enumerate precisely those possibilities for the local inequalities. In `independent/ucfam.py` lines 24–40, splitting on one coordinate gives two union-closed families $F_0,F_1$ and exactly the additional condition that the union of any lower row and upper row stays in $F_1$. This justifies the census recursion used in the 899 local comparisons.

## External inputs and discrepancies

- Vučković–Živković’s twelve-point theorem is an external base case. The FC inputs used here are consistent with Pulaj, Corollary 12 for triples, Morris, Theorem 1 for four-sets on five points, and Pulaj–Wood, Theorems 2.2 and 2.3 for four-sets on seven and eight points. The last two are unconditional computer-assisted results. The maximum permitted counts in a counterexample are one less than the FC thresholds. The audit checked the statements and applicability of these published inputs. Their proofs and original searches remain external dependencies. [Twelve-point paper](https://ipsitransactions.org/journals/papers/tir/2017jan/p9.pdf) · [Pulaj](https://arxiv.org/abs/1903.02317) · [Morris](https://arxiv.org/abs/math/0702348) · [Pulaj–Wood](https://arxiv.org/abs/2301.01331)
- The English overview, line 26, says no active row uses the six-point four-set threshold. One actual row in `13元の最小成員の検算/basicmax6.json.gz` uses it (six-point mask 504, four-set cap 6). The other terminal checks contain no such row. I recomputed the same terminal with that row removed and all other multipliers unchanged. Its exact contradiction margin decreases from 1,970,029 (56 rows) to 1,087,683 (55 rows), still strictly positive. This confirms the distinction between a bound used in the distributed certificate and a bound necessary to close it.
- The referee reports 72 exact matches out of 105 stored margins in `unique10_clean.json.gz`. Its other 33 recomputed margins remain positive. Across the 212 linear terminals there were 179 exact matches and 135,439 weighted rows. The nine original terminals for minimum six are handled by a separate direct minimization. The 221-terminal census counts both sets of terminals. The verifier checks strict positivity independently of the saved numeric margin. See lines 287–300 of the referee and `independent/REPORT.md` lines 35–44.

To check both margins of the six-point example with the pinned referee, run the following from the scratch directory created by the [archive setup](../README.md). The filtering acts only on the in-memory tree.

```bash
python3 -IB - 13/frankl-13/independent/referee_check.py <<'PYTHON'
import importlib.util
import sys
from pathlib import Path

path = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("referee", path)
ref = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ref)
leaf = ref.load(ref.D13 / "basicmax6.json.gz")
drop = [98039, "fc", 504, 4, 6]
assert leaf[1].count(drop) == 1
for rows, expected in [(leaf[1], 1970029), ([r for r in leaf[1] if r != drop], 1087683)]:
    ctx = ref.Ctx(False)
    ref.check_tree(["linear", rows], 3, (7,), set(), ctx, pure=504)
    assert ctx.mingap == expected
    print(len(rows), ctx.mingap)
PYTHON
```

The thirteen-point reductions and these numeric checks use the external twelve-point theorem and the listed local bounds. The status of the earlier Czech calculation is discussed in the [audit overview](README.md).
