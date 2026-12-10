# The 137-member frontier

Suppose a counterexample minimizes the number of members $m$, then the number of distinct nonzero incidence columns $n$, and $m=137$. The theorem through fourteen points and the earlier rank certificates exclude $n\le16$. The prefix replay here excludes every $19\le n\le68$, and minimality gives $m\ge2n+1$, so $n>68$ is impossible. The only remaining ground sizes are $n=17,18$, where the normalized family can have **at most one triple**. The contributions of this directory leave the general lower bound at **137**. [Earlier minimum and normalization](../../rank-extension/README.md) · [Plain rank screen](../rank-screen.tsv)

| Ground size | Triple counts excluded here at $m=137$ | Overlap with the plain rank screen |
| ---: | --- | --- |
| 17 | 2, 3, 4, 5 | 4, 5 |
| 18 | 2, 3, 4, 5, 6 | 4, 5, 6 |

The overlap theorem forces the triples to be pairwise disjoint at this family size and dimension. The inputs are the fixed-size rank model and the disjoint-triple completion inequalities. For a member meeting $r_i$ triples in $i$ points, adding any selection of incomplete triples produces a member of a known rank and profile. Counting such completions in both directions gives linear inequalities, as does counting pairs with the unions of selected triples. The method applies at general $n$ by counting the $n-3J$ exterior points. The profile variables count residual and marked members, with total masses $L=m-n-2$ and $n+1$. The fixed-size model uses its previously derived lower bound of eight on a triple’s maximal avoiding support. The nine weighted contradictions verify without adding a fifteen-point small-member bound or a dimension-specific improvement of the lower bound on disjoint members. [Overlap and avoidance hypotheses](../../fourteen/context/frankl_restrictions.md) · [Fixed-size rank construction](../../rank-extension/README.md) · [Completion count](../../fifteen/integer-ranks/README.md#completing-disjoint-triples)

Run `python3 -B check.py` here with assertions enabled and Python 3.10 or later. The verifier reconstructs the model and checks a strict positive contradiction at each indicated triple count using integer arithmetic. Gurobi supplied the candidate multipliers. In separate exploratory zero-triple runs at $n=17,18$, the continuous relaxations were feasible, and mixed-integer models imposing exact residual rank-count products reached their 20-second limits without finding a feasible point or proving infeasibility. [Exact weights](proofs.json.gz) · [Checker](check.py) · [Recorded output](replay.txt)

## Prefix replay

The patch extends the existing prefix program’s argument and table limits from $(m,n)=(135,67)$ to $(137,68)$, with the same depth-five inequalities and branching. Prefix cells have size at most 68, pair products at most $68^2=4624$, and output capacities at most 137. The diagonal and capacity loops and their arrays are enlarged to these limits. The unchanged $14400$ pair-product table suffices. Over the supported argument range $N=m-n-1\le123$, so the existing 128-entry two-bit capacity index and 256-entry working arrays still suffice. The largest diagonal minimizer count is at most $2\cdot68-1=135$. The original proof of the entropy and signed-integer arithmetic bounds applies with 68 in place of 67; the dynamic-program product is below $5\cdot10^{18}$. [Original prefix proof, arithmetic and implementation](../../rank-entropy/large/replay.md) · [Parameter and table patch](prefix.patch) · [Recorded output](prefix.log)

From this directory, apply the patch to a temporary copy, build and replay the sweep as follows.

```bash
set -euo pipefail
run_dir=$(mktemp -d)
trap 'rm -rf "$run_dir"' EXIT
patch --batch --silent -o "$run_dir/finite137.cpp" ../../rank-entropy/large/finite135.cpp < prefix.patch
g++ -O3 -std=c++17 "$run_dir/finite137.cpp" -o "$run_dir/prefix137"
"$run_dir/prefix137" 19 68 137 137 5 | diff -u prefix.log -
```
