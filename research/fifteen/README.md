# The fifteen-point case of Frankl’s union-closed sets conjecture

Computer-assisted research draft for independent review, 26 December 2026.

A **strict counterexample** is a finite union-closed family of distinct finite sets with nonempty union in which every point belongs to fewer than half of the members. Write $m$ for the number of members, counting the empty set when present. Let $n$ count the distinct nonzero incidence columns. Points that occur in exactly the same members can be identified without changing the number of members or the proportion containing any remaining point. This identification commutes with union.

**Current reduction.** If any strict counterexample has $n\le15$, the smallest number of members in this class is one of the 17 odd integers from 601 through 633. This concerns a minimum in a restricted class. The proof gives no upper bound on the size of a smallest counterexample on unrestricted grounds.

## Choosing the minimum

Take a counterexample with as few members as possible among those on at most fifteen points, and remove unused and repeated columns. The [fourteen-point theorem](../../entropy/finite/fourteen/README.md) leaves exactly fifteen points. The [601-set theorem](https://hexagonmath.org/2612.01184v9) gives $m\ge601$. These are inputs to this argument.

At even size an inclusion-minimal member could be removed, leaving a smaller strict counterexample. This preserves closure because a union of two remaining members cannot be the deleted member. The top survives, and the degree cap $m/2-1$ is still strictly below half of $m-1$. Thus $m$ is odd. At odd size, if necessary replace a minimal member by the empty set. This preserves size and closure and does not raise any degree.

Use the [stable normalization and structural reductions](reductions/README.md). Compression preserves strict failure and the number of members. Losing a column or merging two columns would contradict the fourteen-point theorem. Minimality is used only for operations that keep the ground size at most fifteen.

## Counting the possible sizes

1. The [triple classification](../../entropy/finite/fifteen/triples/README.md) and the first nine [structural reductions](reductions/README.md#dependency-order) leave at most three triples, disjoint if there are three, and at most 68 four-sets. The [six-pattern bound](reductions/six-patterns/README.md) gives $m\le1415$.
2. For independent uniform members $X,Y$, track the distribution of $X\cup Y$ and the probability that the coordinates already revealed force the next coordinate of $X$ to be absent. In the [entropy estimate](../finite601/paired/README.md#the-entropy-budget) both quantities draw on the same entropy bound. Counting pairs of members that can both be changed in one direction turns the estimate into linear inequalities on the same counts used by the structural reductions.
3. Apply the [integer certificates](../finite601/paired/README.md) below in order. Every step allows all six remaining triple patterns. The endpoints in the first column are those used to form the inequalities. In two places the upper endpoint exceeds the preceding odd ceiling, which only enlarges the range covered by the next calculation.

| Interval checked | Odd sizes newly excluded | Remaining odd ceiling | Integer replay |
|---|---:|---:|---|
| 931–1,415 | 243 | 929 | [Upper interval](../finite601/paired/upper/replay.txt) |
| 601–929 | 45 | 839 | [Paired inputs](../finite601/paired/replay.txt) |
| 601–839 | 29 | 781 | [Three sections](../finite601/paired/second/replay.txt) |
| 601–783 | 26 | 729 | [Membership states](../finite601/paired/third/replay.txt) |
| 601–733 | 24 | 681 | [Common directions](../finite601/paired/fourth/replay.txt) |
| 601–681 | 24 | 633 | [Joint counts](../finite601/paired/fifth/replay.txt) |

## Reproducing the calculation

Run the following from this directory with Python 3.11 or later and a C++20 compiler available as `g++`. Enable Python assertions. The verification uses integer and rational arithmetic and requires no optimization software.

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB verify.py | diff -u replay.txt -
~~~

The [driver](verify.py) runs the triple checks, four [companion packages](../finite203/companions/README.md) and all eleven reductions. For the last two reductions only the counting inequalities enter this proof. The driver also regenerates the two six-point profile lists, checks the small examples, reconstructs every interval certificate and removes an odd size only when its integer comparison is strict. Use `reductions` or `intervals` as an optional argument to run one part. The [recorded output](replay.txt) includes the count left after each step.

The driver takes the fourteen-point theorem, the 601-set theorem and the cited local Frankl-completeness results as inputs. The [601-set verification guide](../finite601/README.md) and the [fourteen-point audit](../../entropy/finite/fourteen/audit/README.md) explain their separate dependencies. The code checks the finite counts and arithmetic certificates. The normalization and the proofs that the inequalities apply to an actual family require mathematical review.
