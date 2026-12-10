# Excluding 111 members by conditional entropy

[Appendix C, pp. 18–24](../frankl_entropy.pdf) · [Proof source](extra.tex) · [Coverage and replay script](check_receipts.py)

Choose a counterexample minimizing first the number $m$ of distinct members, then the number $n$ of distinct nonzero incidence columns. It has odd size $m\ge2n+1$ and maximum frequency $(m-1)/2$. Two external ground-set results give different starting points for the search.

| External result | Required search | Conclusion |
| --- | --- | --- |
| Vučković and Živković, *The 12-Element Case of Frankl’s Conjecture*, IPSI BgD Transactions on Internet Research 13 (2017), no. 1, 65–71 | $n\ge13$, odd $m\le95$ | $m\ge97$ |
| [Koňařík and Teska, *Franklova hypotéza*, p. 6](https://www.dml.cz/manakin/bitstream/handle/10338.dmlcz/152929/PokrokyMFA_70-2025-1_1.pdf) reporting the fourteen-element result | $n\ge15$, odd $m\le111$ | $m\ge113$ |

The fourteen-element computation is needed only for the second conclusion. Neither external computation is reproduced here. A lower bound on the size of a hypothetical counterexample leaves its existence open.

## What the search counts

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

## Replay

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
