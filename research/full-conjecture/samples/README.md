# Frankl's conjecture from points that vary in a sample

Research draft for independent review · 12 December 2026 · [Research index](../../ongoing.md) · [Exact arithmetic](sampling_checks.txt) · [Pair census](pairs.txt)

Take a finite union-closed family $F$ of $m\ge2$ distinct sets. Choose $t$ of its members uniformly **without replacement**, where $2\le t\le m$. A point varies if some sampled sets contain it and others omit it. Define
$$
 D_t=\max_{i\text{ varying in the sample}} d_i(F),
 \qquad d_i(F)=|\{X\in F:i\in X\}|.
$$
The degree is measured in the **entire original family**. A varying point always exists. No assumption about the empty member is needed.

**Sampling theorem.** Frankl's conjecture is equivalent to
$$
             \mathbb E D_{\lceil\log_2 m\rceil}\ \ge\ m/2
             \qquad\text{for every odd }m\ge3. \tag{1}
$$
Thus the necessary sample in this formulation grows only logarithmically. The reverse implication uses no estimates. If all degrees are strictly below half, so is every sample maximum. An even failure of size $2r$ gives an odd one by deleting a minimal row. This preserves closure and leaves all degrees at most $r-1$, and two distinct rows alone cannot fail.

**Open stronger question.** Can one always take just two rows, including for even $m$? In other words, is
$$
 \boxed{\quad \sum_{\{X,Y\}\subseteq F,\ X\ne Y}
       \left(2\max_{i\in X\triangle Y}d_i(F)-m\right)\ge0\ ?\quad} \tag{2}
$$
Every unordered pair is counted once. This would imply (1) by growing the sample in random order. We verify (2) through six points, with equality characterized, and give two ways to extend these checks to unbounded grounds. The proof of (1) alone cannot establish (2).

**Update.** The [split argument](split.md) proves (2) for any family whose inclusion order is a distributive lattice, with no bound on size or ground. Equality forces a Boolean cube after removing constant and duplicate columns.

## 1. The decision tree estimate

Assume Frankl's conclusion holds for all union-closed families. At each node of a binary decision tree, the possible rows are a subfamily determined by the answers given so far. They remain union-closed. As long as two or more remain, remove all constant points from consideration. The rows are still distinct, so the remaining union is nonempty. There is a **varying** point belonging to at least half these rows. Split on this point and continue in each child.

We prove a statement for any family with such a tree, without using closure again. Fix $t\ge2$. At every node with $t\le m\le2^t$ rows, measuring degrees within that node,
$$
       \mathbb E D_t\ge
       \begin{cases}
         m/2 & m\text{ odd},\\
         (m-1)/2 & m\text{ even}.
       \end{cases} \tag{3}
$$
Induct by node size with **the same sample size** $t$. Let $a$ and $b=m-a$ be the numbers on the presence and absence sides of the split, so $\lceil m/2\rceil\le a\le m-1$. If the sample meets both sides, it earns at least $a$. A sample entirely on one side earns at least its score within that child, as lifting to the parent cannot reduce a degree. The child therefore gives at least $(a-1)/2$ or $(b-1)/2$ in expectation. A child smaller than $t$ is never used, which also supplies the base case. It follows that
$$
  2\mathbb E D_t\ge 2a-\frac{L(a)}{\binom mt},
  \qquad L(a)=(a+1)\binom at+(3a-m+1)\binom{m-a}t. \tag{4}
$$
We use zero for a binomial coefficient with upper index below the lower one.

### Only the endpoints need checking

For $t\ge3$, the second forward difference of $L$ at $a$ is
$$
 (t+1)\binom{a+1}{t-1}
 +(3a-m+1)\binom{b-2}{t-2}
 -6\binom{b-2}{t-1}.
$$
It is nonnegative. The first term covers at least four copies of the last binomial coefficient. For the other two use $3a-m+1\ge a+1$ and
$2\binom{b-2}{t-1}\le a\binom{b-2}{t-2}$.
Here $b\ge3$ wherever the second difference is needed. Hence (4) is concave in $a$ and has a minimum at an endpoint.

* At $a=m-1$, the fraction in (4) is $m-t$, which suffices.
* At $a=b=m/2$, the fraction is $(m+2)\binom at/\binom mt\le1$. Indeed the first three factors of the ratio are $2^{-3}(m-4)/(m-1)$ when $a\ge t$, and each further factor is at most $1/2$. Use $m\le2^t$ and $(m+2)(m-4)\le m(m-1)$.
* At $a=b+1$, the numerator is $(m+4-t-2t/a)\binom at$, using $\binom{a-1}t=(1-t/a)\binom at$ when $a\ge t$. The coefficient is at most $m+1$. The ratio $\binom at/\binom mt$ is at most $2^{-t}$, since the first three factors give $2^{-3}(m+1)(m-3)/(m(m-2))$ and all later ones are at most $1/2$. Since $m$ is odd, $m+1\le2^t$. Again the fraction in (4) is at most one.

When $a<t$ both terms of $L$ vanish. For $t=2$ only $m=2,3,4$ arise. The lower bounds from (4) for $2\mathbb E D_t$ are respectively $2,3$ and at least $3$. This proves (3), hence (1).

## 2. Why reducing the sample needs more than these splits

For arbitrarily large $h$ there is a family of $m=2^h-1$ rows with such a tree but $\mathbb E D_{h-1}<m/2$. Recursively split the rows into groups of sizes differing by at most one. Use a different point for every split, present exactly on the larger child, breaking ties arbitrarily. A row consists of all points assigned to it in this way. The rows are distinct since any two separate at a split. These families fail union closure. For example, the root point and a point assigned within the other child occur separately and never together.

