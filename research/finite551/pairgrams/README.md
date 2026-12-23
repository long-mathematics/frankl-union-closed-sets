# Joint moments of four-set counts and the other ranks

Research draft for independent review, 23 December 2026.

**Conditional result.** Use a normalized minimum among counterexamples on at most fifteen points, assuming the [previous ceiling of 979](../pairsections/README.md) and its prerequisites. On $875\le m\le979$ the [integer check](replay.txt) gives $m<973$. Oddness gives **$m\le971$**, leaving 197 odd sizes with the [579-set draft](../six/README.md). The upper bound concerns this restricted minimum only.

## Rank and orbit vectors

Use the [intersection vectors](../harmonic/README.md#subtracting-an-orbit-profile) $v_l(A)$ of order $1\le l\le4$ and the constant $v_0(A)=1$. Their inner products depend only on the two sizes and intersection size. Take one vector per rank, summing $v_l(A)$ over all present rows of that rank. Retain ranks 3 through 14 satisfying $l\le\min(a,15-a)$, and also rank zero at order zero.

On the [three-disjoint-triple event](../fourpairs/README.md#pair-counts) $H$ use the same random block labelling as in the pair calculation. Add ten more vectors, each summing $v_l(A)$ over the present four-sets of a single orbit. Set these vectors to zero off $H$. For order zero append the scalar $1_H$ too.

Their expected Gram matrix is positive semidefinite. The [generator](fourgram.py) uses the earlier rank kernel for the first principal block. This is valid regardless of the canonical labelling because the kernel is invariant under permutations. For a mixed entry take a four-set $A$ with the representative counts $a$ and multiply by its orbit size. For a row $B$ with counts $h$ inside $A$ and $j$ outside, use the joint membership variable $Y(B)$ from the four-set calculation. Multiply by
$$
 \prod_i\binom{a_i}{h_i}\binom{D_i-a_i}{j_i}
$$
and the inner product for sizes $4,\sum_i(h_i+j_i)$ and intersection $\sum_i h_i$. Sum these terms into the rank entry and, for $|B|=4$, into the appropriate orbit entry as well. The order-zero products with $1_H$ use the corresponding single-row counts.

## One extra event

For one specified $B$ of size 5 through 14, take the order-zero orbit counts and $1_H$ and append $1_{H,B\in\mathcal F}$. The [second generator](eventgram.py) computes each new mixed entry by fixing the counts $b$ of $B$ and counting four-sets with $h$ points by block in $B$ and $u$ outside. The multiplicity is now
$$
 \prod_i\binom{b_i}{h_i}\binom{D_i-b_i}{u_i},
$$
and the same joint variable applies with $a=h+u$ and $j=b-h$. The new diagonal and the product with $1_H$ are both the single-row variable $X(B)$.

The [test](maskgram.py) uses the [810-row example](../fourpairs/check_pair.py), comparing each matrix entry with labelled counts. The [45 rank directions](fg14.json) and [1,045 single-event directions](ev14.json) were selected at two earlier fractional solutions. For each, the negative of the corresponding quadratic form gives a valid linear inequality. Only the integer directions enter the proof.

## Replay

The certificate uses 715,408 linear rows and the original 7,874 Gram blocks. The [transport argument](../transport/README.md) uses 876. Discovery used Gurobi on eight threads. The [integer objective check](../planes/README.md#exact-bound) needs no optimizer. Run with C++20 and Python 3.10 or newer.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB maskgram.py
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../fibres6/profiles.cpp -o "$tmp/paired"
g++ -O3 -std=c++20 -Wall -Wextra ../sixranks/rank6.cpp -o "$tmp/ranks"
"$tmp/paired" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB replay.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
```
