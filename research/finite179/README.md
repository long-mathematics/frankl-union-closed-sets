# Verification of the 179-set lower bound

12 December 2026 · [Manuscript](manuscript/README.md) · [PDF](manuscript/frankl179.pdf) · [Hexagon v4](https://hexagonmath.org/2612.01184v4) · [203-set extension](../finite203/README.md) · [Earlier proof](../finite161/manuscript/README.md)

**Verdict.** The corrected computer-assisted argument establishes Frankl's conjecture for families of at most 178 distinct finite sets with nonempty union, counting the empty set when present, subject to the inputs of the previous proof. A counterexample must have **at least 179 sets**. The 203-set extension covers the next twelve odd sizes.

A [subsequent five-set estimate](../restrictions/finite179.md) tightens the constraints in some branches at size 179. It is separate from the certificates below and predates the 203-set extension.

## Proof and inputs

Start with the [marked-output correction](notes/MARKED-OUTPUTS.md). Then read the arguments for [crossed splits](notes/crossed-splits.md), [rank products](notes/rank-products.md), [column distances](notes/columns.md), [five-element rows](notes/five.md) and [principal ideals](notes/README.md). The archives preserve complete runs, including superseded cases. The table below counts only the branches used for the 179-set bound.

## Checks performed

The verification used the [pinned repository](https://github.com/long-mathematics/frankl-union-closed-sets/tree/855edc6123cb7e6ece6f678cb31e49380284e1de/research) and the six December 12 review packages identified in `sources.sha256`. The preceding 161-set audit had run the ground, 151-set and two rank replays. The relevant code and archives are unchanged between that baseline and the pinned input. The earlier audit used the saved historical lattice census with direct small-frequency checks. Published mathematical inputs include the [Chase–Lovett entropy inequality](https://arxiv.org/pdf/2211.11689) and [Pulaj–Wood local bounds](https://arxiv.org/pdf/2301.01331). This is a computer-assisted audit. It relies on the prior reductions and results, and does not constitute a formal proof.

Every manifest passed. The fifteen-column replay, the five successive size replays and the marked-output replay all reproduced the archived logs byte for byte. A second implementation recomputed the relevant margins using a different harmonic recurrence, explicit marked rows, Decimal logarithms and independently accumulated residuals. That check shares the linear-system generators. The two calculations agree on positivity for all **1,201** retained leaves. The second calculation regenerates the branch trees from certificate headers and split files. The census checks star multisets and triple counts against the resulting cover, including the replacement cases.

| Minimum size tested | Certificates retained | First column count covered by prefix search |
|---:|---:|---:|
|161|24|25|
|163|37|25|
|165|50|25|
|167|64|25|
|169|66|25|
|171|123|26|
|173|172|26|
|175|361|26|
|177|304|26|

The row for 177 members combines 300 new leaves on 16–25 columns with four on 15 columns. The smallest margin of the 300 was approximately **0.02314134982374454** at 22 columns and two triples. The full numerator over 10^48 is in `logs/179.log`. An even minimum is impossible. In particular, deleting a minimal member at 178 preserves closure and the top, leaving maximum degree at most 88 among 177 members.

## Two points that matter for reproduction

* **Use the marked-output supplement.** For ordinary rank counts F and marked counts S, the sampled population at a possible marked output of rank u is F(u) + S(u). The terminal partner bin must also count the mixed ordinary–marked pairs. The atom bound must keep S(n−5) when a four-leaf center is possible. The audit checked the affected coefficients and the 42 replacement leaves needed here. The old 15-column branches are used only with at most one leaf per center, including at 177. For sizes 161–175 the same restriction applies on 16 columns, and the 17-column branches retain at most two leaves per center. The direct 177 calculation on 16–25 columns includes the corrected terms. No replacement is needed in the 161-set paper itself.
* **Count pairs inside each principal ideal.** If T ordinary members lie inside U, all pairs from them and the empty row of weight c give nonempty mass T² + 2cT. The total includes marked outputs. Discarding their mass gives a lower bound. The audit reconstructed the coefficients of the summed inequality, its gap refinements and the entropy group totals. The quadratic bounds also passed 38,625 tests at the worst allowed first moment. The direct OR check independently tested the score restrictions on two and three columns with numerical slack. The exact integer replays remain the basis for these decisions.

## Repeating the audit

Use GNU C++17 and Python 3.11 or later with assertions enabled. Run the commands below on a fresh copy of this directory with the six ZIP files present. Copy the three directories from the parent directory with `mkdir -p research && cp -r ../finite159 ../finite161 ../fifteen199 research/` when working inside research/finite179. Alternatively, extract those paths here from the pinned repository. The scripts use the supplied `orbits.txt` from the preceding independent enumeration. To regenerate it use `g++ -std=c++20 -O3 orbit.cpp -o orbit && ./orbit > orbits.txt`.

```sh
set -e
sha256sum -c sources.sha256
for p in 171 173 175 177 179 marked; do
  python3 -m zipfile -e Frankl-$p-*verification.zip "$p"
  (cd "$p" && sha256sum -c SHA256SUMS)
  (cd "$p/research/crossed" && python3 -IB check.py -j 5) > "logs/$p.log" 2>&1
  cmp "logs/$p.log" "$p/research/crossed/replay.txt"
done
(cd research/fifteen199 && sha256sum -c SHA256SUMS &&
 python3 -IB verify15.py > ../../logs/15.log 2>&1 &&
 cmp replay.txt ../../logs/15.log)
for p in 15 171 173 175 177 179 marked; do
  python3 -IB alternative.py "$p" > "logs/alt$p.log"
done
python3 -IB census.py
python3 -IB ideal_audit.py
g++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all direct.cpp -o direct
./direct
```

Additional source-package audits were run from the corresponding verifier directories. The names of their scripts appear in the log filenames. The replays also process certificates for other research questions. The verdict here covers only the stated member bound.
