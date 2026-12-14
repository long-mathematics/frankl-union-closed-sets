# An interval proof of the proposed 501-member bound

Computer-assisted research draft for independent review, 13 December 2026

**Claim.** A finite union-closed family of distinct sets with nonempty union in which each point occurs in strictly fewer than half the sets has at least **501 members**, counting the empty set if present.

**Scope.** This lower bound on the number of members applies on any finite ground. The [fourteen-point theorem](../../entropy/finite/fourteen/README.md) is an input. Whether a counterexample on fifteen points exists remains open. An upper bound on the minimum size within a fixed ground-size class only applies if that class contains a counterexample.

**How the extension works.** The [401-set paper](../finite401/README.md) uses a tilted distribution on the members and estimates the entropy of the union of two independent draws. The extensions first bound the number of distinct columns in each size range. That allows sharper estimates of the moments of the tilted distribution. The final step uses a [Gram matrix of centered incidence vectors](Frankl-gram-triangles.md) to bound how often difficult triples can occur together. When the penultimate coordinate already accounts for some of the required entropy gain, the last coordinate must be more predictable. Section 3 turns this observation into a stronger bound.

## Proof and verification guide

Each row excludes an interval of odd sizes for a smallest counterexample, assuming the preceding rows. The 425-set calculation also supplies the [dimension bounds](stages/425/README.md) used by all subsequent stages. The table gives the largest dimension used in each calculation after merging equal columns. Within an interval the actual limit can be lower.

