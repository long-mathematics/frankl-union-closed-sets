# Centering the intersection matrices on the triple layer

Computer-assisted research draft for independent review, 23 December 2026.

Assume the [conditional ceiling of 1,071](../links/README.md) and its earlier reductions for a normalized size minimum among counterexamples on at most fifteen points. In particular the size is odd and the triple layer has one of [six types](../predecessors/README.md). For $981\le m\le1071$ our [integer certificate](replay.txt) gives $m<1058.826$. This leaves a conditional ceiling of **1,057**, or 240 odd sizes together with the [579-set draft](../six/README.md). No ceiling is asserted for general counterexamples. These tests leave the fifteen-point question open.

## Subtracting an orbit profile

For $1\le l\le 7$ take the vector indexed by lists of $2l$ distinct points whose entries for a set $A$ are
$$
 2^{-l/2}\prod_{i=1}^l (1_{p_i\in A}-1_{q_i\in A}).
$$
Write $K_l(A,B)$ for its inner product with the vector for $B$. With $a=|A|$, $b=|B|$, $h=|A\cap B|$ and falling factorials, this equals
$$
 \sum_{i=0}^{l}(-1)^i\binom li(h)_{l-i}(15-a-b+h)_{l-i}(a-h)_i(b-h)_i .
$$
Indeed each positive pair connects the intersection to the exterior, and each negative pair connects the two differences. Orientation gives the factor $2^l$ canceled by normalization. The vector vanishes for $\min(a,15-a)<l$.

Relabel the actual triple layer canonically as in the predecessor note. Within each layer type $c$, let $k(A)$ be the orbit of $A$ under block symmetries. Test any fixed integers $w_a$ and $y_{c,k}$, using ranks 3 through 14. The quadratic form of $K_l$ on
$$
 v_A=w_{|A|}1_{A\in\mathcal F}-y_{c,k(A)}
$$
is nonnegative. The first square uses the existing rank and pair probabilities because the kernel is invariant under relabelling. Define $M_{c,ij}$ as the sum of $K_l(A,B)$ over all ordered pairs in orbits $i,j$ of this type. Write $x_{c,i}$ for the joint probability of the type and membership of a specified set in orbit $i$ after randomizing the block symmetries. Write $p_c$ for the probability of the type. The contributions to the **negative** quadratic form beyond the negative first square are
$$
 \sum_{c,i,j} M_{c,ij}\left(2 w_{a(i)}x_{c,i}y_{c,j}-p_c y_{c,i}y_{c,j}\right).
$$
The empty-set coordinate of the type gives $p_c$. All terms are linear in the existing variables. This ties the variation in the orbit profile to the intersection counts between larger sets. It also works when the type has probability zero.

[The generator](harmonic.py) fixes a representative of orbit $i$ and multiplies by its orbit size. For a block of size $d$ occupied in $s$ positions, the number of choices of $t$ positions of the second set giving intersection $u$ is $\binom su\binom{d-s}{t-u}$. Multiply across blocks, sum intersections and include every block vector of orbit $j$. Symmetry supplies the other triangle. The [separate test](test_orbits.py) uses sparse orbit profiles on six concrete union-closed examples. Direct pairing of subsets agrees with the expanded form in each of the 42 checks.

## Extensions within blocks

Fix any anchor, present or absent. Choose a collection of blocks and take all their points outside the anchor as available additions. If $d$ single additions give present sets and $n_j$ counts present extensions by exactly $j$ available points, union closure gives $n_j\ge\binom dj$ for $j\ge 2$. Thus for each integer $b\ge j-1$,
$$
 n_j\ge\binom bj+(d-b)\binom b{j-1}
$$
by the nondecreasing first differences. [The code](cube.py) averages over block symmetries within each type, multiplying by the type probability. It counts extensions by products of binomial coefficients. The test also checks these inequalities on the example with three disjoint triples.

## Checking the bound

The verifier uses 453,778 linear inequalities including 899 [joint directions](links.json), 52 [centered directions](rays.json) and 38,545 extension inequalities, plus 7,874 earlier Gram blocks. We chose the centered directions at trial solutions by subtracting the conditional mean profile in the quadratic form and testing negative eigenvectors of the resulting rank matrix. These floating-point choices serve only to find integer tests. Discovery used Gurobi with seven threads. The [objective calculation](../planes/README.md#exact-bound) uses only integers at scale $10^{40}$ and allows full unit-interval error on all nonconstant coordinates. The earlier hypotheses require separate review.

Run in this directory with Python 3.10 or newer and assertions enabled.

```bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
python3 -IB test_orbits.py | diff -u tests.txt -
```
