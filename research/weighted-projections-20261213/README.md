# Labelled resampling, weighted projections, and the true infimum

Research handoff, 13 December 2026. Internal proof audit, not external refereeing or formal verification. All logarithms are natural. Frankl's conjecture remains open.

This directory records the work developed after the fixed-parent resampling draft at c8bed6943a20d077065979487f7bc8d62a388ea7. It is separated from the earlier certificates to avoid conflicts with ongoing work. Read the audit before relying on the numerical claims.

## Reading order

- [Audit report](audit.txt): signal-selection repair, withdrawal of a limiting interpretation, stronger exact product-entropy inequality.
- [Revised true-infimum manuscript](infimum-revised.txt): random trace/product-descent argument and its strengthened rate. Does not depend on the large resampling verifier.
- [Revised weighted projection manuscript](weighted-revised.txt): labelled comparison, finite-size bounds, dual weights, and conditional finite projection theorem.
- [Preliminary labelled resampling and incidence-rank manuscript](labelled-preliminary.txt): earlier interpolation, graded rank and rate-distortion work. Preliminary and not a substitute for the two revised manuscripts; the numerical constants in it have been superseded. Its general semiring/union-sensitive claims require separate audit.

The .txt files are complete page-text extractions, not original TeX; displayed formulas, superscripts and symbols may be imperfect. The original PDFs and source archives are retained in the project author's ChatGPT Library. Source archive names and SHA-256 digests (original bytes) are:

- frankl-audit-source.zip: 8dbb177d50263be7d77f954cc1ff7c3df64cde59a88fdd8fbe730c4a705822b5
- frankl-labels-source.zip: aa2e84c2826210cf872b1af288ed6a8d4567c27dd5c3f2eda1ed33a06b8f73af

The actual binary archives and original LaTeX are not part of this text handoff. The source packages contain the full original and revised manuscripts, certificate patches, auxiliary checks, and replay transcripts. The primary replay files and separate rate, finite-size and mean checks are included below; obtain the complete archive from the author for typesetting and the earlier archival variants.

## Results and scope

Let $m$ be the number of distinct members of a finite union-closed family with nonempty union, $p$ its largest uniform element frequency, and $c$ the infimum of $p$ over all such families. Put $L=\log m$.

1. **True-infimum rate.** If $c<1/2$, put $q=1-c$ and $\ell=\log(q/c)$. The revised note proves, subject to independent mathematical review,

$$
\liminf_{m\to\infty}\frac{(p-c)\log m}{\log\log m}
\ge \frac{c^2 q\ell}{\log(1/c)-q^2\ell}
\ge(\sqrt5-2)(1-2c).
$$

The original weaker rate and simultaneous high-entropy reweighting theorem remain in the short note. The proof requires a comparison uniform over every union order $s\ge2$. It does not rule out $c<1/2$. The reweighting theorem gives an increasing probability law (possibly a mixture of uniform upper subfamilies), not necessarily a single uniform upper subfamily.

2. **Sharp fixed-entropy product inequality.** For iid $Z_1,\ldots,Z_s$ in $[0,1]$ of mean $q\in(0,1)$, define $r\in[q,1]$ by $\mathbb E h(Z_1)=(q/r)h(r)$, with $h$ binary entropy. Then

$$
\mathbb E h(Z_1\cdots Z_s)\ge(q/r)^s h(r^s).
$$

Equality is attained by the law on $\{0,r\}$ of mean $q$. The audit also proves the sharp additive bound

$$
\mathbb E h(Z_1\cdots Z_s)-\mathbb E h(Z_1)
\ge\min\{h(q^s)-h(q),0\}.
$$

The fixed-entropy part follows by size-biased Jensen: $g(t)=e^t h(e^{-t})$ has log-convex positive derivative on $(0,\infty)$, so $x\mapsto g(g^{-1}(x)+a)$ is convex for $a\ge0$. Tilt by $Z/q$, set $T=-\log Z$, and apply Jensen successively. See the audit for the endpoint minimization proof. The resulting functional $g^{-1}(\mathbb E h(Z)/\mathbb E Z)$ is superadditive under independent products. Priority against the existing literature has not been established.

3. **Numerical frequency draft.** With the fixed-parent analytic inputs and the repaired labelled comparison, the revised verifier certifies an extra $10^{-9}$ surplus over the $10^{-7}$ target, giving

$$
p\ge b_*=\frac{518292975}{1289999899}=0.401777531457\ldots.
$$

Using $b=20731719/51599996=0.4017775311455\ldots$, the separate finite-size estimate is

$$
p\ge b+b^2\frac{\log(1+0.44L)}{L}\qquad(m\ge2).
$$