| Odd sizes | Dimension bound used | Proof | Reference output |
| --- | ---: | --- | --- |
| 31–359 and 361–399 | Unrestricted | [401-set paper](../finite401/README.md) | [401](../finite401/replay.txt) |
| 401–423 | Unrestricted | [Two final coordinates and dimension bounds](stages/425/README.md) | [425](stages/425/replay.txt) |
| 425–431 | 16 | [Avoidance moments](stages/433/README.md) | [433](stages/433/replay.txt) |
| 433–439 | 16 | [Three final coordinates](stages/441/README.md) | [441](stages/441/replay.txt) |
| 441–449 | 17 | [Joint output entropy](stages/451/README.md) | [451](stages/451/replay.txt) |
| 451–459 | 18 | [Weighted triangle comparisons](stages/461/README.md) | [461](stages/461/replay.txt) |
| 461–469 | 19 | [Signed comparisons and separated prefixes](stages/471/README.md) | [471](stages/471/replay.txt) |
| 471–499 | 21 | [Gram comparisons and the final pair](#1-the-parameter-tree) | [501](replay.txt) |

To see why the [401-set reduction](../finite401/README.md#2-minimality-edges-tilt-and-marks) starts at 31, order the $d\ge15$ distinct nonzero columns by increasing degree, breaking ties arbitrarily. For each $i<d$, every later column occurs in some member missing $i$, by the ordering and distinctness. The union of the members missing $i$ therefore contains every later point. These $d-1$ unions are distinct, and together with the top they give the last point degree at least $d$. Strict failure requires more than $2d$ members. The even-size deletion argument below covers 500 as well. The earlier 431-set calculation is unnecessary because the 433-set replay starts at 425.

### Reproduce the calculation

Run from `research/finite501` in a repository checkout with Bash, SHA-256 utilities and Python 3.10 or later. Eight is the number of worker processes and can be changed. Keep assertions enabled. No optimizer is required. The stage directories keep their own versions of the code and inputs so each log can be reproduced independently.

~~~bash
set -eo pipefail
for stage in ../finite401 stages/{425,433,441,451,461,471} .; do
    echo "Checking $stage"
    (
        cd "$stage"
        sha256sum -c SHA256SUMS
        python3 -IB replay.py 8 | diff -u replay.txt -
    )
done
python3 -IB coverage.py
python3 -IB example.py | diff -u example.txt -
python3 -IB Frankl-fixed-entropy.py | diff -u Frankl-fixed-entropy-replay.txt -
~~~

The loop checks the 401-set result and all seven extensions. The final directory alone checks only the last row of the table. [coverage.py](coverage.py) checks that the intervals join, the dimension bounds used cover every remaining odd size, and the inherited inputs agree. It also counts uses of the Gram comparisons. The last two commands check a [rational example](Frankl-gram-triangles.md) and the [fixed-entropy estimate](Frankl-fixed-entropy.md).

The replays check the supplied numerical certificates. They assume the written reductions, the fourteen-point theorem and the entropy inequality cited in the 401-set paper. Those inputs and the translation of the proof to code require independent review.

## Reduction to the final interval

Assume a failure with at most 500 members. Choose a smallest failure, minimizing the ground size next. At even size $2k$, removing a minimal member preserves closure, the top and the degree bound $k-1$ on the remaining $2k-1$ members. Thus the minimum has odd size. Use the normalization of the [471-member argument](stages/471/README.md) and its prerequisites, in particular the [corrected 401-member proof](https://github.com/long-mathematics/frankl-union-closed-sets/tree/0627682bf65b690c6fbf98aa0209867e76c157a8/research/finite401). We have $471\le m\le499$, the empty member, no singleton or pair, distinct nonzero columns, and at least five complete edges in every direction. By the fourteen-point theorem and the second tree of the [425-member calculation](stages/425/README.md), there are between 15 and 21 points. No new fifteen-point exclusion is assumed.

## 1. The parameter tree

Use the tilt, input $X$, output $Z$, score $s$, normalizer $h$, active marginal $p$, second moment $W$ and entropy gain $G$ of the [joint output calculation](stages/451/README.md). Keep fifteen distinct omission marks. Use dimension 21, hence denominator 20, in the [power moment bound](stages/433/README.md). The input law gives mass $\exp(-1.45s-3.5s^2)/(mh)$ to each row. For the empty output use the upper bound $1/(471 h_-^2)$ on $m\Pr(Z=\varnothing)$, with $h_-$ the lower endpoint on the box. Use $M=499$ when converting positive total credits to gains. Minimize the remaining size term over the real interval $[471,499]$ as before.

Use the old comparisons of the 471-member proof, with 60 additional ones certified by the [Gram matrix argument](Frankl-gram-triangles.md). Each new comparison checks all admissible three-bit input laws, including repeated indices. The checker uses $p_+\le.449$, $r_1\le.247$ and checks $p_+<2r_0$, $p_+(1-p_+)>r_0$, $C\ge p_+(1-p_+)$ and $\tau r_1<2$ separately. These wider ranges affect the initial entropy test only. The parameter files are concatenated in the order rates.json, lines.json, gram.json.

The [separated prefix](Frankl-separated-prefix.md) applies at $.370\le p\le.416$ and $p-W\ge.150$. Then at most $6.213-1.029=5.184$ nats of input entropy remain. This meets the earlier two- and three-bit selection budgets. The one-bit test now requires separation. Indeed $(5.184+4.5)/12<.832$, so the earlier calculation using .832 still applies. For the remaining tests outside the separated range retain the earlier entropy checks. In every case the final directions are chosen outside the initial prefix.

## 2. Two simultaneous improvements

Use the [fixed-entropy inequality](Frankl-fixed-entropy.md) to pay for a high point immediately before the final pair whenever the insertion is allowed in the joint output calculation. The all-zero history forces absence of that point because the three points do not form a member. In that estimate take $Q=1-p_+$, $d_0=1/(M h_+)$ and conditional entropy at least .395. Here $h_+$ is the upper normalizer endpoint. The floor used for $d_0$ is safe by monotonicity. The resulting lower bound $A$ in nats is independent of the actual $m$. When the older estimate using the high point's own mark is also available, either bound suffices. Never add the two bounds for the same point.

Use the [five-edge calculation](Frankl-edge-shape.md) to charge several final directions together. It uses the order of the lower endpoints when there are exactly five edges, proved in the [projection argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/4fd419ae1f7f7dc29835f97ce62951487338e9b8/research/full-conjecture/projection/five-edges.md). Unused price at ordinary lower endpoints is divided by the number of directions being charged. The two- and three-direction output coefficients include the joint entropy discount of the 451-member proof. A coarser alternative uses only the ordinary lower endpoint credit, without the five-edge order.

For a required gain $\gamma$ after the empty correction, assume that the available gain, including the remaining divergence and unused price, is strictly less than $\gamma$. With a high insertion the remaining budget is then strictly below $B/M$, where
$$
 B=\max(0,M(\gamma-A)).
$$
The stored bounds round $MA$ down. When $B=0$ this already contradicts the assumption. Otherwise use the same selection lemma as before, checking $B/M<G_0$. Direction charges in units of $m$ times gain need only sum to $B$, since $m\le M$. When there is no high point, use the earlier three-direction alternatives without subtracting $A$.

## 3. Feedback between the final two directions

The following test applies in the separated central case with $p_+\le.405$ and at least three high points among the twelve chosen points. The other numbers of high points are covered in the same test by the original one-high-insertion and three-direction alternatives, now with the improved charges. Here $G_0=.00580$ and the original cutoff on $\gamma$ is .00785.

Choose a pair of low points $i,j$ as in §3.2 of the 451-member proof, $j$ last. Their weights are at most .285. Let $d_i,d_j$ be the respective probabilities of histories forcing absence at these two positions. Initially $d_i\ge.440$. In the following bounds $Q=1-p_+$ can be used since each marginal absence is at least this large. For upper bounds $b,y$ on the two weights define
$$
 f(t)=\mathcal H(1,\exp(-8.45 t+3.5t^2)),\qquad
 \mathcal H(u,v)=(u+v)\log(u+v)-u\log u-v\log v .
$$
The fully conditioned entropy of $j$ is below .030, so $d_j\ge e=Q-.030/f(y)$. For $d_i<e$, inequality (3) in §2 of the 425-member calculation implies
$$
 .381 d_i(Q-d_i)f(b+y)<G_0 .
$$
This implication uses only $d_j>d_i$ and the fibre entropy bound. It is valid also at larger $b+y$ than used to select the pair. The left side decreases for $d_i\ge.440$. If the value at .440 exceeds $G_0$, find a certified larger value where it still exceeds $G_0$ and raise the lower bound on $d_i$ to at least the smaller of that value and $e$.

Let $v$ be the certified charge for $i$ alone from the two-direction table at its current lower bound. Even with this charge we can keep the exact increment of $j$ bounded below by $.381 d_j b_j$, where $b_j$ is its fully conditioned input entropy. To see this, use a tenth of output entropy only on $i$ and condition further on $j$. Its complete output edges are disjoint. All the remaining divergence is available for this one direction, and the discounted output coefficient and half of the ordinary credits used by the table only weaken this bound. Thus
$$
 \frac vM+.381 e b_j < B/M.
$$
If $v\ge B$ we are done. Otherwise
$$
 b_j < \frac{B-v}{M\cdot .381 e},\qquad
 d_j\ge Q-\frac{B-v}{M\cdot .381 e f(y)} .
$$
Increase $e$ to the larger of its previous value and the latter lower bound. Three iterations suffice here. Finally use the original joint entropy argument on both directions at the improved bounds. This last computation replaces the one-direction argument. Its sole use of the latter is the improved bound on $d_j$.

In finalcost.py each weight is in a bin of width .010, up through .290. The score rectangles within it use steps of .005 or .002. Absence bounds are rounded down to thousandths and may be capped at .620. The table stores lower charges at $.440,.470,\ldots,.620$. For a fixed family, fixing its edge scores and using the trial bound on absence makes the charge affine in that bound. Consequently interpolation between two lower estimates is valid, even when their minimizing edge configurations differ. For each bin pair the verifier adds the two directional payments and then takes the minimum over bin pairs. No independence between selected directions is needed.

## 4. Checks for the final interval

The calculation tests 3,797 parameter boxes, including 1,944 on a half grid. Of these, 617 use the new Gram comparisons. The branch with final-direction feedback closes 118 boxes. A further 101 leaves lie outside the moment region. The tree covers the size interval at once. Completing every branch contradicts the assumed minimum. It also implies that the third largest degree among distinct nonzero columns of any strict failure is at least **250**, by the trimming proof in §5 of the 425-member calculation.

From this directory, run the following with Bash and Python 3.10 or later. Leave assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 16 | diff -u replay.txt -
~~~

The [reference output](replay.txt) includes the integer comparisons, the fibre tests and separate diagnostics. The replay uses the Python standard library. SciPy and HiGHS were used for discovery. The verifier checks the digests of three inputs from the 401-member proof and checks the new comparisons directly. The mathematical prerequisites, analysis and translation into the verifier still require independent review.
