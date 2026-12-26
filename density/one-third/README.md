# Frankl at density one third under structural hypotheses

Let $\mathcal A\subseteq 2^{[n]}$ be union-closed with union $[n]$, $n\ge1$, and write $m=|\mathcal A|$ and $c=m/2^n$. A point is abundant when its degree is at least $m/2$. The [new 8/25 draft](../../research/frequency/cube-density/) covers all families at density $1/3$ and gives a stronger degree bound. Independent review is pending. The earlier structural arguments and comparisons below predate that proof. [Density manuscript](../frankl_density.tex) · [Hexagon submission](https://hexagonmath.org/2612.01185v1)

## Two cases in arbitrary dimension

* **Comparable columns.** If $c\ge1/3$ and every member containing $j$ also contains $i$ for some distinct $i,j$, the family has an abundant point. Thus a counterexample in the remaining interval would contain all $n$ sets $[n]\setminus\{i\}$. Indeed, for fixed $i$ the union of the witnesses containing each $j\ne i$ and omitting $i$ is exactly $[n]\setminus\{i\}$. More quantitatively, for every ordered pair $i,j$, four times the number of members containing $j$ and omitting $i$ must strictly exceed $\sum_{\ell\ne i,j}(m-2d_\ell)$. In fact **more than $2^n/384$ members must separate each ordered pair**. [Quantitative bound and replay](separation.md) The proof of the implication case uses Hart's edge inequality on three sections of the cube and Karpas's upper-shadow bound. [Proof and integer checks](columns.md)
* **Point symmetries.** If $c\ge1/3$ and every orbit of the ground points under the automorphism group has at least 12 points, the family has an abundant point. For point-transitive families the same conclusion holds down to $19/60$ using the fourteen-point theorem. Any putative counterexample at $c\ge1/3$ has a coordinate whose deletion gives a union-closed projection of density greater than $5/12$. Hence that projection has an abundant point by the existing $17/48$ result. [Elementary bound and transitive case](orbits/) · [Improved orbit and projection bounds using Lei Yu's theorem](orbits/level-one.md)

For any two strictly rare points in a family of density $c$, the fraction of rows on which their columns differ is less than $2/(1+\sqrt{1+8c})$. This follows from closure and the four-functions theorem. In a counterexample of density at least one third, all four membership patterns on every pair would occur more than $2^n/384$ times. [Distance inequality and replay](distance.md)

## Earlier comparison of the 17/48 and 1/3 thresholds

Write $N=2^n$ and $q=\lfloor(N-1)/3\rfloor$. A proof would imply $3m<N$ for every counterexample. It would lower the density ceiling by $1/48$ of the cube. Equality $3m=N$ is impossible on a finite cube.

There is also a degree constraint. If a strict counterexample has maximum degree $d$, adjoin $t=m-2d-1$ missing rows in decreasing order of inclusion. Each step preserves union closure since every proper superset of the new row is already present. The resulting family has $m+t=2(m-d)-1$ rows and maximum degree at most $d+t=(m+t-1)/2$. There are enough missing rows since $m-d$ counts members omitting a point of degree $d$ and is at most $N/2$. Thus a hypothetical unrestricted threshold would imply $2(m-d)-1\le q$. In particular the largest possible size at a fixed ground is at most the largest odd integer at most $q$. The same padding argument applies to the existing $17/48$ ceiling. [Maximal missing set augmentation in the earlier finite search](../../entropy/finite/universal-frontier/sixteen149/README.md)

| Distinct points | Established lower bound | Current upper bound from $17/48$ and parity | Conditional upper bound from $1/3$ and parity |
| --- | ---: | ---: | ---: |
| 15 | 155 | 11,605 | 10,921 |
| 16 | 151 | 23,209 | 21,845 |

The universal lower bounds of 151 members and 15 distinct points would still apply. Ordinary sections obtained by fixing bits and projections obtained by deleting bits are union-closed. Under the proposed theorem, each nontrivial section or projection containing at least one third of its own cube would have an abundant point **within that family**. Together with the fourteen-point result, this supplies a new such test only on at least 15 free points and at least 10,923 distinct rows. [Universal size certificates](../../entropy/finite/universal-frontier/universal151/certificates/) · [Fifteen-point bound](../../entropy/finite/fifteen/size153/)

## An obstruction to using omission sections

In an explicit family on 20 points with 350,111 rows, the only two points of frequency strictly below half have degrees 165,887 and 165,886. Each occurs in a strict majority of the rows omitting the other. Its density lies strictly between $1/3$ and $17/48$, all co-singletons belong to the family, and its smallest nonempty member has size three. Thus an abundant point in an omission section can have frequency below half in the original family, even under these structural conditions.

Take the direct product of the two finite union-closed factors specified by masks in the checker and a free eleven-cube. Delete all rows of sizes one and two. A union of two retained rows has size zero or at least three, so closure is preserved. The checker verifies both factors, the co-singletons, and the stated counts. [Construction](omission.py) · [Exact count](omission.txt)


## Replaying the checks

From this directory, the following commands compare the outputs with the recorded integer checks. The proofs apply in every dimension.

```sh
python3 -IB check.py | diff -u checked.txt -
python3 -IB check_distance.py | diff -u distance.txt -
python3 -IB omission.py | diff -u omission.txt -
g++ -O2 -std=c++17 -Wall -Wextra -pedantic separation.cpp -o /tmp/frankl-third-separation
/tmp/frankl-third-separation | diff -u separation.txt -
python3 -IB orbits/check.py | diff -u orbits/replay.txt -
python3 -IB orbits/level-one.py | diff -u orbits/level-one.txt -
```
