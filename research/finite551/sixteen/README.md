# Sixteen columns through 593 members

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** Suppose there is a strict counterexample with at most 600 members. Minimize the number of members and then the number of distinct nonzero columns. The possible sizes of this normalized minimum are now as follows.

| Columns | Odd sizes still open through 600 |
|---|---|
| 15 | 579 through 599 |
| 16 | 595, 597, 599 |
| 17 or more | None |

The [579-member bound](../six/README.md) supplies the lower endpoint and the [seventeen-column calculation](../seventeen/README.md) gives the last row. Here we exclude a minimum with at least sixteen columns on the whole interval $579\le m\le593$. This argument concerns a minimum. It does not establish the absence of larger counterexamples on sixteen columns if a smaller counterexample exists.

## Applying the estimates

Use the [frontier argument](../frontier/README.md) with sixteen marks and the [six-coordinate proof](../six/README.md), including their prerequisites. Use 579 as the lower endpoint for both the empty correction and the two witnesses and 593 as the upper endpoint. Pay the extra dimension cost once for the sixteenth mark with denominator 14, then take the worse endpoint for zero to 283 more marks.

For every initial list of at most three points, choose thirteen points outside the list. For the five-bit test take the lightest eight. Any $j$ of those eight weigh in total at most $j/(j+5)$, since each omitted point weighs at least their average. The upper limits .556 on the total weight of five and .200 on an individual weight used in the edge calculation are conservative. For the middle estimate a lightest of the free five weighs at most $1/10$.

For the six-bit test use a free six among the lightest twelve. Any $j$ of these twelve weigh at most $j/(j+1)$ in total. Thus the weight limits in case 1 of the six-coordinate proof apply throughout. For the middle estimate the lightest bit of the free six weighs at most $1/7$, within the rounded $1/6$ bound used by the verifier. The additional test in [the seventeen-column argument](../seventeen/README.md#the-three-remaining-boxes) uses the first-selection intervals $[0,.200]$ and $[.200,.500]$, with the respective upper endpoints as weight caps. Later selections have weight at most .500, combined weight at most $6/7<.858$ and at most five previous selections. The same discount and slack division for six charged bits work.

## Selecting the comparisons

Start with the 1,302 parameter boxes for eighteen columns and evaluate them at sixteen. The original coefficients left 25 boxes open. The [patch](patch.json) replaces their trial coefficients and subdivides some of those boxes, giving 1,313 leaves. Six [additional signed comparisons](extra.json) use the same [Gram correction](../../finite501/Frankl-gram-triangles.md) on narrower ranges of the tilted mean $p$ and the difference $p-W$ between the mean and second moment. This allows a smaller error allowance in the price calculation. The checker verifies the comparisons by integer subdivision, checks that the full box lies inside each comparison's domain and recomputes the price and final-coordinate estimates. The numerical search for coefficients is outside the proof.

## Replay

Run the [frontier checks](../frontier/README.md#integer-verification) including the ten earlier Gram comparisons and the [six-bit checks](../six/README.md#replay) with their prerequisites. Then use Python 3.10 or newer with assertions enabled from this directory. The last argument controls the number of workers.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB sixteen.py ../frontier 6 | diff -u replay.txt -
~~~
