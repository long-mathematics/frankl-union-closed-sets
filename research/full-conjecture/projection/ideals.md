# Three marked points without a generator restriction

Research draft for independent review · 12 December 2026 · [Earlier completion theorem](completion.md) · [Pair products](pair-products.md) · [Checks](ideals_checks.txt)

**Theorem.** Let $G$ be a finite union-closed family containing the empty set. Mark three points $T=\{a,b,c\}$ of its union, leaving at least one exterior point. Write $m=|G|$ and $d_i$ for degrees. If
$$
  2d_i\le m\quad(i\in T),\qquad 2d_x\le m-12\quad(x\notin T),
$$
there is a strict counterexample on a subset of the ground with at most **$m+7$ members**. There is no assumption on which marks can occur together on a generator.

In particular, in a family with $m\le153$ under the other hypotheses, at least one mark is strictly above half. This uses the [161-member lower bound](../../finite161/README.md) only for the corollary. In a projection of a minimum losing at least seven rows, three points at half now force a fourth point within five degrees of half whenever all points are at or below half and there is an exterior point. Section 4 sharpens the restriction at gaps four and five.

We use **deficit** $m-2d_i$. The [one- and two-point theorem](completion.md) needs no restriction on generators. If $j=1$ or $2$ specified points have nonnegative deficits and all others have deficits at least $2^j$, it gives a strict counterexample using at most $2^j-1$ extra members, provided there is another point. Below we use it after a first change of the family. Should a specified point disappear, simply drop it from the list. A positive original exterior degree and the stated gap imply $m\ge14$. Each initial operation below removes at most four rows, so there is still a nonempty union. When applying a second step, there is also a point outside its list, since at least ten distinct rows remain.

## 1. Traces obtainable below a base

For each occurring exterior part $B=X\setminus T$, distinguish two families of traces,
$$
 L_B=\{Y\cap T:Y\in G,\ Y\setminus T=B\},\qquad
 K_B=\{Y\cap T:Y\in G,\ Y\setminus T\subseteq B\}.
$$
The family $K_B$ is union-closed and contains $\varnothing$. Joining rows gives $L_B\vee K_B\subseteq L_B$, where $\vee$ takes all pairwise unions. Thus $L_B$ is upward closed **within $K_B$**. In particular $L_B=K_B$ exactly when the bare row $B$ is present. The largest trace in $K_B$ always belongs to $L_B$.

Suppose some bare row is missing. Choose any inclusion-maximal such base $B$ and write $\mathcal D=K_B\setminus L_B$. This is a down-set within $K_B$ containing the empty trace and excluding $abc$. We abbreviate subsets by strings of marks and use $0$ for the empty trace.

**Addition.** Add $B\cup A$ for all $A\in\mathcal D$. This preserves closure. A union involving a new row stays at $B$ or goes to a strictly larger base $C$, where $L_C=K_C$. Indeed each new trace had an old witness on a subset of $B$, so its union with the other trace lies in $K_C$. The base $C$ itself occurs by joining old rows at the two bases.

**Deletion.** If $ij\in\mathcal D$ and at least one of $i,j$ is missing from $\mathcal D$ as a singleton, a generator of trace $ij$ has exterior part **strictly inside** $B$. To see this, the missing singleton cannot belong to $K_B$ by downward closure. Express a witness for $ij$ as a union of generators, meaning nonempty rows not expressible as unions of two proper members. Some generator must supply the missing singleton's point and hence have trace $ij$. Its exterior is proper since $ij\notin L_B$. It remains a generator after the addition, as no added row can be contained in it. We may remove one such generator for each specified pair, independently. Removing any collection of generators preserves closure.

This uses an actual generator for each deletion, even when several witnesses are available. It also works before any addition.

## 2. All local cases

The following table treats every possible $\mathcal D$ up to permutation. Group first by the singleton traces present, then choose a subset of the three pairs modulo permutations preserving those singletons. This gives $4+6+6+4=20$ cases.

