# Screening column orders by weighted row counts

Consider a compressed candidate whose residual family has $L=m-n-2$ rows. Remove any forced residual rows, charging their incidences to the corresponding point budgets. Let $N$ be the number of rows still required, $d_i$ the remaining degree budget of point $i$, and $\mathcal P$ a collection containing all possible remaining rows. For any nonnegative point weights $w_i$ and threshold $h>0$, a necessary condition is
$$
hN\;\le\;\sum_i w_i d_i+\sum_{B\in\mathcal P}\max\{0,h-w(B)\},\qquad
w(B)=\sum_{i\in B}w_i.
$$
Indeed each selected row contributes $h\le w(B)+(h-w(B))_+$. The first sum over the selected rows is bounded by the point budgets. Each distinct possible row can contribute its positive deficit at most once. The proof also permits replacing the second term by any upper bound on the positive deficits of the selected rows.

For example, on **18 points with 141 members and no triples**, consider a ten-point star, a two-point star and six isolated points. Assign weight two to the ten-point center, one to each of the seven other centers, and zero to leaves. There are 121 residual rows, with degree budget 52 at every center, so the weighted budget is $9\cdot52=468$. Every row meets at least three centers. A residual row of weight below four must use three centers outside the ten-point star. To have rank at least four it must use the two-point star with its leaf and two of the six isolated points. There are just $\binom62=15$ such rows, each of weight three. The inequality would require $4\cdot121\le468+15=483$. This excludes the order by a single count even though it has eight centers. [Residual budgets and compression](../../../rank-entropy/rank.tex) · [Three-center lemma](../../size139/README.md)

## Counting without a solver

For each size $s$ let $b_s$ count stars of size $s$. To use $c_s$ centers from that class, there are $\prod_s\binom{b_s}{c_s}$ choices. The support then contains $k=\sum c_s$ centers and makes $e=\sum c_s(s-1)$ leaves available. There are $\binom{e}{a-k}$ rows of rank $a$ on each such support. The program uses ranks $4$ through $n-2$ and $k\ge3$, subtracts the marked rows, and accounts separately for known triples and their forced unions. It assigns a common small integer weight to centers of the same star size and zero to leaves. This computes the inequality directly from the partition. There are no floating-point coefficients. [Screening program](packing.py)

| Points, members | Triple-free orders excluded / eligible | One-triple orders excluded / eligible |
| --- | ---: | ---: |
| 16, each of 143, 145 and 147 | 100 / 186 | 18 / 89 |
| 17, 141 | 130 / 252 | 24 / 123 |
| 18, 141 | 171 / 340 | 28 / 164 |
| 19, 141 | 257 / 445 | 54 / 219 |
| 20, 141 | 321 / 582 | 62 / 285 |

Eligibility here uses the marked-omission size bound and, when applicable, three isolated points per triple. The counts overlap the conic searches and other known restrictions. For example, on 16 points all 100 listed triple-free orders have at most seven centers; an earlier report excludes that entire range by a separate maximal-column theorem. The weighted count gives a short independent screen and also handles some orders with eight centers, including the 18-point example above. [Earlier maximal-column result and attribution](../../../fourteen/context/frankl_restrictions.md#arbitrary-counterexamples)

Run `python3 -B packing.py 18 141 0` from this directory to print the excluded order indices. The larger-ground results in the table are individual branch exclusions in a normalized-minimum search.
