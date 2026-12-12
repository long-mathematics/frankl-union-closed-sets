# A proposed minimum of 245 sets on at most fifteen points

Research draft for independent review · 12 December 2026

**Proposed conclusion.** A strict counterexample through 244 members requires at least sixteen distinct nonzero incidence columns, hence at least sixteen points. This extends the [243-member result](Frankl-243-on-15-points.md) by handling 243 members. The earlier proof, [marked-output corrections](../../finite179/notes/MARKED-OUTPUTS.md), archives and mathematical dependencies remain necessary. The two-triple exclusion in that proof already covers 243 and is replayed here.

## Coverage

Use the preceding minimality argument. A least failure on at most fifteen distinct columns has odd size, and the fourteen-point theorem requires exactly fifteen columns. At $m=243$ the degree cap is 121. The same reduction excludes five leaves at any center since $155+15-5>121$. Use the corrected large-star calculation for at least three leaves at one center. In the remaining orders, isolate the points of all triples as before. The disjoint triples number zero through five. The cases and refinements are exactly those of the preceding proof, with rank threshold 10 and $K=23$. This time the eleven consecutive intervals on the number of upper ordinary members have right endpoints $20,24,27,30,33,36,39,43,50,65,226$. The last is $m-15-2$.

| Cases | Roots | Ternary splits | Certificates |
|---|---:|---:|---:|
| At least three leaves at a center | 1 | 7 | 15 |
| Smaller stars, zero triples | 2 | 8 | 38 |
| Smaller stars, one triple | 3 | 40 | 113 |
| Smaller stars, two triples | 3 | 68 | 169 |
| Smaller stars, three through five triples | 3 | 0 | 3 |

Only the eight roots with zero through two triples and smaller stars use the eleven intervals. The total is $4+8\cdot11+2\cdot123=338$ certificates. The deepest branch uses fifteen subdivisions. This is a count for this partition of the search. It gives no estimate of the number of actual families satisfying any partial list of constraints.

## Replay

From the extracted root use Python 3.10 or later and GNU C++17 on Linux.

~~~sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB check.py -j 12
~~~

All 338 leaves passed the solver-free checks. The smallest positive numerator was $3419776716098015576570063033833040000000000000000$ with denominator $10^{48}$. MOSEK was used for discovery. This AI-assisted draft requires independent checking of the mathematical arguments, the translation to constraints and earlier results. The two-triple test at 245 and 247 only handles an overlap in one point. Neither size is excluded here.