Write $a=2^{h-1}$ and $t=h-1$. The root degree is $a$ and all other degrees are at most $a/2$. With probability
$$
        P=\frac{\binom at+\binom{a-1}t}{\binom{2a-1}t}
$$
the root does not vary. Hence $\mathbb E D_t\le a-aP/2$. Each ratio in $P$ is $(1+o(1))2^{-t}$ since the $t$ successive factors are each $(1+O(t/a))/2$ and $t^2/a\to0$. Consequently $aP\to2$, so the claimed upper bound is strictly below $m/2$ for large $h$.

These examples show sharpness of the **tree argument** on this sequence of sizes. They give no counterexample to (2) under union closure.


## 3. The pair average and the entropy average

Order the points by nonincreasing $p_i=d_i/m$. Let $W_i$ be the probability that a uniform unordered pair of distinct rows first differs at point $i$. Then the left side of (2) divided by $m\binom m2$ equals $\sum_i W_i(2p_i-1)$.

For a uniform row $X$ put $e_i=H(X_i\mid X_1,\ldots,X_{i-1})/\ln m$. Then
$$
                \frac{\mathbb E D_2}{m}=\sum_i p_iW_i\ \ge\ \sum_i p_i e_i . \tag{5}
$$
Indeed for any initial segment, write $w_j$ for the positive proportions of rows in its different trace classes. The cumulative $W$ and $e$ are respectively
$$
     \frac{1-\sum_j w_j^2}{1-1/m},
     \qquad \frac{-\sum_j w_j\ln w_j}{\ln m}.
$$
The former is at least the latter by bounding the convex function $-\ln x$ by its chord between $1/m$ and $1$, then averaging with weights $w_j$. Summation by parts proves (5). This comparison holds for arbitrary families. Thus showing that the entropy average on the right is at least half would suffice for (2). The entropy weights here come from a fixed order. The [optimized projection weights](../union-products/rate-equivalence.md) use different constraints.

## 4. Extending the pair inequality

**Products.** Suppose (2) holds for each factor of a direct product on disjoint grounds. Take two independent uniform rows of the product conditioned to be different. At the first differing factor in a fixed order of the factors, their entries form a uniform distinct pair. The frequency of a point in this factor is unchanged in the whole product. Thus the expected maximum frequency is at least half. This allows arbitrarily many factors covered by the six-point check.

**A very frequent varying point.** Suppose a split has child sizes $a,b$ as above and **both children satisfy (2)**, interpreted as a zero sum on one row. Cross pairs contribute at least $ab(2a-m)$ to the score in (2). Within the children the respective losses from evaluating the score on the parent are at most $b\binom a2$ and $a\binom b2$. The parent score is therefore at least
$$
                      ab(4a-3m+2)/2 .
$$
In particular, a split with $4a\ge3m-2$ suffices. One can use both extension rules repeatedly. A smallest family violating the pair inequality could have no varying point of such high degree.

## 5. Exact check through six points

**Finite result.** If there are at most six distinct varying incidence columns, (2) holds. Equality occurs precisely when deleting the constant points and retaining one copy of each varying column gives a full Boolean cube.

Deleting constants and duplicate columns preserves the rows as distinct, union closure and the maximum on every pair. So we can enumerate on a labelled ground of at most six points, requiring full union. We allow constant present columns and repeated columns during enumeration. In a full cube after these deletions every varying degree is half, giving equality. Conversely, for each zero score the program checks that $m=2^k$ where $k$ is the number of distinct varying columns, which forces that cube.

The [C++ census](pairs.cpp) processes rows in decreasing cardinality, starting with the mandatory top. A row $x$ can be included exactly when all its unions with earlier included rows are already present or equal $x$. Every other required union would have strictly greater cardinality, so it cannot be supplied later. The function `legal` computes the bit mask of all such unions by setting each bit of $x$ in all rows simultaneously. The empty member is optional and is tested both ways. Families with fewer than two members are skipped.

After deciding all nonempty rows of sizes at least $n-2$, keep just the first encountered prefix in each orbit under all $n!$ permutations. The completed prefixes of decisions form a permutation-invariant collection. Relabelling gives a bijection between continuations of two prefixes in the same orbit. Thus we can weight each count by the number of **distinct** images of its prefix. No further symmetry reduction is needed. At six points the next twelve decisions distribute the work among threads.

The score is calculated by splitting trace classes in nonincreasing degree order. If a class splits into parts of sizes $s,r$, exactly $sr$ pairs first differ at this column. Every unclassified pair scores at least the minimum column score. A strictly positive lower bound permits early termination. Once all remaining scores coincide their total is exact. The calculation uses integers and keeps assertions enabled.

The [output](pairs.txt) records 4,745,158,424 visits before testing empty-member choices on six points, representing **151,930,948,471** labelled families with full union and at least two members after orbit weighting and both choices. There were 876 equalities. As a counting check, the cube cases correspond to partitions of the ground together with one extra label. Its block records the constant points and each other block records one varying column. Exclude the one-block partition. This gives $877-1=876$ at six points. A second run with undefined-behavior sanitization produced identical output.

The [Python check](check_sampling.py) independently sums over pairs on four points including unused points, verifies 349,454 instances of the decision tree recurrence through $t=10$ and checks the tree obstruction through $h=100$. The general recurrence is proved in Section 1. These checks and the finite result need independent review.

~~~sh
python3 -IB check_sampling.py | diff -u sampling_checks.txt -
g++ -O3 -march=native -std=c++20 -fopenmp -Wall -Wextra pairs.cpp -o /tmp/frankl-sample-pairs
OMP_NUM_THREADS=12 /tmp/frankl-sample-pairs | diff -u pairs.txt -
~~~

The proof and code were prepared with AI assistance. Neither the unrestricted pair inequality nor Frankl's conjecture is established here.
