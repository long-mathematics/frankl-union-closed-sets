# Twelve generators and the three-point count

[Incidence masks](README.md) · [Graph restrictions](../union-products/graph-restrictions/pendants/) · [Program](search.cpp) · [Transcript](quick.txt)

Research draft for independent review · 12 December 2026

**Theorem, using the inputs below.** For $1\le t\le12$ nonempty finite generators, some point belongs to at least half their distinct unions, counting the empty union. In particular any counterexample needs **at least thirteen nonempty union-irreducible generators**. There is no bound on generator sizes or on the number of points.

This proof extends the [two-mask search](README.md). It uses a finite size bound and a theorem from Mira-Cult/math for at most three occurrences per point. The three-point count and the choice of witnesses below apply at every generator count. Frankl's conjecture remains open.

## 1. Reduction to three cases

The [earlier proof](README.md) handles $t\le11$. Assume a strict counterexample with $t=12$ generators. Redundancy would reduce the generator count, so these may be taken to be the irreducible generators. Let $m$ count the rows. Use the distinct maximal masks $\mathcal E$ of [Section 1](README.md#1-incidence-masks), indexing the generators containing representative points. Write $a$ for the largest mask size.

* By the [203-set proof](../../finite203/README.md), $m\ge203$. Omitting any point leaves at least 102 rows. If $a\ge5$, omitting a representative with this mask leaves at most seven generators. The [restriction bound](../../restrictions/README.md) gives fewer than $.59\cdot2^7<76$ rows. Even the earlier [three-quarters bound](../union-products/overlap.md) would suffice.
* If $a\le3$, apply the [three-occurrence theorem](https://github.com/Mira-Cult/math/blob/f2954b0fe94cafe25e3cf38589cd565d60e69d44/notes/combinatorics/union-closed-families/manuscripts/three-generators.md) in the uniform case. It allows arbitrary overlaps. We use that manuscript as an external mathematical input.
* Thus $a=4$. For every maximum mask $A$, [the graph restriction theorem](../union-products/graph-restrictions/pendants/) gives a mask with at least three indices outside $A$. Otherwise the rows missing the representative of $A$ form a restriction keeping more than half the rows with each remaining point in at most two generators. Extending the other mask to a maximal one preserves this lower bound.

Choose $A,B$ as in [Section 4](README.md#4-cases-and-starting-masks), maximizing $r=|A\cup B|$ and then $b=|B|$ among pairs with $|A|=4$. It remains to exclude $(r,b)=(7,4),(7,3),(8,4)$. Since each index belongs to at least three maximal masks, $|\mathcal E|\ge3\cdot12/4=9$.

## 2. Counting three omissions together

For any three distinct maximal masks $X,Y,Z$ let $n_j$ count the rows omitting exactly $j$ of their representatives. For a general number $t$ of generators define
$$
 C_t(X,Y,Z)=
 2^{t-|X\cup Y|}+2^{t-|Y\cup Z|}+2^{t-|Z\cup X|}
 -2^{t-|X\cup Y\cup Z|}.
$$
Then
$$
 C_t(X,Y,Z)\ge n_2+2n_3
 \ge 3(\lfloor m/2\rfloor+1)-m+|\mathcal E|-2. \tag{1}
$$

Indeed, count all selections of generators with weight one when they omit two representatives and two when they omit all three. Counting pair omissions and subtracting one copy of the triple omission gives exactly $C_t$. Every row has a selection and the weights are nonnegative. This argument is important for the negative term, since an upper bound on the number of rows missing all three cannot simply be subtracted.

The three omission counts sum to $m-n_0+n_2+2n_3$, and each is at least $\lfloor m/2\rfloor+1$. As in the [two-mask count](README.md#2-counting-unions-on-the-other-side-of-the-incidence-matrix), the empty mask union and each other maximal mask give distinct rows containing all three representatives. Thus $n_0\ge1+|\mathcal E|-3$. More generally one may substitute the count of **all known distinct mask unions completing none of the three** in place of $|\mathcal E|-2$.

At $m\ge203$ the first two terms on the far right of (1) total at least 103, by parity. We therefore require $C_{12}\ge110$. In particular among any three maximal masks some two have union size at most six.

## 3. Choosing the witnesses

Let $W=[t]\setminus(A\cup B)$. Among all pairs $X,Y$ of distinct maximal masks meeting each other in $W$, maximize the tuple
$$
 (|X\cup Y|,\ \max(|X|,|Y|),\ \min(|X|,|Y|))
$$
in lexicographic order. Such a pair exists by the incident cover condition and $W\ne\varnothing$. Choose $v\in X\cap Y\cap W$. A third maximal mask $Z$ through $v$ must extend outside $X\cup Y$. Now $X$ cannot be contained in $Y\cup Z$, since then $Y\cup Z$ would properly contain $X\cup Y$, contradicting maximality. Likewise $Y$ is not contained in $X\cup Z$.

Thus these three masks are among the usual witnesses after relabelling $v$ to the first index of $W$. Their maximum pair tuple is an upper bound for the tuple of **any** pair meeting each other in $W$, including pairs not meeting $v$. This quantity is unchanged by reordering the witnesses and by interchanging $A,B$ when they have the same size. The usual reduction by symmetries remains valid.

## 4. Replay and scope

Run [search.cpp](search.cpp) with the argument `quick`. The program enforces (1) for all triples among the first five masks, and for triples involving $A$ or $B$ and an additional mask as the search continues. It applies the tuple bound from Section 3 to pairs with a common index in $W$. All other tests, including the bound on unions completing neither $A$ nor $B$, are the [earlier continuation rules](README.md#5-exhausting-continuations). Every possible counterexample would reach a survivor. Extra masks needed to complete a surviving partial antichain are irrelevant when the count is zero.

| $r$ | $b$ | Initial mask options | Starts | Visits | Survivors |
|---:|---:|---:|---:|---:|---:|
| 7 | 4 | 514 | 1,375 | 312,679,429 | 0 |
| 7 | 3 | 472 | 896 | 472,333,535 | 0 |
| 8 | 4 | 314 | 87 | 5,699 | 0 |

There are 785,018,663 visits in total. These are search nodes, including partial antichains rejected by later tests. The counts do not represent nonisomorphic families. From this directory with assertions enabled, use

~~~sh
set -eu
out=$(mktemp -d)
g++ -std=c++20 -O3 -march=native -fopenmp search.cpp -o "$out/search"
OMP_NUM_THREADS=6 "$out/search" quick > "$out/quick.txt"
diff -u quick.txt "$out/quick.txt"
~~~

Omitting the OpenMP flag gives the same counts on one thread. The [transcript](quick.txt) checks the final enumeration only. The mathematical reductions, the cited inputs and the software require independent review.
