# Further restrictions on counterexamples

These AI-assisted research drafts are separate from the [203-set paper](../manuscript/README.md). Their claims depend on the mathematical reductions in each note. The unrestricted conjecture and the exclusion of fifteen points at every size remain open.

The first two notes distinguish a size-dependent bound on the number of columns at maximum degree from a structural argument under minimality. In a counterexample of 203 sets the first calculation requires at least eight distinct incidence columns of degree 101. Exactly three such columns are excluded through 231 sets. The argument under minimality alone still allows three in general.

| Research note | Verification | Replay |
|---|---|---|
| [Multiplicity through 231](Frankl-tight-counts.md) | [Archive](Frankl-tight-counts-verification.zip) | [Log](Frankl-tight-counts-replay.txt) |
| [Three tight columns in a first failure](Frankl-three-tight.md) | [Archive](Frankl-three-tight-verification.zip) | [Log](Frankl-three-tight-replay.txt) |
| [Finite frequency through 1,000](Frankl-shifted-frequency.md) | [Archive](Frankl-shifted-frequency-verification.zip) | [Log](Frankl-shifted-frequency-replay.txt) |
| [Frequency at larger sizes](Frankl-frequency-feedback.md) | [Archive](Frankl-frequency-feedback-verification.zip) | [Log](Frankl-frequency-feedback-replay.txt) |
| [Fifteen columns through 238](Frankl-239-on-15-points.md) | [Archive](Frankl-239-on-15-points-verification.zip) | [Log](Frankl-239-on-15-points-replay.txt) |
| [Fifteen columns through 242](Frankl-243-on-15-points.md) | [Archive](Frankl-243-on-15-points-verification.zip) | [Log](Frankl-243-on-15-points-replay.txt) |
| [Fifteen columns through 244](Frankl-245-on-15-points.md) | [Archive](Frankl-245-on-15-points-verification.zip) | [Log](Frankl-245-on-15-points-replay.txt) |
| [Three centers at most and minimum rank at most four](Frankl-four-certificates.md) | [Archive](Frankl-four-certificates-verification.zip) | [Log](Frankl-four-certificates-replay.txt) |
| [Ten possible stable orders on fifteen columns](Frankl-ten-orders.md) | [Archive](Frankl-ten-orders-verification.zip) | [Log](Frankl-ten-orders-replay.txt) |
| [Recursive deletion and the 1,826 upper bound](Frankl-deletion.md) | [Archive](Frankl-deletion-verification.zip) | [Log](Frankl-deletion-replay.txt) |

## How far the fifteen-point reduction goes

A [further calculation](Frankl-normalized-upper.md) gives $245\le m\le1811$ for the least normalized failure on fifteen points. Without triples the upper bound is 1,615. Oddness leaves 784 and 686 possible sizes, respectively, before other constraints. These are ranges for the minimum. See the [two certificates](Frankl-normalized-upper-verification.zip) and [integer replay](Frankl-normalized-upper-replay.txt).

The [marked determinant calculation](../../../tensor/marked-omissions/README.md) gives a necessary condition on minimal sets of omitted points at 245 members. This also explains the limits of using the ordinary union tensor.

## Dependencies and scope

For fifteen columns start with the [marked-output corrections](../../finite179/notes/MARKED-OUTPUTS.md) and the earlier [archives and checksums](../../finite179/sources.sha256). Use [crossed splits](../../finite179/notes/crossed-splits.md) through 227, [rank products](../../finite179/notes/rank-products.md) through 233 and [column constraints](../../finite179/notes/columns.md) through 235 before the calculations at 237, 239, 241 and 243. The archived notes reflect the bounds at the time of each calculation. The historical targets and superseded certificates in those archives do not determine the current bound.

The structural calculation uses a single archive for all [four steps](Frankl-four-certificates.md). The ten-order argument adds a separate check for a center with three leaves and the [elementary larger-star exclusion](stars.md), with its [fraction checker](stars.py). The ten orders describe normalized candidates. They do not certify any family.

Check `sha256sum -c SHA256SUMS` here. Extract each archive separately, verify its internal manifest and follow its instructions. The mathematical reductions and their implementation need independent review.
