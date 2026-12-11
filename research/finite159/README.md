# Complementary partitions and a 159-set lower bound for Frankl’s conjecture

Research draft for independent review · 11 December 2026 · [Ongoing research](../ongoing.md)

**Proposed computer-assisted theorem.** Let $\mathcal F$ be a finite union-closed family of distinct finite sets with nonempty union. Count the empty set if present. Under the mathematical inputs listed below, if $|\mathcal F|\le158$, some point occurs in at least half the members. On at most 17 distinct nonzero incidence columns the same holds through 160 members.

The proof extends the [151-set argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/universal-frontier/universal151/frankl151.tex). The result with 159 as a lower bound is a new calculation in this draft. The unrestricted conjecture remains open. The arithmetic was checked independently of the discovery optimizer. The mathematical reductions and their implementation still warrant independent review.

## What survives at 159

**Update.** The [161-set continuation](../finite161/README.md) covers the remaining cases listed below and raises the third-degree bound to 80. This page records the first stage and its separate replay.

Minimize the number of members and then the number of distinct nonzero columns, and stabilize the column order. At 159 members only the following possibilities survive these certificates. A triple is a three-element member in this representative.

| Distinct columns | Possible number of triples | Additional restriction |
|---:|---:|---|
| 18 | 0, 1, 2, 3 | At 3 there must be two strictly comparable columns |
| 19 | 0, 1, 2 | |
| 20 | 0, 1 | |

These are necessary conditions. No family realizing any entry has been found. A restriction on the stabilized representative need not hold for every original family of that size.

## What made the difference

1. A member split into two disjoint members gives more information than its size. Several such splits force the complements of all blocks in their common refinement. Counting the resulting ordered pairs gives inequalities valid in every dimension.
2. On eight points the verifier enumerates the unions forced by all the balanced splits. Just **25** minimal vectors suffice for the complete counts used here. In the tightest 157-member calculation the ordered pair counts matter even when the induced numbers of sets at each rank are already constrained.
3. For larger outputs one can sample a few splits. An incidence involving a smallest side survives with probability at most the sampling fraction. This gives a linear bound even when the full number of splits is unknown. This extra step is used only in the 159-member refinement.
4. A pair of columns either pays a specified amount of the entropy lower bound or every pair has a restricted intersection. In the second case a single quadratic inequality for the intersections becomes a linear inequality in the ordered row counts. One threshold covers an entire class of orders.
5. For the feedback calculation a proved smaller cap forces more directional edges at a larger cap. The verifier checks the induction in increasing order.

[Proof and model audit](proof.md) · [Height and fast witness tests](height.md) · [Replay log](logs/extension.txt)

## Consequences for degree caps

Write $B(D)$ for the largest possible family size when every point has degree at most $D$. Only upper bounds are asserted. The comparison is with the [earlier feedback table](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/README.md).

| $D$ | Earlier upper bound | New upper bound |
|---:|---:|---:|
| 75 | 152 | 150 |
| 76 | 154 | 152 |
| 77 | 157 | 154 |
| 78 | 159 | 156 |
| 79 | 162 | 160 |
| 80 | 164 | 162 |
| 81 | 167 | 165 |
| 82 | 169 | 167 |
| 83 | | 170 |
| 84 | | 172 |
| 85 | | 174 |

The maximum frequency is **strictly above 49% through 169 members** and **strictly above 48% through 179 members**. At each size, take the first cap whose upper bound still permits that size, or 86 if none does.

In any counterexample the **third-largest degree is at least 79** after equal columns are identified. Indeed, write the degrees in descending order and put $c=d_3$. Until every degree is at most $c$, choose a point above cap and delete a minimal member containing it. Such a member cannot be a union of two retained proper subsets. Each deletion lowers total positive excess by at least one. Since $d_1+d_2<m$, at least $m-d_1-d_2+2c\ge2c+1$ members remain. This contradicts $B(c)\le2c$ if $c\le78$. Thus $d_3/m<0.45$ requires at least 176 members.

## Replay

Run from the repository root with

```sh
cd research/finite159
sha256sum -c SHA256SUMS
python3 -IB verify.py
python3 -IB audit.py
python3 -B test_height.py
```

The extension requires Python 3.10 or later with assertions enabled and GNU C++17 with signed 128-bit integers and the undefined-behavior sanitizer. The checksum command verifies the files. `verify.py` checks the size and cap proof. The separate `audit.py` independently rebuilds the eight-point table by checking point coverage and exercises a negative control on the smallest universal margin. See [audit.txt](logs/audit.txt). `test_height.py` compares two formulations of the height test. No solver, NumPy, or network access is required for these commands. The primary verifier compiles into a temporary directory. It checks 132 certificates at sizes 151–157, 54 further certificates at size 159, and 96 degree-cap certificates plus 359 scalar cases. It also reruns the trace, four-set, balanced partition, star, and large-ground checks.

The log lists integer contradictions with denominator $10^{48}$. Positivity is the test. The magnitudes depend on how an inequality was scaled. The numerical discovery tool `discover.py` uses the MOSEK Fusion API, NumPy and SciPy. For example, in that environment one may run `python3 -B discover.py 18 157 2 cmp 3 32 410` in a **copy** of the package. A successful run writes the corresponding certificate, which may change its checksum. Optimization is unnecessary for review.

## Mathematical inputs and provenance

The baseline for the calculation was revision `5acbff3`. The final reference revision [859454f](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/README.md) includes the additional height and generator work. The new height manuscripts are used only in the separate height note.

* The [two upstream archives](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/universal-frontier/universal151/certificates/README.md) supply the theorem through fourteen points and the exclusions through 150 members. Their published SHA-256 values were checked and both offline replay drivers passed locally. The logs are [ground.log](logs/ground.log) and [base.log](logs/base.log). The archives themselves are available from the linked repository. Run the commands in its guide for a full upstream replay. The historical lattice census was used in its default archived mode.
* The proof uses the written [normalization, rank and cube arguments](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/rank-entropy/rank.tex), [triple disjointness through 230](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/fourteen/context/frankl_restrictions.md), [four-point avoidance](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/fifteen/avoidance/README.md), the [local capacity table](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/entropy/finite/rank-extension/check.py), and the [feedback lemmas](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/README.md). The [Pulaj–Wood configurations](https://arxiv.org/pdf/2301.01331) supply several of the local caps. The entropy input is [Chase–Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689). See the proof note for the exact uses.
* The core model, entropy recurrence, trace enumeration, four-set enumeration, star test, and prefix program are adapted from or reproduced from the repository. The new code extends their constraints and verifies the accompanying certificates. This research draft and software were prepared with AI assistance.
