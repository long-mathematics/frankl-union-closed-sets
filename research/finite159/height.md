# Height tests on the original union-closed rows

These are additional ways to prune candidates. The 159-set lower bound and the cap calculations do not use the height manuscripts. The witness test below uses Proposition 6 of the [six-level manuscript](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/height/frankl-height-six.tex). The incidence test uses Theorem 8 of the [seven-level manuscript](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/height/frankl-height-seven.tex). The [four upstream diagnostic runs](logs/height-upstream.txt) matched the repository at revision `859454f`. These are tests of finite calculations within the manuscripts. The proofs themselves require mathematical review.

Use $\mathcal H$ for the nonempty members, $M=|\mathcal H|$, $U=\bigcup\mathcal H$, $n=|U|$ after identification of equal incidence columns, and $h$ for the maximum number of members in a strict chain of $\mathcal H$. Assume all degrees are at most $D=\lfloor M/2\rfloor$. Adjoining the empty set gives a strict counterexample to the ordinary conjecture. In particular $M\ge158$ and $n\ge15$ under the size and ground inputs of this package. All statements here use the original reduced family. We need no claim that column compression preserves height.

## 1. A projection test depending only on the size of an ideal

For $X\in\mathcal H$, write $I(X)$ for its number of nonempty submembers including itself, $S(X)$ for its number of supersets including itself, $d(X)$ for the longest chain ending at $X$ counted in members, and $r(X)$ for the longest chain starting there counted in **strict steps**. Thus $d(X)+r(X)\le h$.

**Lemma.** Set $k=n-|X|\ge2$. If

$$
(k-1)(M-I(X))> kD ,
$$

then $r(X)\ge3$.

**Proof.** Project onto $U\setminus X$. The projection is precisely the family of differences $B\setminus X$ for $B\supseteq X$ in $\mathcal H$, by union with $X$. Its height in strict steps above its empty set is $r(X)$. The projection still separates all retained points since every distinction survives restriction.

If $r(X)\le2$, all nonempty proper projected rows are incomparable and any two different ones have union equal to the top. Consequently their missing sets are pairwise disjoint. No missing set can have two distinct points, since they would have identical incidence columns. Each of the $M-I(X)$ original members outside the ideal therefore contains at least $k-1$ exterior points. Summing the exterior degrees gives the opposite inequality. This proves the lemma.

**Small-member corollary.** Every member on at most seven points has $r(X)\ge3$. On seven points there are at most 35 triples by counting, at most nine fours and thirteen fives by the local FC bounds, at most seven sixes, and at most one seven. Hence $I(X)\le65$ even without a disjoint-triple assumption. Smaller supports can be padded inside the ground. Here $k\ge8$, so

$$
M-\frac{kD}{k-1}\ \ge\ \frac{3M}{7}\ \ge\ \frac{474}{7}>65 .
$$

The test applies at **every** height. Several consequences can be checked before any large solve.

* If $v(A)$ counts the one-point extensions of $A$ and $a=|A|\le7$, union closure supplies a chain of length $\min(v(A),7-a)$ in steps to another such small member. Thus
$$
d(A)+\min(v(A),7-a)\le h-3.
$$
At height seven every triple has at most three immediate one-point extensions. A four-set containing a triple has at most two. All members of size at most seven occur in the first four levels.
* For height at most seven the complementary intersection family has rank at most six. Apply Theorem 8 with $R=6$ to $U\setminus X$, whose rank is $r(X)\ge3$. Then
$$
 I(X)+S(X)<M/2+2,\qquad I(X)+S(X)\le\lceil M/2\rceil+1 .
$$
A count already exceeding the bound suffices to reject a partial assignment. For any collection of ordinary anchors of size $a\le7$, summing the left side over all anchors gives a linear row. In ordinary and marked variables its form is
$$
 \sum_{b\le a}(Y_{a,b,a}+W_{a,b,a})
 +\sum_{b\ge a}(Y_{a,b,b}+W_{a,b,b})
 \le (\lceil M/2\rceil+1) F_a.
$$
This counts the anchor itself twice, as required. Use this only when the family to which the counts belong really has height at most seven.
* More generally at height seven a member failing the ideal-plus-filter bound must have $I(X)\ge M-\lfloor kD/(k-1)\rfloor$ if $k\ge2$. This disjunction requires no small-rank hypothesis. It permits an integer solver to switch between two linear tests.

## 2. Detecting the obstruction without constructing the complementary lattice