Add all of $\mathcal D$ and then remove one generator of each listed trace. In the two rows marked “skip”, omit the addition and delete one generator of each pair. Every deletion meets the test in Section 1.

The third column gives the increment $v$ of the deficits of $(a,b,c)$. Each added trace contributes $+1$ off the trace and $-1$ on it. A deleted trace contributes the opposite. Let $j$ be the number of zero entries of $v$. All its other entries are at least $2^j$. The last two columns give the total number of changes charged to an exterior deficit and the net size increase, **including** the allowance $2^j-1$ for the final step.

| Missing traces $\mathcal D$ | Remove | $v$ | Cost | Growth |
|---|---|---|---:|---:|
| $0$ | — | $(1,1,1)$ | 1 | 1 |
| $0,ab$ | $ab$ | $(1,1,1)$ | 3 | 1 |
| $0,ab,ac$ | $ab,ac$ | $(1,1,1)$ | 5 | 1 |
| $0,ab,ac,bc$ | all pairs, skip | $(1,1,1)$ | 3 | $-3$ |
| $0,a$ | — | $(0,2,2)$ | 3 | 3 |
| $0,a,ab$ | $ab$ | $(0,2,2)$ | 5 | 3 |
| $0,a,bc$ | — | $(1,1,1)$ | 3 | 3 |
| $0,a,ab,ac$ | $ab,ac$ | $(0,2,2)$ | 7 | 3 |
| $0,a,ab,bc$ | $ab$ | $(1,1,1)$ | 5 | 3 |
| $0,a,ab,ac,bc$ | all pairs, skip | $(1,1,1)$ | 3 | $-3$ |
| $0,a,b$ | — | $(1,1,3)$ | 3 | 3 |
| $0,a,b,ab$ | — | $(0,0,4)$ | 7 | 7 |
| $0,a,b,ac$ | — | $(0,2,2)$ | 5 | 5 |
| $0,a,b,ab,ac$ | $ac$ | $(0,0,4)$ | 9 | 7 |
| $0,a,b,ac,bc$ | — | $(1,1,1)$ | 5 | 5 |
| $0,a,b,ab,ac,bc$ | $ac,bc$ | $(0,0,4)$ | 11 | 7 |
| $0,a,b,c$ | — | $(2,2,2)$ | 4 | 4 |
| $0,a,b,c,ab$ | — | $(1,1,3)$ | 5 | 5 |
| $0,a,b,c,ab,ac$ | — | $(0,2,2)$ | 7 | 7 |
| $0,a,b,c,ab,ac,bc$ | — | $(1,1,1)$ | 7 | 7 |

For example, in the cost-eleven case the additions give increment $(0,0,2)$. The two deletions give a further $(0,0,2)$. Now $a,b$ have nonnegative deficits, $c$ has at least four and each exterior deficit is at least $12-6-2=4$. Apply the two-point theorem. The final size is at most $m+6-2+3=m+7$.

In general, since the cost is at most eleven, the first step leaves every exterior deficit at least $2^j$. Apply the earlier theorem to the $j$ zero-increment marks, or stop if $j=0$. The growth is at most seven in every row.


## 3. When every bare row is present

Here even an exterior deficit of eight suffices. A generator containing all three marks can be removed at once. If all three pair traces have generators, delete one of each. Either operation makes all deficits positive. So assume neither is possible.

A mark $b$ occurring on generators only as a singleton can be removed from any row that contains it. Indeed the bare row is present and adjoining the generators supplying the other marks restores every other mark without $b$. Thus if $b$ is at half, it is a direct cube factor. Erasing it and collapsing duplicates halves the size and every remaining degree. This reasoning applies after deletions as well, provided the bare rows are retained.

If there are no pair generators, remove all half-frequency marks as cube factors. At least one exterior point remains. With just one pair trace $ac$ on generators, either $b$ is at half and we strip its factor and use the two-point theorem on $a,c$, or $b$ has positive deficit. In the latter case delete one $ac$ generator if either $a$ or $c$ is at half. The size before deletion is then even and the deficit at $b$ is at least two. If all deficits were positive we were already done.

