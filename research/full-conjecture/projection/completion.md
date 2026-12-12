# Completing traces at points of frequency at most one half

Research draft for independent review · 12 December 2026 · [Coordinate deletion](README.md) · [Five-edge structure](five-edges.md) · [Exact checks](completion_checks.txt)

**Update.** The [three-point argument](three.md) handles a missing singleton trace without restricting the generators and gives a local version of the completion test when all three singleton traces occur.

The [pair-product refinement](pair-products.md) bounds the counts of pair rows not obtainable from singleton traces. It also gives a completion allowance based on the marks available at just one maximal defective base.

**Main consequence.** In a counterexample minimized first by size and then by ground size, after normalization, a direction with just five complete edges forces a complementary pair closure of rank **at least five**. The [earlier argument](five-edges.md) forced rank four. The improvement concerns a minimum among **all** counterexamples. For a minimum restricted to height seven we instead obtain a chain condition in Section 5.

The proof uses the following statement about arbitrary families. Write $d_i$ for a point's degree. A generator means a nonempty member that is not a union of two proper members.

**Trace completion theorem.** Let $G$ be a finite union-closed family containing the empty member. Mark a set $T$ of $k\ge1$ points in its union and assume there is at least one exterior point. Suppose that
$$
  2d_i\le |G|\quad(i\in T),\qquad
  2d_i\le |G|-2^k\quad(i\notin T).
$$
If each generator meets $T$ in at most one point, there is a strict counterexample on a subset of the ground with at most $|G|+2^k-1$ members. For $k=2$ the same conclusion holds **without any condition on the generators**.

For instance, a union-closed family with an even number of members at most 156, containing the empty member and with at least three points in its union, cannot have exactly two points at half and every other point at least two below half in degree. Otherwise there would be a strict counterexample with at most 159 members, excluded by the [161-set result](../../finite161/README.md). That numerical corollary uses the earlier computational theorem. The trace completion theorem itself needs no finite exclusion.

## 1. Available traces

For an exterior base $B=X\setminus T$ occurring in $G$, write
$$
 L_B=\{A\subseteq T:B\cup A\in G\},\qquad U_B=\bigcup L_B .
$$
A base is defective if $L_B\ne 2^{U_B}$. For $B\subseteq C$ we have $U_B\subseteq U_C$ by taking a union with any row at $C$.

Assume the generator condition. Each $L_B$ is upward closed on $U_B$. Indeed every row is a union of generators by induction, allowing the empty union. For each $i\in U_B$ some generator contained in a row at $B$ has trace exactly $\{i\}$. Joining this generator to any row at $B$ adds just $i$.

Take any inclusion-maximal defective base $B$. Add all its missing traces, that is, add
$$
                    \{B\cup A:A\in\mathcal D\},\qquad
                    \mathcal D=2^{U_B}\setminus L_B.
$$
Closure is preserved. Any union using an added row either stays at $B$ or has a strictly larger base where all available traces already occur. Availability is unchanged. Equivalently we adjoin the single generator $B$ and close under unions, since all subsets of $U_B$ can then be supplied by the old generators. This preserves the generator condition, even when the marked set is reduced later.

## 2. The induction and its cost

For a point $i$ use the deficit $|G|-2d_i$. A strict counterexample needs every deficit positive. The nonempty family $\mathcal D$ is closed under taking subsets, so adding these rows cannot decrease any marked deficit. Write $T'$ for the marks whose deficit is unchanged and $j=|T'|$.

In fact $T'\subseteq U_B$, and toggling any point in $T'$ preserves $\mathcal D$. For a point in $U_B$, deletion of that point injects the sets of $\mathcal D$ containing it into those omitting it. Equality means exactly that every toggle is present. Thus $\mathcal D$ is a product with a full $j$-cube. It is a proper subset of $2^T$, so $j<k$, and
$$
           |\mathcal D|\le2^k-2^j.
$$
Every mark outside $T'$ gains a positive multiple of $2^j$ in deficit, including the marks outside $U_B$. Every old exterior point retains deficit at least $2^k-|\mathcal D|\ge2^j$.

If $j=0$ we have strict failure. Otherwise repeat with $T'$ as the marks. The remaining allowance is $2^j-1$, giving at most $2^k-1$ added rows in total.

If no defective base remains, each marked point occurs in exactly half the rows at each base where it is available, and in none elsewhere. Hence a mark still at half is available at every base. All such marks form a direct cube factor. Erase them and identify repeats. This divides the size and every surviving degree by the same power of two. All surviving points are now strictly below half, and at least one original exterior point remains.

For two marks, if the generator condition fails, delete a generator containing both. This preserves closure and raises both marked deficits by one. Every exterior deficit remains positive. There is a surviving nonempty member since the original assumptions with an exterior point of positive degree imply $|G|\ge6$. This proves the theorem.

## 3. Exact cost in height

The theorem bounds size. A completion can increase height. The following formula identifies the chains to check. Assume $G$ has no singleton members, as in the five-edge application. Then the empty base has just the empty trace, and a defective $B$ is nonempty.