The adjustable form in the weighted note yields the following strict lower bounds. These are results of that method alone, NOT an envelope of all repository bounds.

| $m$ | Lower bound |
|---:|---:|
| 100 | 0.45262859 |
| 151 | 0.45114638 |
| 1000 | 0.44528227 |
| 10000 | 0.43979525 |
| $10^6$ | 0.43223225 |
| $10^{12}$ | 0.42129665 |
| $10^{30}$ | 0.41179117 |
| $10^{100}$ | 0.40563550 |

Use [the 401-set proof](../finite401/README.md) for $m\le400$, and [the shifted-frequency draft](../finite203/companions/Frankl-shifted-frequency.md) where stronger (e.g. $p>0.4777$ at $m=1000$). A subsequent cutoff near 467 has been reported but is not documented in the inputs checked here; do not treat it as certified in this handoff.

## Mandatory corrections

- Fixed-parent signal choices differ across planes, even within one grid block. At each coordinate choose an index maximizing the expected score bound $F_j$ before any labels or histories are sampled; use that plane's full signal, trial vector and rescaling. Then $\max_j F_j\ge\sum_j\theta_j F_j$. Do not combine incompatible experiments after sampling. At entropy $1/8000$ use the tiny branch.
- Withdraw the claimed asymptotic significance of coefficient $0.5667243377\ldots$ at baseline $b$. The stronger $b_*>b$ ensures $x=p-b+1/L$ cannot approach zero. The original inequality with an unspecified $O(1)$ term becomes vacuous as an asymptotic improvement. The revised finite common-projection theorem retains a separate error $R_k$ and requires $R_k<1/2$. It does not prove a new asymptotic rate at the true infimum.
- The rank-sensitive interpolation and graded rank constructions in the preliminary note have not undergone the same audit. The exact product entropy inequality is an audited product comparison, not a complete preordered-semiring interpolation theorem.

## Verification and next work

The previous internal replay checked four pinned input hashes, 127 tiny intervals and the tail, 1,193,500 low-entropy corners per experiment, and 104,963,546 higher-entropy rectangle pairs across two experiments. A separate rational implementation verified 100 intermediate and 88 higher endpoint comparisons, including 44 mixture regions. The minimum higher-range surplus above the original target exceeded $1.14546\times10^{-9}$ per unit at $e=0.62$. These are recorded outcomes of the earlier replay, not a fresh replay upon committing this handoff.

The fixed-parent source is pinned at [c8bed6943a20d077065979487f7bc8d62a388ea7](https://github.com/long-mathematics/frankl-union-closed-sets/tree/c8bed6943a20d077065979487f7bc8d62a388ea7/research/frequency/resampling/mixture/anchor). The [checks directory](checks/) contains the revised patch, mixture weights, recorded output and the standalone rational checks. The large input table and original verifier are already in the pinned repository revision.

Priorities: independently audit the strengthened rate; test the fixed-entropy inequality as a replacement for scalar comparisons in the finite-size proof; combine labelled projection inequalities and rank constraints; quantify the common-projection error at useful finite sizes. Keep true-infimum estimates, numerical uniform-frequency results, and member-count exclusions distinct. No new member-count cutoff is claimed here.


### Replay from a clean checkout

The scripts in this directory are copied from the revised audit archive and their original SHA-256 digests are recorded. Do not overwrite the original verifier or weight table. Run from the repository root, with GNU patch, gzip, Python 3.10+, GCC C++20, OpenMP and assertions enabled.

~~~sh
set -euo pipefail
root=$(pwd)
dir="$root/research/weighted-projections-20261213/checks"
(cd "$dir" && sha256sum -c SHA256SUMS)
for test in rate bounds; do
  python3 -IB "$dir/$test.py" | diff -u "$dir/$test.txt" -
done
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git archive c8bed6943a20d077065979487f7bc8d62a388ea7 research/frequency/resampling/mixture | tar -x -C "$work"
input="$work/research/frequency/resampling/mixture"
OMP_NUM_THREADS=8 bash "$dir/replay.sh" "$input" | diff -u "$dir/replay-log.txt" -
mkdir -p "$work/mean/checks" "$work/mean/original/anchor"
cp "$dir/mean_audit.py" "$dir/mix.hpp" "$work/mean/checks/"
cp "$input/anchor/weights.txt.gz" "$work/mean/original/anchor/weights.gz"
python3 -IB "$work/mean/checks/mean_audit.py" | diff -u "$dir/mean_audit.txt" -
~~~

The mean checker does not duplicate the pair-norm verifier. The original golden-ratio auxiliary check is already at research/frequency/golden/check.py at the pinned revision. The numeric output mentioning the separation coefficient is retained for the finite theorem only; see the audit.
