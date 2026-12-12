# How many rows of a pair trace are products?

Research draft for independent review · 12 December 2026 · [Three half-frequency points](three.md) · [Completion](completion.md) · [Exact checks](products_checks.txt)

**Update.** The [trace ideal argument](ideals.md) excludes both remaining cases at exterior degree gap six and gives two local tests at gaps four and five.

Consider the [three-point projection problem](three.md#4-restrictions-in-a-projection). Let $G$ be the projection of a normalized counterexample minimized first by size, then by the number of points. Suppose the projection loses at least seven rows and there are three distinct half-frequency columns $T=\{a,b,c\}$. Assume an exterior point exists and all exterior degrees are at least four below $|G|/2$.

For each pair $ij$ of marks, count the rows of trace exactly $ij$ that **cannot** be written as a union of one row of trace $i$ and one of trace $j$. Denote the count by $p_{ij}$. A product and both of its inputs are taken on the original ground of $G$.

**Theorem.** After relabelling, the only possibilities are
$$
         (p_{ab},p_{ac},p_{bc})=(p,0,0)\quad(p\ge1)
         \qquad\text{or}\qquad
         (1,q,0)\quad(q\ge2).
$$
Thus when two pair traces occur among the generators, one of them has **exactly one exceptional row** and the other has at least two. In particular the first has a unique generator of that trace, and every other row of its trace is a product. The second may have just one generator despite its additional exceptional rows.

The [earlier result](three.md) allowed any two positive counts. We prove the refinement by two different deletions and a local version of the completion allowance. It concerns unrestricted minimality.

## 1. Independent choices of deletion prefixes

This step works for any number of marks. For each pair list its exceptional rows in increasing size order with any tie breaking. Delete any initial segment of each list simultaneously.

The remaining family is union-closed. Suppose a removed row of trace $ij$ were a union of two proper surviving rows. If an input has trace $ij$, it is a product since smaller exceptional rows of that trace have all gone. The other row can be absorbed into a product representation. If its trace is empty or a singleton, join it to the appropriate factor. If it too has trace $ij$, combine the two product representations factor by factor. If neither input has trace $ij$, the two inputs already give the product. Each case contradicts exceptionality.

The first row of a nonempty list is a generator by this same argument with an empty deletion prefix. Conversely a generator of pair trace cannot be a product. The lists therefore count more than just which pair traces occur on generators.

## 2. A local version of the completion allowance

Under the generator hypothesis of the [trace completion theorem](completion.md), mark $k$ points of degree at most half. Suppose we can choose a maximal defective base at which just $l$ of the $k$ marks are available. It suffices to assume deficit at least $2^l$ on the exterior points, where deficit means size minus twice degree. We obtain a strict counterexample after adding at most $2^l-1$ rows. As before there must be an exterior point.

Indeed the missing traces are a proper down-set in an **$l$-cube**. If $j$ marks have unchanged deficits in the first step, all $j$ are among those $l$, and the missing family factors as a product with a $j$-cube. At most $2^l-2^j$ rows are added. Each changed mark gains at least $2^j$ in deficit, and each exterior point retains at least this much. Apply the original argument with the $j$ unchanged marks, or stop if $j=0$. If no defective base exists, the direct cube removal from the original proof works with any positive exterior deficits.

## 3. Two positive counts

The earlier proof gives at least one and at most two positive counts. Also any exterior base admitting all three singleton witnesses has a full cube of traces. Specifically, if for each mark there is a row of that singleton trace whose exterior lies in the base, all eight traces occur at the base.

Suppose $p_{ab},p_{ac}>0$ and $p_{bc}=0$.

**Both at least two.** Remove two exceptional rows on each side by Section 1. The deficit at $a$ is now four. Those at $b,c$ remain zero, and every other deficit is at least four. Apply the two-mark completion theorem to $b,c$, which has no generator hypothesis. The strict counterexample has size at most $|G|-4+3=|G|-1$.

**Both equal to one.** Remove the two exceptional rows. The deficit at $a$ is now two, those at $b,c$ are zero and every exterior deficit is at least six. If a generator has trace $abc$, delete it. All marked deficits then become positive, giving the contradiction.

Otherwise every generator meets $T$ at most once, since each remaining pair row still has its two singleton factors. At every base where all three marks are available, the generator condition now gives all three singleton witnesses. Thus the **original** family $G$ has a full cube at the base. Both deleted rows lie outside all such full cubes, since any pair row there is a product of the singleton rows at that same base. The cube is still full.

It follows that at most two marks are available at any defective base. Section 2 with all three marks now needs only four units of exterior deficit and at most three additions. The strict failure has size at most $|G|-2+3=|G|+1$.

Both outcomes violate minimality. This proves the theorem.

## 4. Which products must survive a deletion?

Fix $q=p_{ac}>0$. For $1\le s\le\min(q,2)$, delete the first $s$ exceptional $ac$ rows and the first $s$ singleton-trace $b$ rows, assuming that many exist. Here “first” means increasing size with arbitrary tie breaking. Each list can also use any linear extension of inclusion.

The remaining family is union-closed. The pair argument is unaffected because a row of trace $ac$ cannot use a $b$ row. Any representation of a removed $b$ row by proper subsets would need an earlier $b$ row. All three marked degrees are again half, and each exterior deficit is at least $8-2s\ge4$.

In this remaining family the following hold.

1. There is no generator of trace $abc$. Such a row could be deleted to obtain strict failure.
2. At most two pair traces have exceptional rows. Otherwise delete a generator of each pair trace, lowering every marked degree by two in three deletions.
3. At least one pair trace still has exceptional rows. Otherwise all generators are separated. Any base admitting all marks in the new family would have singleton witnesses there, hence an original full cube. No removed pair row could have been in that cube. A removed $b$ row over the base would also have required deleting every $b$ witness contained in it. Thus the cube would still be full. Section 2 applies with $l\le2$, since an exterior deficit of four suffices. We obtain strict failure with at most $|G|-2s+3$ members.

Each contradiction is within the size allowance of the original projection. These tests concern the residual family even if two marked columns become equal.

For example, take $p_{ab}=1,\ p_{ac}=q\ge2,\ p_{bc}=0$. If $s<q$ both $ab$ and $ac$ still have exceptions. The old $ab$ exception remains and it cannot acquire a product representation by deletion. Hence **every $bc$ product must still be a product** after removing any such initial segment of $b$ rows. In particular no $bc$ row can rely on one specified minimal $b$ row in all its product representations.

In contrast, if $ac$ is the only trace with exceptions and $q=1$, removing any minimal $b$ row must destroy some $ab$ or $bc$ product representation in the strong sense that **no alternative representation survives** for that row. This follows from item 3, since no $ac$ exception remains and its deletion has no effect on singleton factors.

## Checks and scope

Run `python3 -IB check_products.py | diff -u products_checks.txt -` here. The [replay](products_checks.txt) covers 42,796 nonempty simultaneous prefix choices in four-point systems, tests larger seeded systems and exercises two examples in which deleting the only exceptional rows leaves the upper cube intact. It also tests 9,480 balanced deletions on four points. It checks local identities without requiring the examples to satisfy the frequency conditions. The earlier [three-point](check_three.py) and [completion](check_completion.py) checks apply to the other steps. These are supplemental tests. The draft and code were prepared with AI assistance and need independent review.

The case of one positive count and the unequal two-list case in the theorem remain open. With one exceptional row on one side and many on the other, deleting one from each still leaves a pair generator, while deleting two from each is unavailable.