Suppose the two pair traces on generators are $ab,ac$. Use the [pair-product deletion lemma](pair-products.md#1-independent-choices-of-deletion-prefixes). In each trace list the rows not obtainable as the union of two singleton-trace rows, ordering by increasing size. Both lists are nonempty. If both have length at least two, delete two on each side. The deficits at $b,c$ are unchanged, the deficit at $a$ increases by four and the exterior deficits stay at least four. Apply the two-point theorem.

Otherwise assume the $ab$ list has length one. Remove the first row of each list. The deficits at $b,c$ stay unchanged, the one at $a$ increases by two and the exterior deficits stay at least six. All bare rows survive. No generator can now have trace $ab$ or $bc$, since all rows of those traces retain their singleton factors. If a generator has trace $abc$, delete it to finish. Otherwise $b$ occurs only as a singleton on generators.

If $b$ is at half, strip its cube factor. In either case only $c$ can still be at half. If it is, every other remaining deficit is positive and even, so apply the one-point theorem. For the weaker gap used here, the initial family has at least ten members. After four deletions at least six rows remain, enough for a point outside any list of two. After two deletions and stripping one factor at least four rows remain, enough for a point outside any list of one. This completes the proof.

## 4. Two local tests with smaller gaps

Suppose now that all three marks are at half, all exterior deficits $f_x=m-2d_x$ are at least eight, and there is no strict counterexample on a subset of the ground with at most $m+7$ members. By Section 3 some bare row is missing. At **every** inclusion-maximal base $B$ missing its bare row, only the two cases of cost greater than seven survive. After relabelling, the following additional conditions hold.

* **Cost nine.** $\mathcal D=\{0,a,b,ab,ac\}$. For every choice of an $ac$ generator below $B$ there must be a point in $B$ of deficit eight outside that generator.
* **Cost eleven.** $\mathcal D=\{0,a,b,ab,ac,bc\}$. For every choice of an $ac$ and a $bc$ generator below $B$, some $x\in B$ satisfies
  $$
       f_x+2\,\#\{\text{chosen generators containing }x\}\le10 .
  $$
  In particular, if all exterior deficits are at least ten, some point of deficit ten in $B$ lies outside both generators.

Indeed if $t$ rows are added and $r$ generators removed, the deficit at $x\in B$ becomes $f_x-t-r+2h_x$ with $h_x$ the number of removed generators containing it. Points outside $B$ cannot lose deficit, since all removed rows have exterior inside $B$. Unless one of the stated obstructions occurs, all exterior deficits are at least four after the first step, so the two-point theorem finishes. Evenness gives the displayed thresholds.

In both cases $c$ has no singleton witness below $B$, since $ac\in\mathcal D$ but $c\notin\mathcal D$. At cost eleven $L_B$ consists solely of $abc$. At cost nine $L_B$ is either $\{abc\}$ or $\{bc,abc\}$. These tests apply alongside the [pair-product restrictions](pair-products.md).

In a projection erasing at least one point from a counterexample minimized first by size, then by ground size, the nonexistence assumption here holds if the projection loses at least seven members. A failure of size at most the original size on fewer points contradicts that minimality. The argument is for unrestricted height. Neither the local additions nor the concluding completion certify a height cap.

## Verification and scope

Run `python3 -IB check_ideals.py | diff -u ideals_checks.txt -` here. The [checker](check_ideals.py) covers all 64 labelled missing-trace masks, verifies every budget and realizes every mask in a local example. It also checks the changes on all four-point union-closed systems containing the empty member and on 2,000 seeded seven-point systems. These tests concern the local operations and do not require the examples to satisfy the degree hypotheses. The [two-point](check_completion.py) and [pair-prefix](check_products.py) checks are separate.

The two smaller-gap obstructions remain possible under these tests. This argument neither rules out every three-point projection nor resolves Frankl's conjecture. The proof and checks were prepared with AI assistance and need independent review.
