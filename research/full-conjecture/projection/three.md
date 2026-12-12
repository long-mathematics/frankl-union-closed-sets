# Three half-frequency points and a missing singleton trace

Research draft for independent review · 12 December 2026 · [Trace completion](completion.md) · [Exact checks](three_checks.txt)

The [pair-product refinement](pair-products.md) bounds the counts of pair rows not obtainable from singleton traces. It also gives a completion allowance based on the marks available at just one maximal defective base.

Let $G$ be a finite union-closed family containing the empty member. Suppose that three points $a,b,c$ have distinct incidence columns of degree $h=|G|/2$, and every exterior point has degree at most $h-4$. Assume the union includes an exterior point. We write $abc$ for the set of the three marks, and likewise for its subsets. Descriptions of traces refer to these three points alone.

**Theorem.** If some singleton trace is missing, there exists a strict counterexample on the same or a smaller ground with **fewer** members than $G$. No hypothesis on the generators is needed.

Thus for $|G|\le160$ all three singleton traces must occur, using the [finite lower bound](../../finite161/README.md). The theorem itself does not depend on that bound. The exterior degree gap is used to pay for at most seven changes of membership. Neither this argument nor the one in Section 3 preserves a prescribed height cap.

## 1. A descent by one member

Suppose no row has trace $a$. Let $p$ and $q$ count the rows of trace $ab$ and $ac$. These are just the rows with $a$ but without $c$, and with $a$ but without $b$, respectively. Both counts are positive by distinctness and equal degrees.

First suppose $p,q\ge2$. Let $M$ be the whole ground except for $b,c$. Thus $M$ has trace $a$ and is missing. Put
$$
          e_i={\bf1}_{M\cup\{i\}\notin G},\qquad i\in\{b,c\}.
$$
Complete the four rows $M,M\cup\{b\},M\cup\{c\},M\cup\{b,c\}$, of which the last already belongs to $G$. This is closed under unions with all rows.

On each side $i=b,c$, remove the first $1+e_i$ **old** rows with trace $ai$, in increasing size order with any tie breaking. These rows exist. If $e_i=0$, just one is removed and the old largest row $M\cup\{i\}$ remains since there were at least two choices. If $e_i=1$, the largest row is new. No completed row is removed.

Closure survives. A union using a completed row stays among the four. A representation of a removed row as a union of proper old subsets needs a subset with $a$. That subset has trace $ai$ since trace $a$ was absent. It was removed earlier on the same side.

We have added $1+e_b+e_c$ rows and removed $2+e_b+e_c$ rows. All contain $a$. Each of $b,c$ has lost exactly one occurrence net as well. Thus the three new degrees are $h-1$ in size $2h-1$. Each exterior degree has increased by at most three, so the result is a strict counterexample. This part uses only the degree **upper bounds** once the two side counts are known.

## 2. A descent by three members

Suppose now $p=1$, interchanging $b,c$ if needed. Let $P$ be the unique row containing $a$ without $c$, and $Q$ the unique row containing $c$ without $a$. The latter is unique by equal degrees. Both are generators since a union representing either needs a summand of that same exclusive type.

Both contain $b$. This is given for $P$. If $Q$ lacked $b$, every row avoiding $a$ would lack $b$ as well, since adjoining it to $Q$ must give $Q$. This contradicts distinctness of the equal-sized columns of $b$ and $a$.

Delete $P,Q$. The columns of $a,c$ now coincide and have degree $h-1$, whereas $b$ has degree $h-2$. Delete a minimal remaining row containing $a$. It exists since $h\ge5$ by the exterior assumption and is a generator in the remaining family. This gives size $2h-3$ with maximum degree at most $h-2$. Closure survives and the union remains nonempty.

## 3. When all singleton traces occur

Here is a further necessary condition, using a slightly larger size allowance. Write $T=abc$ and let $B$ range over the exterior projections. Say that $B$ admits all three singletons if for each $i\in T$ there is a row with trace $i$ whose exterior part lies inside $B$. The witnesses need not have base $B$ itself.

**Claim.** If any such $B$ lacks a trace, there is a strict counterexample of size at most $|G|+7$.

Every trace family at a base admitting the three witnesses is upward closed, by adjoining the witnesses. This property of admitting the witnesses persists at larger bases. Choose an inclusion-maximal such $B$ with a missing trace. Completing the cube there preserves closure because all strictly larger bases are full. The same [count of missing traces](completion.md#2-the-induction-and-its-cost) now works locally, even if other bases do not have upward-closed trace families.

Specifically, if $j$ marks stay at half then $j\le2$, at most $8-2^j$ rows were added and every point except those $j$ marks has deficit (family size minus twice its degree) at least $2^j$. If $j>0$, apply the trace completion theorem to just those marks. It has no generator restriction for $j\le2$ and costs at most $2^j-1$ further rows. This proves the claim.

In particular, in the absence of a strict counterexample of size at most $|G|+7$, for **every** choice of singleton witnesses, the union of their exterior parts must occur with empty trace. Indeed the union is an occupied base admitting the witnesses. This applies throughout $|G|\le152$ by the earlier finite theorem.

## 4. Restrictions in a projection

Consider a projection $G$ of an unrestricted counterexample minimized first by size and then ground size. If it meets the initial degree and distinctness hypotheses, it has every singleton trace by Sections 1 and 2. If it lost at least seven rows then Section 3 applies too, since a failure of size at most $|G|+7$ would either be smaller or have fewer points.

Two additional deletions are useful in this setting. A generator containing all three marks could be deleted, giving a smaller strict counterexample. If the three pair traces all occur on generators, delete one of each. Each mark then loses two occurrences in three deletions and the exterior points have sufficient slack. Finally if no pair trace occurs on a generator and no generator contains all three, the [separated-generator theorem](completion.md) already gives a strict counterexample of size at most $|G|+7$.

Consequently when at least seven rows were lost, **one or two** of the three pair traces must occur on generators. Every singleton trace occurs on a generator as well, by taking a minimal row of that trace. All three singleton witnesses together force a full cube over their exterior union. These are necessary conditions. The two remaining patterns of pair traces are unresolved.

## Verification

Run `python3 -IB check_three.py | diff -u three_checks.txt -` in this directory. The [replay](three_checks.txt) covers the local descents on all four-point families where the stated trace and side-count tests apply, including the two exclusive rows in Section 2. It also exercises larger examples for all three sizes of top completion and checks the 18 proper nonempty up-sets of a three-dimensional cube. The small tests verify the changes in deficits and closure independently of the exterior gap. They are not an enumeration at the general sizes of the theorem. The draft and checker were prepared with AI assistance for independent review.
