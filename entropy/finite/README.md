# Minimum counterexample size

[Rank counts and entropy](rank-entropy/frankl_rank_entropy.pdf) · [Proof and verification guide](rank-entropy/README.md) · [Larger ground sets](rank-entropy/large/replay.md)

Let $m$ count distinct sets, including the empty set if present, and $n$ count distinct nonzero incidence columns. The following member counts use Frankl’s conjecture through fourteen points. Koňařík’s thesis states that theorem, and Asaka-Astronage gives a separate computational proof. We replayed the latter’s thirteen- and fourteen-point certificates using the published twelve-point theorem and the written reductions. [Thesis, Theorem 2.7.1](https://hdl.handle.net/11025/57294) · [Replay and dependencies](fourteen/README.md)

The [new draft](../../research/finite161/README.md) proposes a minimum of **161 members on any ground**. The [fifteen-column continuation](../../research/fifteen199/README.md) gives at least 199 members on that ground. The [ongoing research page](../../research/ongoing.md) describes the remaining problems.

| Scope | Earlier minimum number of members |
| --- | ---: |
| Any number of points | [**151**](universal-frontier/universal151/README.md) |
| At most 16 points | **151** |
| 15 points | **155** |

For each row, minimize $m$ and then $n$ within the specified range. The minimum is odd and $m\ge2n+1$. The [fixed-size certificates](rank-entropy/fixed.txt) exclude the odd candidates through 141 on 15 points, 135 on 16 points, and 133 on 17 and 18 points. The [prefix search](rank-entropy/large/replay.md) covers the remaining dimensions through 133. The extension excludes 143 and 145 on 15 points, 137 on 16 points, and 135 in every remaining dimension. The new integer rank-count certificates also exclude 147 and 149 on fifteen points. The marked-profile and conic computations exclude 151 on fifteen points, and the higher-dimensional search excludes the final 137-member cases on seventeen and eighteen points. At 139 members, grouped marked-order LPs and joint Gram matrices exclude sixteen through nineteen points. A separate prefix calculation covers every larger ground. The grouped constraints and disjoint-triple certificates also exclude 141 on sixteen points. [Sixteen points at 141](universal-frontier/grouped-cones/sixteen141/README.md) · [Nineteen-point exclusion](universal-frontier/grouped-cones/README.md) · [Sixteen-point exclusion](universal-frontier/sixteen/README.md) · [Seventeen- and eighteen-point exclusions](universal-frontier/size139/README.md) · [Universal coverage](universal-frontier/README.md) · [Exact rank replay](fifteen/integer-ranks/README.md) · [Previous fixed-size and prefix exclusions](rank-extension/README.md)

At 141 members the prefix calculation bounds the ground by twenty. The seventeen-point verification and the new exclusions on eighteen through twenty points close the last possibilities. Removing a minimal member of a 142-member counterexample would produce a 141-member counterexample. The subsequent 143-member exclusions on 17 through 20 points give the universal bound of 145. [141-member verification](universal-frontier/universal143/README.md) · [143-member verification and exact-size assumptions](universal-frontier/universal145/README.md)

At 145 members the three remaining triple-free cases on seventeen through nineteen points are excluded, giving a universal minimum of 147. At 147 members the remaining compressed orders on 17 through 20 points are also excluded, giving **149** universally. [Order and triple-count coverage at 147](universal-frontier/universal147/higher/README.md) On fifteen points the same local output counts close the triple-free case at 153 members, and the other triple counts have integer certificates. This gives a fifteen-point minimum of 155. [Universal bound](universal-frontier/universal147/README.md) · [Fifteen-point bound](fifteen/size153/README.md)

At 149 members the remaining triple-free cases on 17 through 20 points are excluded. The calculation uses up to four distinguished four-sets, the entropy of two-coordinate patterns, and a weighted empty member. All 103 final cases have exact certificates, as do the earlier numerical exclusions needed for the universal bound. Deleting a minimal member excludes 150, giving **151 on an unrestricted ground**. [Proof](universal-frontier/universal151/README.md) · [Both certificate packages and replay commands](universal-frontier/universal151/certificates/README.md)

The 16-point verification covers every triple count and every compressed order at 143, 145, 147 and 149 members. Together with the earlier lower bound and the even-size reduction, this excludes every size through 150 on at most sixteen points. [Proof and checks for 143, 145 and 147](universal-frontier/sixteen151/README.md) · [149-member check](universal-frontier/sixteen149/README.md) · [Seventeen-point exclusion at 141](universal-frontier/sixteen151/seventeen141/README.md)

For a counterexample on fifteen distinct incidence columns, at least **27** members have sizes 3–5 and at least **39** have sizes 3–6. Using the fourteen-point theorem strengthens these lower bounds to **33** and **59**. The 62 rational certificates cover all family sizes. [Principal-filter inequalities and replay](../../research/feedback/ranks/README.md) · [Earlier rank-and-entropy manuscript](rank-entropy/README.md) · [Fifteen-point results and open cases](fifteen/README.md)

The [degree-cap induction](../../research/feedback/README.md) proves upper family sizes of 152, 154, 157, 159, 162, 164, 167 and 169 at maximum degrees 75 through 82, respectively. Earlier cap bounds force more directional edges and strengthen the next entropy calculation. The exact replay covers every ground with 96 certificates and 394 scalar cases. In a globally minimum counterexample of odd size from 151 through 159, choosing a representative with the fewest distinct nonzero columns and applying stable compression restricts every star to at most three vertices, including its center. The [new cap table](../../research/finite159/README.md#consequences-for-degree-caps) extends this calculation through degree 85. [Compressed-order proof](../../research/feedback/orders/star_note.md) · [Research note](../../research/feedback/frankl_feedback.pdf)

In a counterexample with $n\ge15$ and a triple $S$, the avoidance argument requires at least 14 nonempty members disjoint from $S\cup\{p\}$ for every point $p$ outside $S$, and at least 32 nonempty members disjoint from $S$ on fifteen points. [Support and dimension bounds](fifteen/avoidance/README.md) Separately, counting overlapping triples shows that all triples must be disjoint when $m\le230$, and two triples can meet in at most one point when $m\le268$. [Assumptions, proofs and bounds by parity](fourteen/context/frankl_restrictions.md)

### Reproduce the rank and entropy results

Run the following from the repository root with Python 3.10 or later and `g++` supporting C++17 and signed 128-bit integers. The original rank-and-entropy replay checks 213 rank certificates and reruns the larger-dimension search. The feedback replay additionally checks the strengthened degree-cap, small-member and compressed-order results. The [separate ground-set replay](fourteen/README.md) checks the certificates through fourteen points starting from the twelve-point theorem.

```bash
python3 entropy/finite/rank-entropy/replay.py
python3 -B entropy/finite/rank-extension/check.py
python3 -B entropy/finite/fifteen/integer-ranks/check.py
python3 -B research/feedback/replay.py
```

## Earlier prefix search with two residual pairs

[Extended proof](extended/finite_plus.md) · [Full draft, Chapter 5](../frankl_entropy_extensions.pdf) · [C++17 search](extended/finite_plus.cpp) · [Combined log](extended/finite_plus.log) · [Audit and replay](extended/check_finite.py)

Choose a counterexample minimizing first the number $m$ of distinct members, then the number $n$ of distinct nonzero incidence columns. Its size is odd, $m\ge 2n+1$. The prefix search uses the following ground-set results as starting points.

| External starting point | Odd sizes excluded at the minimum | Consequence |
| --- | --- | --- |
| Vučković and Živković, *The 12-Element Case of Frankl’s Conjecture*, IPSI BgD Transactions on Internet Research 13 (2017), no. 1, 65–71 | Through 99 for $n\ge13$ | **$m\ge101$** |
| [Koňařík and Teska, p. 6](https://www.dml.cz/manakin/handle/10338.dmlcz/152929) and [Koňařík’s thesis, Theorem 2.7.1](https://hdl.handle.net/11025/57294) reporting the fourteen-element result | Through 115 for $n\ge15$ | **$m\ge117$** |

The prefix computation alone left $(m,n)=(117,15)$ unresolved. The [rank certificate for that pair](rank-entropy/dual/15-117.json) now excludes it under the same minimality hypotheses.

### Extended verification

The [sparse-family computations](../../sparse/README.md) cover $n=13,14$ through $m=93$ and $n\ge15$ through $m=107$. Section 3 of [Entropy and coordinate deletion](../deletion/frankl_general.pdf) proves the two-residual-pair condition used in the strengthened search. [The five-trace argument](extended/two_edges.md) describes directions with exactly two such pairs. This last restriction is independent of the finite exclusion.

The extended log contains 87 invocations, including all 72 parts at $(m,n)=(115,15)$. The checker audits the run parameters, shared prefixes, disjoint parts, totals and log hash. Only counts after depth three are summed over parts. Selected totals are shown below.

| $m$ | $n$ | Fourth profiles tested | Passed at depth four | Completed fifth profiles |
| ---: | ---: | ---: | ---: | ---: |
| 99 | 13 | 55,510,150 | 8,219,863 | 0 |
| 113 | 15 | 131,269,666 | 27,064,218 | 0 |
| 115 | 15 | 495,286,108 | 110,902,101 | 0 |
| 117 | 16 | 29,253,433 | 6,132,745 | 0 |

Run from the repository root. The default checks the log and reruns one small case. The last command rebuilds the executable and compares every extended invocation against the log. It is substantially more expensive. Set `CXX` to use another compiler with signed 128-bit support. Use the same executable for all parts of a group.

```bash
python3 entropy/finite/extended/check_finite.py --logs-only
python3 entropy/finite/extended/check_finite.py
python3 entropy/finite/extended/check_finite.py --replay --jobs 6
```

To repeat the underlying sparse exclusions as well, follow [the original finite replay](../../sparse/README.md). The earlier Appendix C runs below provide separate checks with different pruning. Their counts should be compared with their own verifiers.

## Earlier Appendix C computation

[Appendix C, pp. 18–24](../frankl_entropy.pdf) · [Proof source](extra.tex) · [Coverage and replay script](check_receipts.py)

These runs give $m\ge97$ under the twelve-element theorem and $m\ge113$ under the fourteen-element result.

### What the earlier search counts

Remove the full union and the $n$ largest avoiding members. Appendix C proves that at least five pairs of rows differ only at each coordinate and at least two such pairs remain after removal. A profile counts the remaining rows in each cell of a prefix of at most five greedily chosen coordinates. The search rejects profiles using necessary conditions. A surviving profile alone would not establish a counterexample.

- [finite109.cpp](finite109.cpp) uses conditional entropy and reverse coordinate deletion. After deleting $t$ coordinates at least $\lceil3t/2\rceil$ rows have merged. If a minimum-edge deletion merges $d$ pairs, the next one merges at least $\lceil d/2\rceil$. Partial refinements reserve the minimum cost of all interactions with assigned cells.
- [finite111.cpp](finite111.cpp) also counts small projected cells. Every nonempty proper subset of the $s$-cube has at least $s$ edges to its complement. This bounds the number of internal edges available at the next deletion.

| $n$ | $m$ | Completed fourth profiles | Accepted fourth profiles | Completed fifth profiles |
| ---: | ---: | ---: | ---: | ---: |
| 13 | 95 | 4,224,110 | 1,018,095 | 0 |
| 14 | 95 | 9,568 | 1,163 | 0 |
| 15 | 109 | 7,110,545 | 2,472,346 | 0 |
| 15 | 111 | 67,633,044 | 17,580,295 | 0 |
| 16 | 111 | 681,710 | 138,218 | 0 |

### Replay of the earlier runs

Run these commands from the repository root. The first checks the recorded runs. The second compiles both C++17 programs into a temporary directory and repeats the full search, with up to six concurrent processes. Set `CXX` to select a compiler supporting signed 128-bit integers. The default is `g++`. The full search is substantially more expensive than the short checks.

```bash
python3 entropy/finite/check_receipts.py
python3 entropy/finite/check_receipts.py --replay --jobs 6
```

[109.log](109.log) contains the nine runs through 109 for $n\ge15$. [111.log](111.log) contains ten runs covering 111 for $n\ge15$ and the additional small dimensions needed for 97. Each block ends with the raw PASS record from the executable. The seven fields are minimum and maximum $n$, minimum and maximum odd $m$, depth, zero-based part number, and total parts. A run with no third-level candidates can consist of the PASS line alone. An unresolved branch stops the program with a nonzero exit code.

At $(15,109)$ and $(15,111)$ the accepted third profiles are partitioned by serial number into five and six parts respectively. Use the **same executable** for every part of each group. Ties in the order of masks can be implementation-dependent. The first three levels repeat across parts. Only counts from depth four onward are added. The checker validates the complete plan, both ranges of admissible $(n,m)$, the common prefixes and the totals above.

To run a smaller example directly, compile from this directory.

```bash
g++ -O3 -std=c++17 finite111.cpp -o /tmp/frankl-finite111
/tmp/frankl-finite111 16 18 111 111 5
```

The [earlier finite search](../../sparse/README.md) uses a weaker deletion condition. Its logs and programs are independent of this replay.
