# Exact certificate replay for the 151-set lower bound

The first package verifies the ground-size theorem through fourteen points. The second verifies all computational exclusions needed to show that a counterexample on any ground has at least **151 distinct sets**. Both packages include their pinned inputs and run offline. [Fourteen-point package](frankl14-certificate-replay.tar.gz) · [151-set package](frankl151-exact.tar.gz) · [SHA-256 digests](SHA256SUMS)

## Requirements and replay

On Linux, use Python 3.10 or later with assertions enabled, NumPy for the fourteen-point checks, GNU patch, and g++ with C++20 and signed 128-bit integer support. The 151-set verifier uses the Python standard library. Neither verifier requires an optimization solver.

From this directory, run the following in a shell with these tools on PATH. The two commands in parentheses can also be run separately. Both unpacked packages contain their own README.

```sh
set -eu
sha256sum -c SHA256SUMS
replay_dir=$(mktemp -d)
tar -xzf frankl14-certificate-replay.tar.gz -C "$replay_dir"
tar -xzf frankl151-exact.tar.gz -C "$replay_dir"
(cd "$replay_dir/ground14" && python3 -IB verify.py --archives ./archives --jobs 4)
(cd "$replay_dir/frankl151-exact" && python3 -B verify_all.py --jobs 4)
```

Each driver exits with a failure on a failed check. The success lines begin `PASS. The thirteen- and fourteen-point certificate and coverage checks completed.` and `PASS. All exact exclusions and case-coverage checks through 150 members passed.` The temporary directory holds the extracted files after replay. [Fourteen-point replay log](frankl14-exact-replay.txt) · [151-set replay log](frankl151-exact-replay.txt)

## What the checks establish

| New certificates in the 151-set package | Count |
| --- | ---: |
| Compressed orders at 137 members on 17 and 18 points, with zero or one triple | 1,348 |
| Earlier cases with one triple, split by the largest disjoint member | 36 |
| Groups of triple-free orders | 51 |
| Additional antichain cases at 147 members | 17 |
| Final conic inputs at 149 members (12 outer, 89 inner, 2 comparable) | 103 |
| **Total** | **1,555** |

The verifier reconstructs the inequalities, checks coverage, and combines the certificates with the earlier rank and prefix computations. The final conic cases use integer Gram directions and rational entropy tangents with rigorous bounds on logarithms. Every final contradiction has a strictly positive margin, including both 20-point cases where COPT was inconclusive. The written reductions relate these inequalities to union-closed families. The separate 155-set claim on fifteen points has its own verification. [Manuscript](../frankl151.pdf) · [Finite-model source used by the verifier](https://github.com/long-mathematics/frankl-union-closed-sets/tree/fe73ddea25fe686e3f79c7509e6bc6c42c03b1b2/entropy/finite)

Koňařík’s thesis credits the fourteen-point theorem to joint work with Chrastinová, Kabela and Teska. The ground-size package replays Asaka-Astronage’s separate public proof from two unmodified upstream ZIP files. It uses the published twelve-point theorem, cited local Frankl-completeness results and written reductions. An independent check found 33 stored thirteen-point margins that differ from the recomputed margins. All remain strictly positive. The default replay directly checks the small-family frequencies used at fourteen points and checks saved census logs and catalogues for an older, broader result. Add `--regenerate-lattices` to the fourteen-point command to rebuild those two historical enumerations. [Pinned upstream proof](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/RESEARCH-2026-11-28.md) · [Audit of the reductions](../../../fourteen/audit/README.md)
