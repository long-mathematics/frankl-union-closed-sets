# Counting the rows forced by two intersecting generators

Research draft for independent review · 11 December 2026 · [Component comparison](transfer.md) · [Integer replay](overlap_checks.txt)

Let $\mathcal F$ be a strict counterexample to Frankl's conjecture. Include the empty set. Restrict to the members contained in any fixed set of points, keeping at least half the members. For example one may keep the members avoiding **any one specified point**.

**Theorem.** If the restriction has $g$ nonempty union-irreducible generators and $a$ members, then
$$
 a\le \frac34\,2^g .
$$
Thus at least one quarter of the generator selections repeat unions, after counting one selection for each distinct union. If the generators are pairwise incomparable, then $a<\frac{37}{50}2^g$. These bounds need no enumeration.

More precisely, join the generators of the restriction when they intersect. There is a single component with all the following properties.

* It has **at least six generators** spanning at least seven points, with no point in all the generators.
* Writing $t$ for its generator count and $l$ for its number of unions including the empty union, $l\le(3/4)2^t$. If its generators are pairwise incomparable, $l<(37/50)2^t$.
* It fails the packing test using both individual generators and intersecting pairs below.

The six-generator minimum uses a finite check on incidence patterns. The seven-point minimum uses the [earlier classification](components.md). There is no upper bound on the number of points in a generator. The argument below is a sufficient test for the [local comparison question](transfer.md#1-a-local-question-sufficient-for-frankl), which remains open in general.

A [further argument](ideals.md) requires the same component to be nondistributive and gives a test using conditional omission probabilities. The [dense case](dense.md) gives an infinite class where the packing test is insufficient and a different comparison succeeds.

## 1. Entropy and the overlap of forced rows

All logarithms in this note are to base two. Use the [reduction](transfer.md#1-a-local-question-sufficient-for-frankl) and let $H$ be a component where the comparison fails. Thus $H$ contains the empty set and has $l$ members on its support $U$. Write $q_i$ for the fraction of its members omitting $i$. There is a random nonempty union-closed family $W$ on $U$, stable under adjoining each member of $H$, such that for a uniform row $Z$ given $W$,
$$
 \Pr(i\in Z)<q_i\quad(i\in U),\qquad \mathbb E\log |W|\le\log l .
 \tag{1}
$$
All probabilities average over both sources of randomness. No point belongs to all the generators, by the common-point argument in that reduction.

For any nonempty $S\in H$ let $K_S$ be the number of rows of $W$ agreeing with $Z$ outside $S$. Write $h_S=\mathbb E\log K_S$, the conditional entropy on $S$ given $W$ and that exterior. Over every exterior, exactly one row contains $S$, by stability. Consequently
$$
 2^{-h_S}\le\mathbb E[1/K_S]=\Pr(S\subseteq Z)<q_i\qquad(i\in S).
 \tag{2}
$$
By the chain rule, for any nonnegative $\gamma_S$ with $\sum_{S\ni i}\gamma_S\le1$ at each point,
$$
 \sum_S\gamma_S h_S\le\mathbb E\log |W| .
 \tag{3}
$$
Indeed read the points in a fixed order given $W$. In the expansion of each conditional entropy every point read is conditioned on at least its full past.

Now let $i\in S\cap T$ for two distinct members of $H$. Put $r=\Pr(T\setminus S\subseteq Z)$ and $s=\Pr(S\setminus T\subseteq Z)$. Use $r=1$ or $s=1$ for an empty difference. For any $0<\beta<1$,
$$
 \boxed{\quad
 q_i>\beta^r 2^{-h_S}+(1-\beta)^s 2^{-h_T}.
 \quad} \tag{4}
$$
In fact count the probability that $Z$ contains $S$ or $T$. Allocate the overlap with weights $\beta,1-\beta$. In the $S$ contribution the decision whether the unique row containing $S$ also contains $T$ is determined by the exterior of $S$. Hence that contribution is
$$
 \mathbb E\!\left[\frac{\beta^{{\bf1}_{T\setminus S\subseteq Z}}}{K_S}\right]
 \ge\beta^r2^{-h_S}
$$
by the arithmetic-geometric mean inequality. The other contribution is analogous. Both events imply $i\in Z$, proving (4).

With $f$ the binary entropy, take $\beta=x$ and apply the weighted arithmetic-geometric mean inequality to the two terms divided respectively by $x,1-x$. For $0<x<1$ this gives
$$
 xh_S+(1-x)h_T >
 \log(1/q_i)+(1-r)x\log(1/x)+(1-s)(1-x)\log(1/(1-x)).
 \tag{5}
$$
In particular put $q(D)=\min_{j\in D}q_j$ for nonempty $D$ and $q(\varnothing)=1$. Since $r\le q(T\setminus S)$ and $s\le q(S\setminus T)$, taking $x=1/2$ gives
$$
 h_S+h_T>2\log(1/q(S\cap T))+2-q(T\setminus S)-q(S\setminus T).
 \tag{6}
$$

**Packing test.** Use any nonnegative multipliers on the single inequalities $h_S>\log(1/q(S))$ and the pair inequalities (6). Collect the resulting coefficients $\gamma_S$ on the left, with each pair contributing its multiplier to both members. If they satisfy (3)'s point constraints and the combined right side is at least $\log l$, (1) is impossible. This uses only strict inequalities with at least one positive multiplier.

## 2. An unrestricted estimate on repeated unions

Let $t$ be the number of generators of $H$ and $\theta=l/2^t$. If a generator is contained in another, selecting both gives the same union as selecting only the larger with the same remaining choices. Discarding all selections with both gives $\theta\le3/4$.

Suppose instead the generators are incomparable and $\theta\ge37/50$. Write
$$
 \delta=\log(1/\theta),\qquad b=1/(2\theta)\le25/37,\qquad c=97/222 .
$$
We have $\delta<c<1/2$ since $50^{222}<2^{97}37^{222}$. If $d_i$ generators contain point $i$, counting selections avoiding them gives
$$
 q_i\le 2^{-d_i}/\theta,\qquad h_S>d_i-\delta\quad(i\in S).
 \tag{7}
$$
In particular $q_i\le b$, improved to $b/2$ whenever $d_i\ge2$.

Fix $i$ in $d=d_i\ge2$ generators. For any two of them $S,T$, we claim
$$
 xh_S+(1-x)h_T>d-\delta+4c\,x(1-x)\qquad(0<x<1).
 \tag{8}
$$

* If one difference, say $T\setminus S$, contains a point in at least two generators, then $r\le b/2$ and $s\le b$ since the generators are incomparable. The extra terms of (5) are at least
  $$
   (1-b)f(x)+(b/2)x\log(1/x)
   \ \ge\ 4(1-5b/6)x(1-x)\ \ge\ 4c\,x(1-x).
  $$
  Here $f(x)\ge4x(1-x)$ and $\log(1/x)\ge(4/3)(1-x)$. The former follows by expanding $1-f((1+z)/2)$ in the even powers $z^{2j}$ with coefficients $1/((2j)(2j-1)\ln 2)$, all positive and summing to one. The latter follows from $-\ln x\ge1-x$ and $\ln2<3/4$.
* Otherwise both nonempty differences consist entirely of private points. Let $C=S\cap T$, let $k$ be the number of unions of the other generators and let $k'$ count their distinct projections off $C$. Selecting neither $S$ nor $T$ gives $k$ rows. Each of the three other choices gives $k'$ rows because it covers $C$, and the two private differences distinguish the four choices. Thus $l=k+3k'$. On either difference every point has omission probability
  $$
   (k+k')/l=(1+2k/l)/3\le(1+b)/3
  $$
  since $k\le2^{t-2}$. Thus $1-r,1-s\ge(2-b)/3\ge c$, proving (8) by (5) and the same entropy bound.

Write $u=\sqrt{x(1-x)}\le1/2$. We have
$$
 d(1/2-u)+4cu^2\ge c>\delta ,
$$
since the left side is decreasing on this interval for $d\ge2$. Consequently (8) gives
$$
 xh_S+(1-x)h_T>\frac d2(\sqrt x+\sqrt{1-x})^2.
$$
Taking $x=h_T^2/(h_S^2+h_T^2)$ proves
$$
 \frac1{h_S}+\frac1{h_T}<\frac2d .
$$
Sum over all pairs at $i$ to get $\sum_{S\ni i}1/h_S<1$ over the generators. At a point of degree one the single summand is also less than one because every generator meets another, so (7) somewhere in that generator gives $h_S>2-\delta>1$. The one-generator component was already excluded by the common-point test.

The weights $\gamma_S=1/h_S$ on the generators can therefore all be increased by a common factor greater than one while remaining feasible in (3). This gives $\mathbb E\log |W|>t\ge\log l$, a contradiction. The result for the whole restriction follows because its ratio $a/2^g$ is the product of the component ratios, each at most one.

The reciprocal argument is useful more generally. In any component satisfying (1) some point must have $\sum_{S\ni i}1/h_S\ge t/\log l$. Otherwise scale all the reciprocal weights by $\log l/t$ and slightly increase them. This test and (4) do not rely on the numerical threshold above.

## 3. Excluding five generators

The [program](overlap.cpp) uses only the packing test (2), (3), (6) in this part. The [replay](overlap_checks.txt) gives the following counts.

| Generators | Connected patterns without a common point | Certified by singles first | Certified with pairs | Remaining |
|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 9 | 6 | 3 | 0 |
| 4 | 875 | 739 | 136 | 0 |
| 5 | 9,321,321 | 8,851,483 | 469,838 | 0 |

The allocation between columns depends on the certificate search. An [earlier calculation](transfer.md#5-components-with-at-most-four-generators) used exact products for the single inequalities and different methods for the remaining cases through four generators.

**Patterns.** At a point record the mask of the generators containing it. Let $P$ be the set of distinct masks. Repeated masks do not change the collection of distinct unions up to copying coordinates, the omissions used in (2) and (6), or the load constraints. The entropy argument still uses all points of $W$. No identification of equal columns in $W$ is presumed.

Each mask is nonempty and proper since the common-point case is settled. Enumerate all subsets of masks of size at least two, marking their images under all permutations of the $t$ generators as visited. For each representative add the singleton masks in every way up to permutations fixing that set of larger masks. A generator is represented by the set of masks containing its index. Starting at the first generator, repeatedly include those meeting the ones reached and check that all are reached. Reject a generator equal to the union of the other generators contained in it, which also rejects empty and repeated generators. This leaves exactly the required patterns.

A [separate count](orbit_check.py) averages the number of patterns fixed by each permutation. Select each orbit of masks independently with probability one half. For every cut require an orbit with a crossing mask. For each generator and each union omitting it require an orbit with a mask distinguishing the two. The program computes the probability of hitting all these requirements by exact inclusion and exclusion. At five generators this gives 1,072,767,402 labeled patterns and 9,321,321 up to relabeling. This cross-check concerns coverage alone.

**Counting.** Let $D$ consist of all unions of masks in $P$, including the empty union. Then
$$
 l=|D|,\qquad lq_i=|\{J\in D:P_i\subseteq J\}|
$$
for a point of mask $P_i$. Indeed if we select the generators outside an index set $B$, the omitted points have precisely the masks contained in $B$. Replacing $B$ by the union of those masks gives a canonical $J\in D$ with the same omissions. Conversely each $J\in D$ recovers itself this way. The program forms $D$ by starting at the empty union and, for each mask, adjoining its union with every previous result. An integer bit set suffices for all 32 possible index sets.

**Certificates.** Scale the logarithms by $L=16384$. Compute $\lfloor L\log j\rfloor$ as the zero-based highest bit of $j^L$ by repeated squaring. The ceiling agrees exactly for powers of two and is one greater otherwise. For $\log(1/q_i)$ subtract the upper bound for $\log(lq_i)$ from the lower bound for $\log l$. Multiply through by $l$ for exact rational terms and use the upper bound for the target $\log l$.

The program searches with a simplex tableau, first on the generators and then allowing pairs. Each column has load one per selected generator containing the point, so a pair may use two units at a point. Only maximal masks are needed during the search. Before accepting, the program checks the nonnegative integer numerators and positive denominator directly against **every** mask and the target. No optimality claim, floating-point tolerance or solver is needed.

## Replay

Use C++20 with Boost.Multiprecision headers and assertions enabled.

~~~sh
g++ -O3 -std=c++20 -march=native overlap.cpp -o /tmp/frankl-overlap
/tmp/frankl-overlap | diff -u overlap_checks.txt -
python3 -IB orbit_check.py
~~~

The same output was obtained with the additional flags `-fsanitize=undefined -fno-sanitize-recover=all`. The proofs and computations were prepared with AI assistance for independent review. The unrestricted comparison and Frankl's conjecture are still open in this work.
