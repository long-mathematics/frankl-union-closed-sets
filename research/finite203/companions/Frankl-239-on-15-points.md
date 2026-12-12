# A further exclusion on fifteen points at 237 members

> **Correction, 12 December 2026.** Use this draft with the supplement `MARKED-OUTPUTS.md` and its separate verification archive `Frankl-marked-outputs-and-341-verification.zip`. That calculation supersedes the indicated star cases on 15 through 17 columns, including the corresponding repository cases. Apply the remaining certificates only after those exclusions, when the omitted marked terms vanish. Historical replay counts include superseded cases.

Research draft for independent review · 12 December 2026

**Proposed bound.** A strict counterexample to Frankl’s union-closed sets conjecture with at most fifteen distinct nonzero incidence columns has at least **239 members**. Equivalently, any counterexample with at most 238 members requires at least sixteen distinct columns, hence at least sixteen distinct points. The restriction on size is essential to what has been shown so far. See the [203-set proof](../README.md) for the unrestricted bound.

## Scope and inputs

The starting input is the 237-member bound on this ground in `columns.md`. This archive includes that argument and its two predecessors. Their certificates are separate. In particular the [fourteen-point proof](https://github.com/long-mathematics/frankl-union-closed-sets/tree/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen), [two-triple projection and signature bounds](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen/context/frankl_restrictions.md), [rank proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md) and their dependencies are mathematical inputs.

Minimize the number of rows, then the number of columns in the restricted class, making the reductions of the previous drafts. Each row is a distinct finite set. Repeated nonzero columns can be merged. A strict failure means that the union is nonempty and each point occurs in fewer than half the rows. Deleting a minimal member of an even minimum preserves a nonempty union, closure and strict failure. Thus it suffices to exclude 237 rows on fifteen points. We may take the empty set present and stabilize the column order. The degree cap is 118.

## Two intersecting triples

The earlier exclusion of two common points applies. For one common point we use the notation of the one-point overlap proof in `columns.md`. Project off the five points of the two triples. The weight $a$ of each exterior row is the cardinality of its fibre $H$. The score $D(H)$ adds 41 for the common point, 25 for each other marked point and deducts 69 per trace. The base weight is $w$ and the score budget off the base is
$$
B=141\cdot118-69\cdot237-47-25\max(0,w-4)=238-25\max(0,w-4).
$$
There are at most three impure nonbase fibres, since each costs at least 69. Exactly $b$ nonbase fibres have weight one, each of score 72. Call them exceptions.

For a maximal exterior column $x$ choose the nonempty projected rows avoiding it as $\mathcal Q$. Prefer $x$ whose omission row $M_x$ is pure. Adjust weights to at least six. The same two cube witnesses and the charge $D(H)+19(a-6)$ give the adjusted weighted degree cap and lower bound on the adjusted total $M$
$$
C=118-54-17+5b+\lfloor(B-72b)/19\rfloor,\qquad M\ge N=119-w.
$$
Here the 54 pays for nine shared rows of two maximal columns and the 17 is the surplus of the shared cube witnesses. A shortfall of five per exception covers all exceptions occurring at the column being bounded. Every nonzero column of the avoiding family is dominated by a maximal exterior column distinct from $x$.

The capacity enumeration in `over237.py` leaves six possibilities.

| $w$ | $b$ | $C$ | $N$ |
|---:|---:|---:|---:|
| 3 | 2 | 61 | 116 |
| 3 | 3 | 63 | 116 |
| 4 | 1 | 60 | 115 |
| 4 | 2 | 61 | 115 |
| 4 | 3 | 63 | 115 |
| 5 | 2 | 60 | 114 |

In every row the bound with one or two maximal columns in $\mathcal Q$ is below $N$. Thus there must be a maximal $x$ with pure omission. Otherwise at most three maximal exterior columns exist and at most two remain in $\mathcal Q$. We may use any maximal $x$ with pure omission. Its adjusted weight $v$ is a maximum.

### One or two exceptions

No impure row can occur in $\mathcal Q$. A row of actual weight at most three would raise $N$ by at least three and exceed capacity. For an impure row of weight four, raise $N$ by two and deduct $69-2\cdot19$ from the score budget in the cap. For weight at least five, keep $N$ unchanged and deduct $69-19$. If the row occurs at the column under test, its score covers its adjustment with this much left over. Otherwise its entire score is unavailable. The row cannot be a shared witness since it avoids $x$. All these improved bounds contradict capacity. Thus adjusted weights increase weakly under inclusion.

Write $u,j,h$ for the number of distinct nonzero columns, the number of maximal columns and the number of singleton signatures in $\mathcal Q$. The tuples left by the capacity test are as follows, with entries given as $(v,u,j,h)$.

* For cap 60 they are $(24,3,3,3)$, $(8,5,5,3)$, $(9,5,5,3)$ and $(6,6,6,3)$.
* For cap 61 they are $(24,3,3,3)$, $(25,3,3,3)$, $(8,4,4,4)$, $(v,5,5,3)$ with $7\le v\le10$, and $(v,6,6,3)$ with $6\le v\le7$.

In each tuple all columns are maximal. All coatoms and the top occur. For six columns the three singletons generate seven rows. Each singleton point occurs in ten rows counting the top and coatoms. There is no further row meeting it because $11\cdot6>61$. At most four further rows avoid these points since the other three singletons are absent, so at most eighteen rows occur. With five columns the corresponding degree in rows is nine. When $v\ge8$, a further row meeting one of the three points would require $v+9\cdot6>61$. Only the complementary pair can be added, giving at most fourteen rows. The excess above weight six is at most $3(61-54)$ on the rows meeting a singleton point and at most four elsewhere. Thus $M\le109$. When $v=7$, at most three extra rows meeting the points are possible, so there are at most seventeen rows.

If $v=6$ even eighteen rows weigh at most 108. In all the $v=7$ cases we have $C=61$ and remaining score at most 94. Each weight seven costs at least 31, giving $M\le18\cdot6+3=111$. For four columns the whole nonempty cube occurs and $v=8$. Each weight seven or eight costs at least 12, giving $M\le15\cdot6+2\lfloor94/12\rfloor=104$. Three columns are handled below.

### Three exceptions

Every nonbase fibre other than an exception is pure and has score at most 22. The local enumeration gives $a\le24$ and, writing $i$ for the count of the common point,
$$
2a-3i\le2D(H)+25\mathbf 1_{a\ge23}.
$$
The base contributes a nonpositive value of $2a-3i$ for $w\le4$ and each exception contributes $-1$. The total is at least $2\cdot237-3\cdot118=120>2\cdot22+3\cdot25$. Hence at least four exterior rows weigh at least 23.

If one such row avoids a maximal $x$ with pure omission, then $v=23$ or 24. The only remaining tuple at cap 63 has $u=j=h=3$. Its capacity is below $115+5$, so $\mathcal Q$ contains no exception. All its rows are pure.

In every remaining three-column case we now have a full nonempty three-cube with weights nondecreasing under inclusion. Joining a singleton pairs the rows missing its point with distinct rows containing it of at least their weight, leaving that singleton unused. Thus each singleton weighs at most $2C-M$. The degree sum is twice the total less the singleton sum plus $v$. Even with $C\le63$, $v\ge23$ and $M\ge114$ this gives
$$
228\le2M\le3\cdot63+3(126-114)-23<228.
$$

Consequently all four heavy rows contain every maximal point with pure omission. Fix one such point $x$. For another such point $y$ the four shared heavy rows give surplus at least $4\cdot17$ in place of the cube surplus, so the degree cap falls to $118-54+15-68+\lfloor22/19\rfloor=12$. If the omission of $y$ is impure, it is one of the exceptions and misses $y$, so the original cube bound needs only two shortfalls and gives 58. Domination now gives cap 58 everywhere, of capacity below 114. This proves disjointness.

## Rank cases and replay

The certificates use the earlier rank-product splits. A center with five leaves is excluded by the earlier bound $5(2^5-1)+15-5>118$. One branch handles all orders having at least three leaves at some center. In the remaining orders we check zero through five disjoint triples. For zero we separate antichain and comparable orders. For one and two we separate antichains, one leaf and at least two leaves. For three through five all small-star orders are treated together. The argument uses the upstream all-size isolation of triple points at stability. Every split has three children covering all integral values of the specified weighted rank count.

The archive uses Python 3.10 or newer and GNU C++17 on Linux. The verification does not require MOSEK, which was used for discovery. From the extracted root run

```sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB check.py -j 5
```

The replay checked 12 roots, 40 subdivisions and 92 leaves. The smallest positive numerator was $897051108978133376432208551522800000000000000000$ with denominator $10^{48}$. The local calculation checked 808,154 labelled fibres. All recorded tests passed under the stated inputs. This computer-assisted draft was developed with AI assistance. The hand arguments, the translation into constraints and the earlier results require independent mathematical review.
