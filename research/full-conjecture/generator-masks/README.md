# Eleven generators suffice for Frankl's conclusion

Research draft for independent review · 12 December 2026 · [Ongoing research](../../ongoing.md) · [Replay](#6-replay)

**Update.** The [extension to twelve generators](twelve.md) combines the three-point count and graph restrictions with additional inputs.

**Theorem.** Let $G_1,\ldots,G_t$ be nonempty finite sets, $1\le t\le11$. Among their distinct unions, including the empty union, some point occurs in at least half.

In particular **a counterexample needs at least twelve nonempty union-irreducible generators**. Adjoining the empty member to a counterexample preserves strict deficiency and does not change these generators. In a finite union-closed family every nonempty set is a union of irreducible members, by descent. The argument below also allows redundant generators, repeated sets, arbitrary overlaps and arbitrary sizes.

The proof uses a counting test for pairs of points and two implementations of a finite search. It uses no lower bound on the number of members or ground points of a counterexample. The result concerns the number of generators, which is a different parameter from either of those counts. Frankl's conjecture remains open.

## 1. Incidence masks

Write $\mathcal F$ for the distinct unions, $m=|\mathcal F|$, and suppose each point is in strictly fewer than $m/2$ rows. The **mask** of a point $x$ is
$$
 M_x=\{j\in[t]:x\in G_j\}.
$$
Let $\mathcal E$ consist of the distinct inclusion-maximal masks. This is an antichain covering $[t]$. Choose one representative point per maximal mask. We keep all original points and count rows of the original family throughout.

For an index $v$, let $U_v$ be the union of the maximal masks containing $v$. This is precisely the set of $j$ such that $G_j$ meets $G_v$. Each shared point has a mask contained in a maximal mask.

**Incident covers.** No two maximal masks containing $v$, even allowing repetition, cover $U_v$. Indeed if $A,B$ did, a row missing both their representatives could only use indices outside $A\cup B$, so would be disjoint from $G_v$. Adjoining $G_v$ would inject these rows into those containing both representatives. This is impossible since
$$
 \#\text{missing both}-\#\text{containing both}
 = m-\deg_{\mathcal F}(x)-\deg_{\mathcal F}(y)>0.
 \tag{1}
$$
The identity also holds when $x=y$.

Thus each index lies in at least three maximal masks. There is no singleton maximal mask. Moreover, from the incident masks choose an inclusion-minimal cover of $U_v$. Each mask in this cover has an index private to it within the cover. Taking any three gives a **witness** $X,Y,Z$ at $v$, all containing $v$, with
$$
 X\not\subseteq Y\cup Z,\quad
 Y\not\subseteq Z\cup X,\quad
 Z\not\subseteq X\cup Y. \tag{2}
$$

## 2. Counting unions on the other side of the incidence matrix

Write $\mathcal D$ for the distinct unions of masks from $\mathcal E$, including $\varnothing$. Each $T\in\mathcal D$ gives a row
$$
 R_T=\bigcup_{j\notin T}G_j.
$$
For every point $x$ we have $x\notin R_T$ exactly when $M_x\subseteq T$. This distinguishes the rows. If $T\setminus T'$ is nonempty, some mask used to form $T$ is not contained in $T'$, and its representative distinguishes $R_T$ from $R_{T'}$.

Fix distinct $A,B\in\mathcal E$, and put $r=|A\cup B|$. All $T$ completing neither mask give distinct rows containing both representatives. Rows missing both can be formed using only the $t-r$ other generators. Consequently (1) gives
$$
 \boxed{\quad
 L(A,B)=\#\{T\in\mathcal D:A\not\subseteq T,\ B\not\subseteq T\}
 < 2^{t-r}.\quad} \tag{3}
$$
One can use **any subcollection** of the masks on the left, even before the other masks are known. The count can only increase on inserting further masks. This observation lets a partial search exclude every completion at once.

The empty union and all maximal masks except $A,B$ are counted. In particular $|\mathcal E|\le 2^{t-r}+1$. Also $r<t$ by the empty union. Choose $v\notin A\cup B$. Its three witness masks and the empty union are counted, so $2^{t-r}>4$, or $r\le t-3$.

## 3. A pair covering at least two additional indices

For any $A\in\mathcal E$ there is a $B\in\mathcal E$ with $|B\setminus A|\ge2$. Otherwise the generators outside $A$ are pairwise disjoint, since a point shared by two of them would extend to such a $B$.

Here is the argument excluding disjointness, a special case of the [restriction packing test](../union-products/transfer.md#2-a-fractional-packing-test). Put $g=t-|A|$. The rows missing the representative of $A$ are exactly the $2^g$ distinct unions outside $A$. The remaining family $\mathcal H$ has size $0<h<2^g$, already impossible when $g=0$. Each point in any of the $g$ generators occurs in exactly half of the missing rows. It must therefore occur in fewer than $h/2$ rows of $\mathcal H$.

For each $j\notin A$, erasing $G_j$ from the rows of $\mathcal H$ gives fewer than $h/2$ distinct projections. Indeed adjoining $G_j$ to the rows gives the same number of distinct outputs, all in $\mathcal H$ and containing any fixed point of $G_j$.

The product of these $g$ projection sizes is at least $h^{g-1}$. To see this, take a uniform random row of $\mathcal H$ and read its point indicators in any fixed order. In each projection the conditional entropy of any retained indicator given its retained predecessors is at least that given all predecessors. Each indicator is retained at least $g-1$ times by disjointness. Sum the chain rules and bound each projection entropy by its log size. Thus $h^{g-1}<(h/2)^g$, contradicting $h<2^g$.

## 4. Cases and starting masks

Let $a$ be the maximum mask size. Among pairs with one mask $A$ of size $a$, maximize $r=|A\cup B|$, then maximize $b=|B|$. The preceding results give
$$
 2\le a,\qquad a+2\le r\le\min(2a,t-3),\qquad
 r-a\le b\le a,\qquad
 3t\le a(1+2^{t-r}). \tag{4}
$$
The last inequality counts incidences. A candidate mask must have size between two and $a$ and be incomparable with each chosen mask. Whenever one mask of a pair has size $a$, the union size and the other size must respect the same two maxima, in order.

For fixed $t,a,r,b$ the pair $A,B$ is unique up to relabeling. Pick one fixed index outside $A\cup B$ and start with three further incident masks satisfying (2). Every putative counterexample supplies such a start. The two checks reduce this list in different ways.

* [search.cpp](search.cpp) takes one representative per orbit of the five masks. Use the five membership bits at each index, sorting the list of these bit strings. Minimize over the six orders of the witnesses and, when $a=b$, the two orders of $A,B$. Equal keys give an index bijection respecting the masks up to these permutations. The distinguished index can be matched because it has bits $00111$.
* [audit.cpp](audit.cpp) retains some duplicates. When $a=b$ order $A,B$ by the sum of their intersection sizes with the three witnesses. Order the witnesses $X$ by the tuple $(|X|,|X\cap A|,|X\cap B|,|X\cap A\cap B|)$. Within each cell of the partition by membership in $A,B$, put the remaining indices in lexicographic order of their three witness bits. These orders are always attainable.

## 5. Exhausting continuations

Maintain the chosen antichain and its distinct unions counted by (3). Start the list of unions at $\{\varnothing\}$, since $A,B$ themselves complete a mask. When inserting $E$, adjoin the unions $T\cup E$ with $T$ in the old list that still complete neither mask, discarding duplicates. No discarded union can contribute later, since completion of a mask persists under union. Reject once the count reaches $2^{t-r}$.

At any index $v$ check whether the selected incident masks have union $C_v$ covered by at most two of them, allowing the empty cover. Call such an index unfinished. **At least one further incident mask must extend outside $C_v$**. Otherwise the same cover would work at the end. If no index is unfinished, count a survivor immediately. Such a survivor would only pass these necessary tests.

For an unfinished index of current degree $d_v$ we need at least $\max(1,3-d_v)$ additional incidences. Sum these demands over unfinished indices. Each further mask supplies at most $a$ incidences and adds at least one new counted union, namely itself, by incomparability. Reject if even the remaining space in (3) cannot meet the demand.

Choose an unfinished index with the fewest available incident masks extending outside $C_v$. Branch on the **first** such mask in a completion, excluding earlier options for this index inside each branch. All other masks are left available subject to the necessary tests, including those contained in $C_v$. Every completion is represented in some branch. Both checks terminate since the list of counted unions strictly increases.

The first program tests each available mask against (3) before choosing the index. This exclusion persists at all descendants. At degree zero or one, all further incident masks expand the union by incomparability, so the program can also reject if there are too few left to reach degree three. It maintains incident lists and reverses insertions. The second program uses bit sets of compatible candidates, checks (3) only upon insertion, copies states and rebuilds the incident lists. It also breaks ties in the opposite direction.

## 6. Replay

Both checks find **zero survivors**. These are counts of search nodes, including nodes cut off immediately, not counts of nonisomorphic families. The starting counts precede testing the union list. No parameters survive (4) for $t\le7$.

| $t$ | Tuples $(t,a,r,b)$ | Search starts | Search visits | Audit starts | Audit visits |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 3 | 73 | 101 | 81 | 187 |
| 9 | 7 | 859 | 4,616 | 981 | 12,119 |
| 10 | 13 | 9,118 | 380,097 | 10,444 | 1,143,482 |
| 11 | 22 | 72,266 | 116,699,727 | 81,860 | 389,376,001 |
| Total | 45 | 82,316 | 117,084,541 | 93,366 | 390,531,789 |

From this directory use a C++20 compiler with assertions enabled. OpenMP is optional. Omitting the OpenMP flag gives the same counts on a single thread. Both programs return failure on any survivor. They use only integer operations for the search.

~~~sh
set -eu
out=$(mktemp -d)
for name in search audit
do
    g++ -std=c++20 -O3 -fopenmp "$name.cpp" -o "$out/$name"
    OMP_NUM_THREADS=8 "$out/$name" > "$out/$name.txt"
    diff -u "$name.txt" "$out/$name.txt"
done
~~~

[Search results](search.txt) · [Audit results](audit.txt). The column labelled “choices” counts the possible individual masks compatible with $A,B$ before choosing witnesses. Both implementations use the same mathematical reduction and were developed together. Agreement is a software cross-check. External review of both the proof and the programs is still needed.

Inequalities (1)–(4) hold at every generator count. This enumeration stops at eleven. For twelve see the [extension and its additional inputs](twelve.md).
