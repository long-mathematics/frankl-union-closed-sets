# The fifteen-point case of Frankl’s union-closed sets conjecture

Computer-assisted research draft for independent review, 26 December 2026.

A **strict counterexample** is a finite union-closed family of distinct finite sets with nonempty union in which every point belongs to fewer than half of the members. Write $m$ for the number of members, counting the empty set when present. Let $n$ count the distinct nonzero incidence columns. Points that occur in exactly the same members can be identified without changing the number of members or the proportion containing any remaining point. This identification commutes with union.

**Theorem.** Every strict counterexample has at least **16 distinct nonzero incidence columns**. In particular its union has at least **16 elements**. Equivalently, a finite union-closed family with nonempty union on at most fifteen points has a point in at least half its members.

The [601-set theorem](https://hexagonmath.org/2612.01184v9) is an input. This proof combines structural reductions with seven interval certificates. The key estimate charges two contributions to the same entropy budget. One is the bias of the union of two independent uniform members. The other comes from positions where the bits already revealed force the next bit to vanish. Keeping the degrees and the numbers of edges in the same direction lets us charge more at the final step.

## Choosing the minimum

Suppose a counterexample on at most fifteen points exists. Minimize its number of members within that class and remove unused and repeated columns. The [fourteen-point theorem](../../entropy/finite/fourteen/README.md) leaves exactly fifteen points. The [601-set theorem](https://hexagonmath.org/2612.01184v9) gives $m\ge601$. These are inputs to this argument.

At even size an inclusion-minimal member could be removed, leaving a smaller strict counterexample. This preserves closure because a union of two remaining members cannot be the deleted member. The top survives, and the degree cap $m/2-1$ is still strictly below half of $m-1$. Thus $m$ is odd. At odd size, if necessary replace a minimal member by the empty set. This preserves size and closure and does not raise any degree.

Use the [stable normalization](reductions/README.md). If the column of $x$ strictly contains that of $y$, add $y$ to each member containing $x$ but missing $y$ whose enlargement is absent. Different moved members have different images, all previously absent. A union involving a moved member equals the old union enlarged by $y$. If that enlargement was absent, the old union moves too. If the union of unchanged members were moved, an unchanged constituent containing $x$ would already have its enlargement, forcing the union to have its enlargement too. Thus closure survives. Only the degree of $y$ can increase, and it remains at most the degree of $x$. An effective step increases the sum of degrees, so the process stops.

At stability the members containing $x$ and missing $y$ all have their partners with $y$. If $y$ were below both $x$ and $z$, every member containing $x$ would contain $z$ by its partner, and conversely. Equal columns would contradict the fourteen-point theorem after identification. The strict containments therefore form disjoint stars. The [structural reductions](reductions/README.md) bound the number of centers by three and the number of leaves at each center by two. Minimality is only needed for operations that keep the ground size at most fifteen.

## Counting the possible sizes

1. The [triple classification](../../entropy/finite/fifteen/triples/README.md) and the first nine [structural reductions](reductions/README.md#dependency-order) leave at most three triples, disjoint if there are three, and at most 68 four-sets. The [six-pattern bound](reductions/six-patterns/README.md) gives $m\le1415$.
2. For independent uniform members $X,Y$, track the distribution of $X\cup Y$ and the probability that the coordinates already revealed force the next coordinate of $X$ to be absent. In the [entropy estimate](../finite601/paired/README.md#the-entropy-budget) both quantities draw on the same entropy bound. Counting pairs of members that can both be changed in one direction turns the estimate into linear inequalities on the same counts used by the structural reductions.
3. Apply the [integer certificates](../finite601/paired/README.md) below in order. Every step allows all six remaining triple patterns. The first column gives the interval to which the certificate is applied. In two places the upper endpoint exceeds the preceding odd ceiling, which only enlarges the range covered by the next calculation.

| Interval checked | Odd sizes newly excluded | Remaining odd ceiling | Integer replay |
|---|---:|---:|---|
| 931–1,415 | 243 | 929 | [Upper interval](../finite601/paired/upper/replay.txt) |
| 601–929 | 45 | 839 | [Paired inputs](../finite601/paired/replay.txt) |
| 601–839 | 29 | 781 | [Three sections](../finite601/paired/second/replay.txt) |
| 601–783 | 26 | 729 | [Membership states](../finite601/paired/third/replay.txt) |
| 601–733 | 24 | 681 | [Common directions](../finite601/paired/fourth/replay.txt) |
| 601–681 | 24 | 633 | [Joint counts](../finite601/paired/fifth/replay.txt) |
| 601–633 | 17 | None | [Degrees and paired edges](../finite601/paired/sixth/replay.txt) |

The last step uses [products of section counts](../finite601/paired/README.md#products-within-a-section) and the [position of each bit](../finite601/paired/README.md#retaining-information-about-the-order). For example, suppose point $i$ has degree $\deg(i)$ and $r_i$ pairs of members differing only at $i$. The directional lemma gives $r_i\ge5$ and strict failure gives $m-1-2\deg(i)\ge0$. Consequently $(r_i-5)(m-1-2\deg(i))\ge0$. Expanding it in counts of ordered pairs lets us retain the dependence between these two quantities.

The [last integer comparison](../finite601/paired/README.md#closing-the-last-interval) gives $m<501.968$ under the assumption $601\le m\le633$. That contradiction suffices. A [second calculation](../finite601/paired/README.md#a-second-certificate-for-the-last-interval) on the same range also counts union representations by both input ranks, follows forced omissions through successive positions and charges a center for its second leaf. It gives $m<417.283$. The two calculations share their earlier reductions.

For an interval $[l,h]$ with replay numerator $p$ and positive denominator $q$, eliminate only the odd integers $m$ in that interval satisfying $mq>p$. The seven checks eliminate all 408 possible odd integers. This contradicts the existence of the chosen minimum and proves the theorem. The proof supplies no upper bound on a minimum over unrestricted grounds.

## Reproducing the calculation

Run the following from this directory with Python 3.11 or later and a C++20 compiler available as `g++`. Enable Python assertions. The verification uses integer and rational arithmetic and requires no optimization software.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB verify.py | diff -u replay.txt -
~~~

The [driver](verify.py) runs the triple checks, four [companion packages](../finite203/companions/README.md) and all eleven reductions. For the last two reductions only the counting inequalities enter this proof. The driver also regenerates the two six-point profile lists, checks their digests and the small examples, reconstructs every interval certificate and removes an odd size only when its integer comparison is strict. Use `reductions` or `intervals` as an optional argument to run one part. The optional flag `--jobs 4` runs up to four independent checks at once in the interval part. The default is one. The driver applies the resulting bounds in the same order either way. The [recorded output](replay.txt) includes the count left after each step. Use `--short` to omit the extra calculations for the second certificate. The short route still checks all seven intervals.

The driver takes the fourteen-point theorem, the 601-set theorem and the cited local Frankl-completeness results as inputs. The [601-set verification guide](../finite601/README.md) and the [fourteen-point audit](../../entropy/finite/fourteen/audit/README.md) explain their separate dependencies. The code checks the finite counts and arithmetic certificates. The normalization and the proofs that the inequalities apply to an actual family require mathematical review.
