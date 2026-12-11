# Every counterexample has at least 151 sets

> This page documents the 151-set calculation used in [Hexagon v2](https://hexagonmath.org/2612.01184v2). The local manuscript below also includes a later degree corollary. The [161-set revision](../../../../research/finite161/manuscript/) extends this calculation.

**Computer-assisted theorem with exact certificates.** Every finite union-closed family with nonempty union and at most 150 distinct members has an element belonging to at least half its members. The ground set is unrestricted. The two offline replays verify the fourteen-point ground-size input and all computational exclusions for the universal bound. The stronger bound of 155 members on fifteen points has a separate proof. [Exact certificates and replay guide](certificates/README.md) · [Fourteen-point assumptions](../../fourteen/audit/README.md) · [Fifteen-point result](../../fifteen/size153/README.md)

[Hexagon v2](https://hexagonmath.org/2612.01184v2) · [Manuscript (PDF)](frankl151.pdf) · [pdfLaTeX source](frankl151.tex) · [Original numerical replay log](publication-replay.txt) · [Audit and references](publication-audit.md)

## Why 149 is the decisive size

An earlier calculation excludes up to 148 members. A 150-member failure would have every point in at most 74 sets. Deleting an inclusion-minimal member preserves closure, leaves the nonempty top, and gives 149 sets with the same frequency cap. Thus it suffices to exclude a minimum counterexample at 149. Identify equal incidence columns, minimize the number of distinct nonzero columns, and apply the restricted compressions. These preserve distinct rows and the frequency cap and yield the column orders used in the models. A projection with fewer rows, or a failure with the same number of rows on a smaller ground, contradicts minimality. [Previous universal bound](../universal147/higher/README.md) · [Normalization, projections and distinctness](../universal145/minimality.md)

Grounds through sixteen are already covered. The prefix check excludes every ground above 21 in a normalized 149-member minimum. On 17 through 21 points the triples are disjoint. The 45 one-triple certificates and 25 multiple-triple certificates at this size are checked in integer arithmetic. The remaining question is therefore about families containing no three-set. [Grounds through sixteen](../sixteen151/README.md) · [Prefix exclusions](../prefix/README.md) · [One triple](../sixteen151/structure/disjoint-stars/README.md) · [Multiple triples](../universal143/interval-multiple/README.md)

| Distinct columns | Triple-free orders with a comparable pair | Triple-free order with no comparable pair | New primary inputs |
| ---: | --- | --- | ---: |
| 17 | Earlier grouped exclusion | Four-set counts and two-coordinate entropy | 6 |
| 18 | Weighted empty set and comparable pair, covering 172 orders after packing | At most four distinguished four-sets and their unions | 1 + 54 |
| 19 | Weighted empty set and comparable pair, covering 234 orders after packing | At most four distinguished four-sets and their unions | 1 + 35 |
| 20 | Earlier grouped exclusion | Four-set counts and two-coordinate entropy | 6 |
| 21 | Earlier grouped exclusion | Earlier grouped exclusion | 0 |

The order compares columns by inclusion. If two are comparable, revealing them first gives only three possible input patterns. Giving the empty set weight two and bounding the remaining cube edges separately in each pattern strengthens the entropy inequality enough for one model per ground. The reweighting is an auxiliary probability law on known members of the family. Both engines independently excluded both inputs. There is a second, unweighted verification on 18 points. [Weighted derivation](weighted/README.md) · [Independent unweighted verification](stars/README.md) · [Earlier grouped exclusions and packing](../universal147/higher/README.md)

In an antichain on 18 or 19 points, one input per ground excludes at most nine four-sets. If ten four-sets meet pairwise in at most one point, the unions of subcollections of up to three are all distinct. Another four-set would meet such a union in at most three points. Including the empty member gives at least 176 sets. Hence a pair intersects in two or three points. Choosing a pair of maximum intersection and then a third four-set of maximum overlap with its union restricts all remaining placements. Three placements across the two grounds require distinguishing a fourth four-set. Every union of the distinguished sets is a known row, giving exact constraints on union counts. The checker enumerates the possible placements as actual subsets. [18- and 19-point models and overlap proof](inner/README.md) · [17- and 20-point case splits](outer/README.md)

## Exact verification

The 151-set package contains 1,555 exact certificates. These include all 1,348 earlier LP exclusions at 137 sets and every one of the 103 final cases. In the conic cases the checker combines integer Gram inequalities with rational bounds on entropy and uses the known ranges of the count variables to obtain a strict contradiction. A second package includes the thirteen- and fourteen-point certificates, their independent checks, and both upstream ZIP files. [Offline commands and checksums](certificates/README.md) · [151-set replay log](certificates/frankl151-exact-replay.txt) · [Fourteen-point replay log](certificates/frankl14-exact-replay.txt)

## Original numerical runs

The 103 new primary inputs consist of 12 on the outer two grounds, 89 antichain inputs on the inner two grounds, and two weighted inputs. MOSEK reported primal infeasibility on all 103 inputs. COPT independently reported infeasibility on 101 of the same inputs. On the other two, both 20-point antichain branches, COPT encountered numerical difficulties or timed out. The first decisive MOSEK report per input has stall termination on 95 inputs, including the two MOSEK-only cases, and normal termination on eight. Each has both primal-infeasible problem status and a primal-infeasibility certificate status. Neither engine reported feasibility on any primary input. Each solver used one thread. The records retain input dimensions, SHA-256 hashes, solver versions, settings and inconclusive attempts. The new exact verifier checks a strictly positive contradiction in each of these cases.

To inspect the historical solver records from this directory, run the following with assertions enabled. The second command requires MOSEK Fusion and also regenerates all 103 new primary inputs.

~~~sh
python3 -B check.py
python -B check.py --rebuild
~~~

To regenerate a single input, choose a zero-based archive index in `outer` (0–11), `inner` (0–88) or `weighted` (0–1). The exporter checks its digest against the solver record. For example, set `FUSION_PYTHON` and `COPT_PYTHON` to the paths of the respective interpreters to run the 18-point weighted input with COPT. The solver wrapper also accepts `mosek`. Individual records give the configuration used in the archived runs. [Case exporter](export_case.py) · [Solver wrapper](../../fifteen/solver/conic_solve.py)

~~~sh
"$FUSION_PYTHON" -B export_case.py weighted 0 /tmp/frankl-149-on-18.cbf
"$COPT_PYTHON" -B ../../fifteen/solver/conic_solve.py copt /tmp/frankl-149-on-18.cbf --seconds 60
~~~

## Three distinct columns of degree at least 75

Order the degrees of the distinct nonzero incidence columns as $d_1\ge d_2\ge d_3\ge\cdots$ and set $c=d_3$. While a point has degree greater than $c$, delete an inclusion-minimal member containing it. This preserves closure and reduces the total degree excess above $c$ by at least one. The initial excess is $d_1+d_2-2c$. Since $d_1+d_2<m$ in a counterexample, at least $2c+1$ members survive, all with degrees at most $c$. Further minimal deletions leave a counterexample of exactly $2c+1$ members. Hence $2c+1\ge151$ and **$d_3\ge75$**. If $d_3/m<0.45$, then $m\ge167$. The repository manuscript strengthens the second-degree conclusion of Hexagon v2. [Frequency bounds and deletion](../../../frequency/runner-up.md)
