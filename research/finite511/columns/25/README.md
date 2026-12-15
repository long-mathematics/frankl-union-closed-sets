# A 601-set bound at 25 distinct columns

Computer-assisted research draft for independent review, 14 December 2026

**Proposed result.** A finite union-closed family of distinct sets with nonempty union and all frequencies strictly below one half has at least 601 members if it has at least **25 distinct nonzero incidence columns**. In this class the third largest degree of a distinct column is at least 300.

The [common-fibre calculation](../26/README.md) includes the case of at least 26 columns. Apply its reduction and prerequisites to the remaining case of exactly 25 columns and odd size 501 to 599, counting the empty set. The only new step is to combine its suffix selection with the [separated initial pair](../../../finite501/Frankl-separated-prefix.md). All notation and the two ways of reducing to odd size are as in that calculation. We do not assume five edges per direction.

## Reducing the entropy available to the last bits

Write $W_2=E s(X)^2$ for the second moment of the tilted input score. When $p-W_2\ge .150$, we can restrict the initial list $I$ used for the entropy gain to those containing two positive-weight columns at distance $d\ge .150$, where distance is half the probability of disagreement. The mean distance of two independent indices drawn with the column weights is $p-W_2$.

Here are details of the scope of this restriction. The direct zero and diameter comparisons can use a pair attaining the diameter. For the projected triangle comparison, the support used at a positive maximum has all distances greater than the cutoff $C$. For the weighted and signed comparisons, use the largest gain on qualifying initial lists. If a sampled triangle has an edge greater than $C$, its list qualifies. Otherwise the terms involving the positive parts of the distances minus $C$ vanish and the common-value bound is nonpositive as in the separated pair argument. For the [Gram correction](../../../finite501/Frankl-gram-triangles.md), use its nonpositive estimate for triangles with no edge beyond $C$. Thus the gain is selected on qualifying lists while averaging still uses the original index distribution. The checker verifies $C\ge .150$ on all stored comparisons. This argument is unchanged above $.416$ when using a price defined there. Only the numerical lower bound on prefix entropy needs to change.

The two-column probabilities are $p-d,d,d,1-p-d$. Their entropy is concave in $(p,d)$. On each of the following trapezoids with $.150\le d\le p$ its minimum is attained at a vertex. The four vertex checks per trapezoid give
$$
 H(X_I)>1.029\quad(.370\le p\le .410),\qquad
 H(X_I)>.990\quad(.410\le p\le .433).
$$
The remaining conditional entropies therefore have respective budgets $5.368$ and $5.406$, using $\log599<6.396$. Without separation use the original $5.740$ budget.

## Parameters of the suffix proof

Use Sections 1–4 of the common-fibre proof with $N=25-3-j$ when $j$ final points have been chosen. Denote by $g$ the gain threshold in that proof. Each row of the table is a separate sufficient test. The last two require the separation condition.

| Range of $p$ | Budget | $g$ | $Q$ | $D$ | Successive $k$ | Individual weight bounds |
|---|---:|---:|---:|---:|---|---|
| .370–.460 | 5.740 | .0044 | .540 | .440 | 10.100, 4.400 | .072, .110 |
| .370–.410 | 5.368 | .0044 | .590 | .450 | 12.100, 6.300, 2.000 | .066, .089, .185 |
| .410–.433 | 5.406 | .0035 | .567 | .420 | 11.400, 5.850, 1.600 | .068, .092, .219 |

In the induction, use $b+ky\le(\text{budget}+k)/N$. The checker rounds the lower-entropy endpoint $g/(.381D)$ up and checks the forced absence bound there in every bin, even if the upper endpoint for $b$ is smaller. The upper endpoint gain check is required only on a nonempty interval.

For each row $.86(.381)D>.14\lambda$. In the last row use $\lambda<.955$, and in the others $\lambda<1.020$. Retain .14 of the actual output entropy instead of .15. This changes the exponent of the norm in the common-fibre estimate to $50/43$. As before all the selected witnesses and the top share a fibre, and the empty output can be charged separately. Use the gain uniformly over the permitted initial lists before the triangle comparison.

## Verification and scope

The dimension is 25 in the avoidance moment inequality, so the denominator is 24. The tree tests 2,055 parameter boxes, of which 1,050 use the common-fibre gain and 60 use the empty-output credit without that gain. The checker verifies the same four input hashes as the preceding calculation. Run the prerequisites separately. From this directory with Bash and Python 3.10 or later, run

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py 10 | diff -u replay.txt -
~~~

The integer replay uses the standard library. SciPy and HiGHS were used for discovery. These computations and the underlying arguments require independent review.

The [trimming lemma](../30/README.md) now gives the asserted third-degree bound. Applying the principal-ideal construction of the preceding proof, a failure through 600 can have **at most 24 proper members each containing more than half the family as subsets**. Combining this with the [511-set bound](../../README.md), a smallest remaining counterexample through 600 would have 15–24 distinct columns and one of the 45 odd sizes 511–599. The unrestricted goals of 601 members and 16 points remain open.
