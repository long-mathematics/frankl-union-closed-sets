# A lower bound of 203 sets for a counterexample to Frankl's conjecture

Computer-assisted proof · Christopher D. Long · 12 December 2026

Given a finite union-closed family of at most **202 distinct sets** with nonempty union, some point occurs in at least half its members. Count the empty member if present. A counterexample would have at least three distinct nonzero incidence columns of degree at least 101, by the trimming argument in the paper. Frankl's conjecture remains open.

This directory extends the [179-set paper](https://hexagonmath.org/2612.01184v4). Choose a counterexample of minimum size, breaking ties by the number of distinct nonzero columns. Include the empty set by replacing a minimal member if necessary. The minimum is odd, since a minimal deletion from an even failure preserves strict failure. The [earlier calculation](../finite179/README.md) leaves twelve odd sizes from 179 to 201. The [fourteen-point theorem](../../entropy/finite/fourteen/README.md) leaves at least fifteen columns.

* **At least sixteen columns.** The [quadratic tilt proof](tilt/README.md) handles all odd sizes from 33 to 201 together in two ranges. It needs no earlier computational bound. The [integer verifier](tilt/bounds.py) uses 184 inequalities on parameter boxes. Seventeen boxes use the [triangle test](tilt/triangle.py). See the [log](tilt/replay.txt).
* **Fifteen columns.** The [case selector](fifteen/select15.py) uses 150 certificates already in the repository. It reconstructs the original integer margins and also applies the [second evaluator](../finite179/alternative.py), which shares the constraint generators. All margins are positive. The [marked-output correction](../finite179/notes/MARKED-OUTPUTS.md) is essential. The older logs include superseded cases.

## Which fifteen-column cases count?

Use the [overlap exclusions](../../entropy/finite/fourteen/context/frankl_restrictions.md) and [triple isolation](../feedback/triple-support.md) at the size under consideration. For all twelve sizes, first exclude centers with at least three leaves and then those with two leaves, using the two [replacement cases per size](fifteen/marked.margins). In every other order the least possible marked rank is 13. The sampled splits reach at most 12.

| Remaining orders | Selection | Leaves |
|---|---|---:|
| 179 through 197 | [No comparabilities or at least one](fifteen/15.margins), by exact triple count. Split the comparable one-triple case at 195 and 197 by the number of leaves. At 197 split the one-leaf and antichain cases by the entropy score. | 114 |
| 199 and 201 | [All remaining orders](fifteen/171.margins) for each of zero through five triples | 12 |

Five disjoint triples use the entire ground and preclude a comparison. The first line contributes ten times eleven plus four extra leaves. See the [fifteen-column proof](../fifteen199/README.md), [avoidance proof](../../entropy/finite/fifteen/avoidance/README.md) and [crossed splits](../finite179/notes/crossed-splits.md). Only the indicated sizes are needed. The two numerators on each certificate line of the margin files use denominator $10^{48}$. Both evaluators attain their minimum at 201 sets and five triples, with margin greater than 0.8509.

## Replay

Run from this directory on Linux with Python 3.11 or later and assertions enabled. The large-ground test uses only the standard library.

~~~sh
set -e
sha256sum -c SHA256SUMS
(cd tilt && python3 -IB check.py && python3 -IB audit.py) | diff -u tilt/replay.txt -
~~~

For the previous stages follow the [v4 guide](../finite179/manuscript/README.md#checking-the-proof). Its earlier stages supply the seven-point table, trace inequalities and other inputs. Follow the [avoidance instructions](../../entropy/finite/fifteen/avoidance/README.md#reproduction) for the additional 25 DRAT proofs at 197 sets. See the [avoidance log](fifteen/avoidance.log) and [overlap log](fifteen/overlap.log). To recheck the retained leaves separately, run the following from this directory. It leaves the scratch directory available for inspection.

~~~sh
set -e
src=$PWD
tmp=$(mktemp -d)
(cd ../finite179 && sha256sum -c sources.sha256)
mkdir "$tmp/research"
cp -r ../finite159 ../finite161 ../fifteen199 "$tmp/research/"
cp ../finite179/alternative.py ../finite179/orbits.txt fifteen/select15.py "$tmp/"
for p in 171 marked; do
  python3 -m zipfile -e ../finite179/Frankl-"$p"-*verification.zip "$tmp/$p"
  (cd "$tmp/$p" && sha256sum -c SHA256SUMS)
done
cd "$tmp"
(cd research/fifteen199 && sha256sum -c SHA256SUMS)
for p in 15 171 marked; do
  python3 -IB select15.py "$p" > "$p.margins"
  cmp "$p.margins" "$src/fifteen/$p.margins"
done
~~~

The replays check finite computations. Their applicability depends on the written reductions, including the earlier mathematical inputs. The manuscript and verification materials were prepared with OpenAI Codex assistance.
