# Strict 45% and 40% bounds by family size

For a finite union-closed family of $m$ distinct sets with nonempty union, let $p_*$ be its largest element frequency divided by $m$. If the empty set is a member, it counts toward $m$. Then

| Family size | Conclusion |
| --- | --- |
| $\ln m\le 15$ | $p_*>0.45$ |
| $\ln m\le 18$ | $p_*>4/9$ |
| $\ln m\le 109$ | $p_*>0.40$ |

The [weighted-pairs paper](../frankl_entropy.pdf) proves the 45% estimate up to log size 13 and the 40% estimate up to 106. The additional closed intervals below use the same argument with both inputs sampled from the tilted law on the entire family. The original uniform frequencies are bounded above by the proposed threshold in the contradiction argument. There is no restriction on the ground size, identification of columns, parity, or position among possible counterexamples.

| Threshold | Interval for $\ln m$ | Tilt $L$ | Quadratic parameters $(A,B)$ | Upper bound on the union-score second moment |
| --- | --- | ---: | --- | --- |
| .45 | [13, 15] | 8 | (13, 13) | Weighted triangle |
| $4/9$ | [15, 17] | 8 | (13, 13) | Weighted and symmetric triangles |
| $4/9$ | [17, 18] | 9 | (14, 14) | Weighted and symmetric triangles |
| .40 | [106, 107] | 55 | (27, 32) | Weighted triangle |
| .40 | [107, 108] | 55 | (26, 31) | Weighted and symmetric triangles |
| .40 | [108, 109] | 57 | (26, 31) | Weighted and symmetric triangles |

Each pair of quadratic parameters is multiplied by each of $1,0.9,0.7,0.5,0.3$. The [symmetric moment inequality](../symmetric/symmetric.md) applies whenever the upper cap on the pair distance lies in its verified range. It is independent of $\ln m$. Outside this range the verifier uses the weighted estimate. The checker verifies the symmetric polynomial certificate and excludes every parameter box in the six intervals using outward integer rounding. The deletion argument, in which the sample omits the top and the largest rows avoiding each point, has its own size parameter. All six intervals here use the size of the original family. The $4/9$ threshold is rounded upward on the fixed-point grid. Through log size 15 it follows from the stronger 45% result. [Consequences for the second-highest frequency](runner-up.md)

From the repository root, run the following with Python 3.10 or later. [Verifier](strict_cutoffs.py) · [Expected output](strict_cutoffs.txt)

```sh
python3 -IB entropy/frequency/strict_cutoffs.py
```
