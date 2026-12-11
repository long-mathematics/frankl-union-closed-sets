# Reproducing the fourteen-element theorem

Every finite union-closed family with a nonempty union of at most fourteen elements has an element in at least half its members. Koňařík states this as Theorem 2.7.1 in his 2024 thesis, from joint work with Jana Chrastinová, Adam Kabela and Jakub Teska. Section 2.5 outlines the case search. Section 2.6 describes verification by saved dual solutions and announces a future release of the case data and software. Koňařík and Teska report about one week of computation for their approach. We used the thesis and report to identify the original Czech calculation. The replay below uses the certificates from a second proof. [Thesis](https://hdl.handle.net/11025/57294) · [2025 article, pp. 6–9](https://dml.cz/dmlcz/152929)

On December 10, 2026 we replayed the public thirteen- and fourteen-point packages from Asaka-Astronage, the separate checkers recovered from our research notes, and a new shorter certificate for one step. The proof reduces to a separating family containing the empty set, uses the published twelve-point theorem, and invokes known local Frankl-completeness bounds. The arithmetic checks below rely on the written case reductions and on the interpretation of each inequality for actual set families. [Upstream proof and archives](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/RESEARCH-2026-11-28.md) · [Twelve-point theorem](https://ipsitransactions.org/journals/papers/tir/2017jan/p9.pdf) · [Local bounds](https://arxiv.org/abs/2301.01331)

The mathematical audit corrects the duality statement and empty-family issue in the Czech text, examines case coverage and dependencies in the separate proof, and identifies what transfers to fifteen points. [Audit of the written reductions](audit/README.md)

## Replay

The companion to the 151-set manuscript bundles both upstream ZIP files and the independent checkers for offline replay. [Download, commands and replay logs](../universal-frontier/universal151/certificates/README.md)

From the root of this repository, run the following in Bash. The upstream programs use Python 3.10 or later and a C++20 compiler for the catalogue check. The separate avoidance-row audit requires NumPy. The integer verification of the shorter certificate uses the Python standard library.

```bash
set -euo pipefail
audit_dir="$(cd entropy/finite/fourteen && pwd -P)"
(cd "$audit_dir/context" && sha256sum -c SHA256SUMS)
scratch_dir="$(mktemp -d)"
cd "$scratch_dir"
rev=f6c5304624a72fa9197aeb635c99405a8d496ed9
base_url="https://raw.githubusercontent.com/Asaka-Astronage/frankl-union-closed/$rev"
for n in 13 14
do
    curl --fail --location --retry 2 -O "$base_url/frankl-$n-publication.zip"
done
sha256sum -c "$audit_dir/context/archives.sha256"
unzip -q frankl-13-publication.zip -d 13
unzip -q frankl-14-publication.zip -d 14
outside=(14/*外側*)
module=(13/frankl-13/13元*)
fourteen=(14/*夜*/14点)
test -d "${outside[0]}" && test -d "${module[0]}" && test -d "${fourteen[0]}"
cp -R "${module[0]}" "${outside[0]}/"
proof_dir="${fourteen[0]}"
avoidance="$proof_dir/avoid-four14.zip"

python3 -IB "$proof_dir/prove_fourteen_with_prior.py"
python3 -IB 13/frankl-13/independent/referee_check.py
python3 -IB "$proof_dir/audit_fourteen.py"
python3 -IB "$audit_dir/context/replay.py" 13/frankl-13 14
python3 -IB "$audit_dir/context/independent_rho.py"
python3 -IB "$audit_dir/context/audit_avoid_four_14_15.py" "$avoidance"
python3 -IB "$audit_dir/shorten.py" "$avoidance" "$audit_dir/shortcuts.json"
```

The copy supplies a sibling module that the upstream verifier imports from the companion archive. The default `prove_fourteen_with_prior.py` verifies the saved census logs and catalogues for the older, broader triple theorem. We used that default. The upstream option `--regenerate-lattices` also rebuilds the two original enumerations. For the fourteen-point triple argument, the dedicated avoidance certificate and small frequency checks above supply the needed bounds.

| Component replayed on the workstation | Result |
| --- | --- |
| Upstream proof with earlier inputs | Completed all fourteen-point cases. The separate thirteen-point referee check passed, including 899 distinct exhaustive local checks. |
| Upstream alternate fourteen-point audit | 1,489 linear leaves and 44 direct conflicts, including 406 linear leaves in the final cases. The eight constituent checks ran separately. |
| Our earlier arithmetic checker | Read 23 pinned compressed certificates, checked all 212 linear leaves on thirteen points and minimized the seven remaining exterior layers directly. Reconstructed the fourteen-point moment caps of 194, 93 and 98 under their respective hypotheses. |
| Our earlier four-point avoidance audit | Reconstructed the admissible rows and checked case coverage. Accepted 35 cases, 38 matrices, 3,832 rows, 2,042 presence splits, 43 integer splits and 2,123 contradiction leaves. |
| Shorter fourteen-point avoidance certificate | 1,776 linear leaves with exact integer contradictions. Gurobi, CPLEX and COPT separately reported every retained leaf LP infeasible. |

For example, the cap 194 bounds the number of five-sets when the minimum nonempty size is five. The cap 93 bounds four-sets when the minimum is at least four. The cap 98 bounds four-sets when the minimum is at least three and there are at most two triples, pairwise disjoint. The scopes of individual computations and the results concerning fifteen points are in the original notes. [Arithmetic checker scope](context/replay_notes.md) · [Research note, §§4–5](context/frankl_restrictions.md) · [Workstation run excerpts](workstation.txt)

## Shortening the avoidance proof

Suppose a separating strict counterexample on fourteen points contains the empty set and a triple $S$. For every point $p_0$ outside $S$, at least fourteen **nonempty** members would have to avoid $S\cup\{p_0\}$. Upstream reduces a failure of this assertion to 38 systems of inequalities. Their nonnegative integer variables count exterior bases $K\subseteq X\setminus S$ having a specified trace family on $S$ and a specified pattern on selected exterior coordinates.

The shorter certificate changes subtrees in these same systems. Each replacement either proves a contradiction immediately or uses a new split on whether any count in a selected class is positive. In the positive branch their sum is at least one. In the other branch their upper bounds are zero. The weights may use the following additional rows. A strict counterexample has every frequency strictly below half the family size.

- For each of the triple points and each selected exterior point, twice its frequency is at most the family size minus one. Each base contributes the number of its traces containing that point to its frequency. For an exterior point present in the base, every trace contains the point after adjoining the base.
- Exactly one base is the whole exterior. For fixed incidence on $k$ specified exterior points, there are at most $2^{11-k}$ possible bases.
- The affine system selects one exterior point $p$, maximizing frequency among the members disjoint from $S$, with ties broken by full-family frequency. For exterior $i$, let $Q_i$ be the union of all bases omitting $i$. A base omits $i$ exactly when it is a subset of $Q_i$, so separation makes the $Q_i$ distinct. For $i\ne p$, $Q_i$ contains $p$. Otherwise every occurrence of $p$ implies $i$, and separation makes the implication strict in the full family, contradicting the choice of $p$. Thus the affine model can require exactly ten bases in its class for these distinguished $Q_i$.

At a leaf, the checker sums available inequalities with positive integer multipliers. For the resulting left side it computes the exact minimum over the variable bounds. A minimum strictly exceeding the combined right side proves infeasibility. In this run 155 subtrees received a different presence split and one closed at its root. The total fell from 2,123 to 1,776 linear leaves, a reduction of 347 (16.34%) in this lemma. In three interleaved runs of the same integer tree checker on the preloaded 38 systems, median CPU time for visiting and verifying all leaves fell from 1.157 s to 0.982 s. This timing covers the avoidance-tree walk alone. The shorter certificate uses eleven exterior points. The separate transfer of the original certificate to fifteen total points is in the [archived avoidance audit](context/audit_avoid_four_14_15.py).

## Using optimizers

With the variables from the replay commands still set, run the following in environments with the corresponding solver Python bindings and licenses. Discovery asks Gurobi for dual rays, reconstructs integer weights and checks them exactly before recording them. `resolve.py` exports the allowed rows and bounds for every retained leaf as a continuous LP with zero objective. Each selected solver solves those LPs afresh from the inequalities. The workstation runs used Gurobi 14.0.0, CPLEX 22.2 and COPT 8.0.7. The integer contradiction at each leaf can also be checked with `shorten.py` alone.

```bash
python3 -B "$audit_dir/shorten.py" "$avoidance" "$scratch_dir/discovered.json" --discover
python3 -IB "$audit_dir/shorten.py" "$avoidance" "$scratch_dir/discovered.json"
python3 -B "$audit_dir/resolve.py" "$avoidance" gurobi
python3 -B "$audit_dir/resolve.py" "$avoidance" cplex
python3 -B "$audit_dir/resolve.py" "$avoidance" copt
```

The [original research bundle](context/README.md) includes its own SHA-256 manifest, mathematical derivations, overlap bounds and historical run logs. Its discussion of the availability of the thesis reflects the earlier review. The attribution above incorporates the supplied thesis itself.
