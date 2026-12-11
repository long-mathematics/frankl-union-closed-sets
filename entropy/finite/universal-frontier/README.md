# Universal counterexample size

**Every counterexample has at least 151 distinct members**, using the reproduced fourteen-point theorem and exact computational certificates. On fifteen points the bound is **155**. [Universal 151](universal151/README.md) · [Exact replay instructions](universal151/certificates/README.md) · [Fifteen-point calculation](../fifteen/size153/README.md)

## Why the 137-member search suffices for 139

Choose a counterexample with as few members $m$ as possible, then as few distinct nonzero incidence columns $n$ as possible. The normalization theorem gives an odd $m$. Earlier calculations give $m\ge137$ and exclude $m=137$ on $n\le16$. The complete prefix run excludes $19\le n\le68$ at 137, and $m\ge2n+1$ bounds every possible $n$ at that size. Only $n=17,18$ remain. All triples are disjoint at 137. The following three checks cover every number of triples. [Earlier exclusions](../rank-extension/README.md) · [Prefix, input bounds, and certificates](size137/README.md)

| Ground points | Cases with at least two triples | Cases with zero or one triple |
| ---: | --- | --- |
| 17 | Exact integer contradictions at 2, 3, 4, 5 triples | Gurobi reported infeasible for 293 compressed column orders at each of 0 and 1 triples. |
| 18 | Exact integer contradictions at 2, 3, 4, 5, 6 triples | Gurobi reported infeasible for 381 compressed column orders at each of 0 and 1 triples. |

The original LP search covered 1,348 orders across these four branches. The 151-set package now verifies an exact certificate for each order. Each row of the coverage file records which LP sufficed. CPLEX independently re-solved one 17-point LP that required the full closure constraints. [Models, partition coverage and receipts](marked/README.md) · [Independent CPLEX and orbit checks](marked/audit/README.md)

## Excluding 139 members

On nineteen points, the arithmetical rank check covers four through six triples, and two further disjoint-triple certificates cover two and three. The grouped order and conic calculation eliminates zero and one triple. Its 21 successful group models cover all 544 surviving orders across the two triple counts. The prefix verification excludes every ground from twenty upward. [Group proof, solver statuses and coverage](grouped-cones/README.md) · [Nineteen-point rank screen](higher-ranks/README.md) · [Two and three triples](higher-ranks/disjoint139/README.md) · [Prefix verification](prefix/README.md)

At size 139 on sixteen points, the last star order fell to an exact certificate after splitting at a maximum-frequency point. On seventeen and eighteen points, Gurobi reduced the zero- and one-triple cases to 58 orders, and joint marked/residual Gram and entropy constraints eliminated them. On the final two branches, fixing the unique triple and splitting by the number of four-sets gave complete numerical coverage. The necessary conditions apply also to a minimum chosen within at most eighteen points. [Sixteen points](sixteen/README.md) · [Seventeen and eighteen points](size139/README.md) · [One-core grouping benchmarks](marked/tree.md)

## Excluding 141 and 142 members

The prefix calculation bounds a normalized 141-member minimum by twenty points. Previous checks cover up to seventeen points. On eighteen through twenty points, conditioning on the largest member disjoint from the unique triple gives 27 exact certificates. Fifteen other exact checks handle two through six disjoint triples. The triple-free families are excluded by marked-set Gram matrices and four-set union counts over the possible column orders. Removing an inclusion-minimal member from a 142-member failure gives a 141-member failure. [Proof, complete coverage and reproduction](universal143/README.md)

## Excluding 143 and 144 members

At 143 members, complete triple-free order coverage on 17 through 20 points, 34 exact one-triple certificates and 19 exact multiple-triple checks exclude all grounds that survive the earlier bounds. Deleting a minimal row excludes 144. [Universal 145 and reproduction](universal145/README.md) · [Exact cardinalities, projections and smaller families](universal145/minimality.md)

## Excluding 145 and 146 members

On 17, 18 and 19 points the degree-dependent entropy lower bounds and exact small-output multiplicities exclude all outstanding triple-free orders at 145. The 20-point and positive-triple cases were already excluded. Deleting an inclusion-minimal member covers 146. [All grounds, checks and numerical evidence](universal147/README.md)

## Excluding 147 and 148 members

At 147 members, the remaining 17- through 20-point grounds are excluded. The two-coordinate entropy calculation and seven pair-count identities resolve the last antichains. Deleting an inclusion-minimal set covers 148. [Universal 149 and replay](universal147/higher/README.md)

<a id="what-universal-151-would-require"></a>

## Excluding 149 and 150 members

The previous reductions leave only the triple-free antichains on 17 through 20 points and the non-antichain orders on 18 and 19 points. For the antichains, 101 conic inputs combine four-set counts, exact unions of designated four-sets and two-coordinate incidence information. For the non-antichains, weighting the empty set and conditioning on a comparable pair gives two inputs covering all 406 surviving orders. This exhausts 149 members. Deleting an inclusion-minimal member excludes 150. [Proof and combined verifier](universal151/README.md) · [Sixteen-point proof](sixteen151/README.md) · [High-dimensional verification](prefix/README.md)

## Earlier fixed-ground and rank checks

At 141 members on seventeen points, a weighted row count, fixed-order checks and disjoint-triple arguments cover all 293 orders. [Seventeen-point verification](sixteen151/seventeen141/README.md)

At 141 members on sixteen points, 31 conic groups and three exact rank certificates cover every possible number of triples. [Sixteen-point coverage at 141](grouped-cones/sixteen141/README.md)

At 149, the broad computation excludes 21 points completely. On 17 and 20 points it excludes every non-antichain order. [149-member order inventory](universal147/higher/README.md) The 149-member proof uses the integer exclusions of every positive triple count. Exactly checked integer certificates exclude one or more triples in every relevant dimension. At 145 members, every triple-free order is excluded. [Coverage at 145](universal147/README.md) · [One-triple certificates at 145–149](sixteen151/structure/disjoint-stars/README.md) · [Multiple-triple certificates](universal143/interval-multiple/README.md) In the first one-thread Gurobi pass over 127 prescribed-triple rank LPs through eighteen points for sizes 137–149, 25 were infeasible and have exact positive-multiplier certificates. The other 102 admitted fractional rank counts. The later 137-member computation covers the entire first size. A separate screen of the remaining grounds from 19 through 21 gives 32 additional exact exclusions across 85 LPs. [Higher-dimensional results](higher-ranks/README.md) · [All initial LP outcomes](rank-screen.tsv) · [Exact certificates](rank-certificates.json.gz) · [Checker](check.py)

At sixteen points and 149 members, 74 four-set union inequalities apply to every column order. Counting placements when necessary excludes the triple-free case. A triple must consist of three isolated points, and its exterior fibres help exclude the one-triple case. Exact integer certificates handle two through five triples. The calculation covers all 227 orders. A fixed-size transfer also excludes 148 and 150 members on at most sixteen points. [Full proof, records and reproduction](sixteen149/README.md) · [Local four-set enumeration](marked/stress149/union-counts/README.md)