For a set of points $T$, let $B_T$ be the union of all members avoiding $T$ when there is at least one. It is the greatest member avoiding $T$. The complementary closure of $T$ is $U\setminus B_T$. The closed universe here consists of complements of members of $\mathcal H$, so undefined joins have to be distinguished from defined ones.

For a pair $x,y$ set $B=B_{\{x,y\}}$. Skip it if undefined or equal to any defined $B_{\{i\}}$. For each $A\in\mathcal H$ contained in $B$ test the following conditions.

1. Require $r(A)\ge6$. If $h=7$, this forces $A$ to be inclusion-minimal.
2. Consider the nonempty differences $D\setminus A$ for $A\subsetneq D\subseteq B$ in the family. Their transversal number must be at least three. Indeed adjoining points $T\subseteq B\setminus A$ to the complementary pair closure yields $U\setminus A$ exactly when $T$ hits all these differences. Thus it suffices to reject whenever a pair hits every difference. We may require $r(A)-r(B)\ge3$, since each point of a minimal transversal gives a strict step when adjoined in any order.
3. There must be at least eight members in $[A,B]$. More generally a minimal transversal of size $t$ forces a Boolean join subfamily of $2^t$ members there. For each point of that transversal choose a difference meeting it in just that point, which exists by minimality. Unions of the corresponding rows, using $A$ for the empty choice, realize all distinct traces on the transversal. This argument is dimension independent.
4. Require a missing lift. A lift is exactly a member $C$ containing $A\cup\{x,y\}$ such that no $D$ from step 2 lies in $C$. Indeed the join in the complementary system is the complement of the largest member in $B\cap C$. Start with all $C$ containing $A,x,y$ and remove the supersets of every such $D$. A nonempty remainder excludes this position.
5. Also require a failure of unit rank growth at least two steps above $A$ in the row order. For some $W$ and some $i\in W$, take the greatest submember $D$ of $W$ missing $i$. Require $r(D)\ge r(W)+2$ and $A\subsetneq V\subsetneq D$ for some member $V$. This is exactly the one-point jump in a lower complementary interval. If a jump ends below the upper bound of that interval, its endpoint can itself be used as the bound.

Together these are the obstruction of Proposition 6, with the redundant interval-size and rank-gap tests added for speed. In particular **no witness rules out a candidate subject to that proposition**. Finding one witness establishes only a necessary condition. The quantitative tests in Section 1 can be applied independently.

### Running the filter

`height_filter.py` takes one JSON array of nonnegative integer row masks per input line. Point $j$ is bit $j$ starting at zero. Use contiguous nonzero columns and identify equal columns before running. The code discards the empty row, checks closure and separation, and returns a quadruple of masks $[A,B,x,y]$ or `null`. The last two masks each have one bit set.

```sh
printf '%s\n' '[0,1,2,3]' | python3 -B height_filter.py
python3 -B test_height.py
```

The first command returns `null`. The test program compares witness existence with direct closure and join calculations on 240 deterministic generated examples and on a constructed example known to contain a witness. Different valid witnesses are possible. See [height-test.txt](logs/height-test.txt). The filter is intended for testing the structure of candidates or proposed search constraints. Once a full family is given, testing its degrees directly is cheaper.

## 3. How to use the feedback step with a height restriction

The coordinate projection and selective deletion proof in the [directional lemma](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/research/feedback/notes/capped_edge_bootstrap.md) also works under a cap on nonempty height up to the step before stable compression. Indeed, projections cannot raise nonempty height. A strict chain of nonempty projected members lifts by taking cumulative unions of representatives, and a subfamily cannot have larger height. For a minimum under that height cap, minimizing the number of nonempty members and then the ground, the [height normalization](https://github.com/long-mathematics/frankl-union-closed-sets/blob/859454f3f78be79249846739fccb0b7d6b1624b6/sparse/height.md) gives $M=2D$. Adjoin the empty set. In the directional argument there is no original singleton, so projecting away one point leaves every nonempty row nonempty. Every projected counterexample or selectively trimmed projected counterexample would be smaller at the same height cap.

Thus the proof excluding minimizers with zero or one lower endpoint containing the projected witness goes through. It yields **at least five full edges and at least two residual edges per direction** in this height-constrained minimum. Residual here removes the empty set, top and maximal omissions. The final argument uses a maximal projected witness and separation, without requiring that the order consist of stars. This is useful in a height-constrained search, where applying stable compression without controlling its effect on height could invalidate a deletion argument.
