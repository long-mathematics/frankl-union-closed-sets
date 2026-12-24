# Two spare points in the six-coordinate test

Computer-assisted research draft for independent review, 23 December 2026.

**Claim.** Suppose a strict counterexample with at most 600 members exists. Minimize its size and then its ground size. After normalization the minimum has **15 or 16 distinct nonzero columns** and odd size from **579 to 599**. This concerns the chosen minimum. A larger counterexample with more columns could coexist with a smaller one.

Use the [579-set draft](../six/README.md) and the [frontier reduction](../frontier/README.md) including their prerequisites. The latter already rules out a minimum with at least 17 columns through size 583. It remains to exclude such a minimum for $585\le m\le599$.

## Using the two heaviest points

In the [dimension adjustment](../frontier/README.md#dimension-and-suffix-selection), use 17 marks, paying the cost of the two extra marks with denominator 14 as before. Take the worse endpoint on the remaining range from zero to 282 additional marks. Use the size interval above throughout, including the empty-output correction and both unpaired witnesses. We reuse the [tree for 18 columns](../frontier/patch18.json) as a list of parameter boxes and trial coefficients. Each box is evaluated anew at 17 marks.

After any initial list of at most three points, choose fourteen points outside it, ordered by nondecreasing simplex weight. The five-bit test uses the first eight as in the frontier argument. The six-bit test uses the first twelve, so the [same proof](../six/README.md#finding-six-coordinates) gives a free six $T$. Here free means containing no nonempty member. Any $j$ of these twelve have total weight at most $j/(j+2)$, since each of the two unused points weighs at least their average. In particular,

* every point of $T$ has weight at most $1/3$,
* the six together weigh at most $3/4$,
* a lightest point of $T$ weighs at most $1/8$.

In the case without low bits this last bound permits the one-bit middle test with the frontier parameter $\lceil1000/7\rceil/1000$. For the five-bit test a lightest of the chosen five has weight at most $1/11$. The coarser weight caps in the inherited edge tests remain valid.

## The three remaining boxes

The [checker](seventeen.py) uses the five- and six-bit arguments with these parameters. In three boxes it also uses the following rule, recorded as code 37. Let $\gamma$ be the required gain after the empty-output correction, and let $H$ be the improved high-bit estimate at threshold $.018$ or $.020$ from the [quadratic bound](../six/README.md#high-bits-and-the-last-bit). Use $B=\min(H,\lceil\gamma/6\rceil)$, rounding up on the checker's fixed-point grid. If $6H<\gamma$, check the all-high case separately by putting a lightest point last and using the middle and two-witness tests as in the six-bit proof.

If there is a low bit, [build the suffix backwards](../six/README.md#selecting-the-bits-charged-to-edges). Require the first low selection to pay $\max(B,\gamma-5B)$ and every later selection to pay $B$. This covers the target since every unselected bit pays at least $H$. Compute the slope for the first selection in the weight intervals $[0,.200]$ and $[.200,1/3]$, using $.200$ and $.334$ respectively as upper bounds on the selected weight. For every later selection use $.750$ and at most five earlier selections. The edge table uses mesh $.010$ and extends the final interval to $.340$ to include the entire last cell. Use the discount and slack division for six charged points, valid for any smaller positive number. Thus no improvement in the minimum edge count is needed.

## Coverage

The [integer replay](replay.txt) checks all 1,302 boxes. The inherited tests cover 1,299 of them. Code 37 covers the other three. A separate [free-seven lemma](free-seven.md) gives a larger free subset through 642 members and is independent of this calculation.

## Replay

Use the previous [frontier checks](../frontier/README.md#integer-verification), including the ten new Gram comparisons, and the [six-bit checks](../six/README.md#replay). The verifier pins the sources, checks the quadratic bound and runs all 1,302 boxes. Run with Python 3.10 or newer and assertions enabled.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB seventeen.py ../frontier 2 | diff -u replay.txt -
```