Let $s$ count the maximum number of strict steps from $B$ upward in the **projected** family of bases. For each $A\in\mathcal D$ let $l_A$ be the nonempty height of the old members contained in $B\cup A$, taking zero if there are none. After this one completion the new nonempty height is
$$
          \max\left(h(G),\ \max_{A\in\mathcal D}(l_A+1+s+k-|A|)\right). \tag{1}
$$
Any chain using new rows has a first such row $B\cup A$. Its earlier nonempty rows contribute at most $l_A$ and later steps must increase the base or add a mark. To attain the bound, take a longest lower chain, append $B\cup A$, follow a longest strict base chain keeping trace $A$, then add the remaining marks individually at the top. All these traces exist by maximality and monotonicity of availability. In the old family one can instead append $B\cup U_B$, so the increase is at most $|U_B|$.

It matters that $l_A$ may use old rows containing a mark. For instance, abbreviate sets by strings of digits and mark $1,3$ in the family
$$
                  \varnothing,\ 1,\ 23,\ 123,\ 14,\ 1234 .
$$
At base $24$ the only trace is $13$. Completing it makes the chain $1,14,124,1234$ of length four possible. The unmarked rows alone would only give one nonempty level after completion. This example illustrates the chain count, with no frequency hypothesis.

## 4. Application to five complete edges

Use the [normalization and projection notation](five-edges.md#assumptions-and-notation) for a smallest unrestricted failure $\mathcal F$, minimizing size first and then ground size. It contains the empty member, has size $m=2D+1$, and every degree is at most $D$. A complete edge in direction $i$ is a pair of rows differing just at $i$.

Suppose there are exactly five such edges. Let $G$ be the projection erasing $i$ and identifying repeats. Its size is $2(D-2)$. For a point $x\ne i$, write $j_x$ for its occurrences among the five lower endpoints and $\delta_x=D-d_x(\mathcal F)$. Then
$$
             d_x(G)=D-(\delta_x+j_x).
$$
In particular there cannot be just two points with $\delta_x+j_x=2$ and all other points with $\delta_x+j_x\ge4$. That would give a strict counterexample with at most $m-5+3=m-2$ members by the two-mark theorem.

For clarity, suppose all pair closures on the complementary side have rank at most four. These closures are taken after discarding the original empty member and complementing on the reduced ground, with rank counting strict steps from the empty bottom. The [five-edge order and rank argument](five-edges.md#3-pair-ranks-and-height) gives the following five bases, marking the two half-frequency points $y,z$ in $G$:
$$
       L,\quad N,\quad N\cup\{y\},\quad N\cup\{z\},\quad N\cup\{y,z\},
       \qquad L\subsetneq N,\qquad N\cup\{y,z\}=U\setminus\{i\}.
$$
Here $U$ is the original ground. Every exterior point of the projection occurs in at least four bases. This is exactly the forbidden case. Consequently a five-edge direction forces some pair closure of rank at least five. Equivalently, under the rank-four bound every direction of an unrestricted minimum has at least six edges by the [directional edge lower bound](../../../entropy/finite/rank-entropy/rank.tex).

The same test applies more generally after any projection of a normalized unrestricted minimum losing $r$ rows. If its degrees satisfy the theorem's hypotheses with $k$ marks, then $r\ge2^k-1$ is impossible. In the equality case the constructed family has at most the original size on fewer points. Here the original ground is reduced and at least one original point is erased.

## 5. If minimality is restricted to height seven

A minimum taken only among failures of nonempty height at most seven also satisfies the five-base description above, by the [preliminary rank bound](../../height/frankl-height-seven.tex). A projection preserves the height cap by taking cumulative unions of representatives. But the new rows in Section 1 need not preserve it.

In this case the two half-frequency marks $y,z$ cannot occur together in a generator of $G$, since the deletion in Section 2 does preserve the height cap. There are no singleton members in $G$ because $\mathcal F$ has no singleton or pair. There is a defective base, since otherwise both half-frequency marks would be available at the empty base.

For **every** maximal defective base $B$, the chain parameters above must satisfy
$$
                 l_A+s+2-|A|\ge7\quad
                     \text{for some }A\in\mathcal D . \tag{2}
$$
Indeed after one completion at most one mark can still be at half. If one remains, delete a minimal row containing it, which is a generator. Every other deficit is at least two before this deletion by Section 2. The top or another nonempty row survives. Thus if the single completion kept the height at most seven, we would have a smaller strict counterexample within the cap. Formula (1) now gives (2). The resulting unrestricted counterexample in this construction always has height at most nine.

In particular, if **any** maximal defective base fails the chain test, the five-edge direction is ruled out within the height cap too. We have not shown that (2) must fail.

## Checks and scope

Run `python3 -IB check_completion.py | diff -u completion_checks.txt -` here. The [checks](completion_checks.txt) test all 2,479 nontrivial union-closed families containing the empty member on a labelled four-point ground. They cover every permissible mark choice and every maximal defective base in the recursion, and test the joint-generator deletion separately. The larger seeded tests sample generator systems with up to six marks. They test the local identities without assuming the family satisfies the degree bounds.

The theorem gives a way to turn certain weak inequalities into strict ones. It does not exclude a general family with no majority, prove Frankl at height seven or establish the unrestricted conjecture. The draft and software were prepared with AI assistance for independent review.
