# A proposed 161-set lower bound for Frankl’s conjecture

Research draft · 11 December 2026 · [Ongoing research](../ongoing.md) · [Earlier finite proof](../finite159/proof.md) · [Replay log](replay.txt)

**Claim for independent review.** Every union-closed family of at most 160 distinct finite sets with nonempty union has an element in at least half its members. Count the empty set if present. This result uses the [mathematical inputs of the preceding draft](../finite159/README.md#mathematical-inputs-and-provenance), including the fourteen-point and 151-set results. The size argument is independent of the height manuscripts.

The [previous calculation](../finite159/README.md) gives a minimum of 159 and partially covers size 159 itself. We fill exactly the gaps in its coverage checker. The only new ground sizes are 18, 19 and 20. The previous reduction chooses a family of minimum size and then minimum ground size, adjoins or substitutes the empty member as necessary, and stabilizes the column order. A counterexample with 160 members would yield one with 159 by deleting a minimal member. Its degrees are at most 79 and its top survives. Hence excluding 159 suffices.

## 1. What seven-point unions force

Use the [rank notation](../finite159/proof.md#2-rank-counts-and-orders) of the previous draft. Among the $m=159$ members, the $n+1$ marks are the top and the maximal omissions. The $L=157-n$ other nonempty members are called ordinary. All degrees on the ordinary rows are at most $k=79-n$. Every mark has size at least $n-3$. Triples are pairwise disjoint.

For an ordinary output $U$ of size seven, take **all** its contained triples and fours, close under unions and include $U$. Write $v_{ab}$ for the number of ordered rank-$a$, rank-$b$ pairs in this subfamily whose union is $U$. A bin $v_{a7}$ counts rank-$a$ members. Use the following coordinates in order.

$$
37,\ 34,\ 47,\ 44,\ 57,\ 67,\ 45,\ 46,\ 55,\ 56,\ 66,\ 35,\ 36 .
$$

The first four entries are exact. Closing triples and fours cannot create new smaller inputs absent from the family. Every other entry is a lower bound since additional fives and sixes can occur.

The [enumerator](seven.cpp) chooses up to nine fours from the 35 possibilities. At every depth it tests a selection if the seven incidence degrees in the fours are sorted. Every selection has such a relabeling. Descendants of an unsorted selection are still visited. It then adds zero, one or two disjoint triples in every possible position. It discards closures with more than thirteen fives, using the [local caps](../finite159/proof.md#2-rank-counts-and-orders). Union with the top never generates a new proper member. For fixed first four entries, [seven.py](seven.py) keeps the coordinatewise minimal vectors, 1,522 over all keys.

Each actual output can select a retained vector below its own counts. Discard a vector if its triple count exceeds the specified total $T$. The selector counts sum to $F_7$, so the total used in the integer rounding correction is at most $L$. Their weighted sums equal $Y_{ab7}$ for the four exact entries and are at most $Y_{ab7}$ otherwise.

## 2. Revealing a triple

We use the [entropy bound and pair score](../finite159/proof.md#4-entropy-and-the-two-column-alternative), with empty weight $c=3$ in every case involving triples. Put $N=L+c$. Write $D_p$ for the deterministic-absence correction with $p$ reserved columns, at the case's price and minimum ordinary rank.

For a triple member, let $x_A$ be the input weight on trace $A$ and let $y_A=\sum_{B\cup C=A}x_Bx_C$. The empty weight contributes to $x_\varnothing$. If $d_1,d_2,d_3$ are the ordinary degrees, reserving these three columns gives the following additional term, rounded down with directed logarithms.

$$
G_3=\sum_{y_A>0}y_A\log(N^2/y_A)
-1.618034(N-k)\sum_{x_A>0} x_A\log(N/x_A)
-4.48(3k-d_1-d_2-d_3).
$$

Indeed the first term is the exact entropy of the projected union multiplied by $N^2$. The other terms subtract upper bounds on the reserved input and degree charges. This is the prefix argument with three bits. The two-bit score $G_2$ uses the same rule on two columns.

In a comparable order, use $P=845,810,775$ for $n=18,19,20$ respectively. In the strong antichain branch use $P=520$. Set $H=P+D_2-D_3$.

* **High.** If one triple has a constituent pair of score at least $P$, reserve that pair. If one triple has three-bit score at least $H$, reserve the triple. Either gives at least $D_2+P$ in the combined term. We use the same certificate in both alternatives.
* **Low.** Otherwise enumerate the possible triple counts. Keep the earlier entropy bound, including its original reserved pair. The new restrictions apply to **every** triple simultaneously.

Here scores refer to the lower integer estimates in the programs, so tests at a threshold have no rounding ambiguity. The weak antichain branch uses the old pair restriction directly, without this split.

### Exhausting the low case

The [enumeration](trien.py) sorts the three degrees $a,b,d$ and chooses the three pair intersections $u,v,w$ in order $12,13,23$. Each pair occurs in the two-bit table with score below $P$. In particular, its ordinary Hamming distance is at least three. Every direction gives five distinct differing rows from its five full edges, and at most two marks distinguish the pair because [triple points are singleton components](../finite159/proof.md#triples). This remains true in the comparable order.

Given the ordinary triple intersection $t$ and $z=N-a-b-d+u+v+w$, the eight input weights in order empty, singletons, pairs, top are

$$
z-t,\ a-u-v+t,\ b-u-w+t,\ d-v-w+t,\ u-t,\ v-t,\ w-t,\ t.
$$

Write $j=z-t-c$ for the number of nonempty disjoint members. These are all ordinary. The previous [avoidance argument](../finite159/proof.md#triples) gives $j\ge 2\lceil(22(n-3)+30)/23\rceil+1$ on these grounds. Also $t+n-2\ge j+1$, since adjoining the triple to each disjoint member and the empty set gives distinct supersets, and exactly $n-2$ marks contain the triple. These bounds and nonnegativity give the loop endpoints. The cumulative output weight on traces contained in $A$ equals the square of the corresponding cumulative input weight. Subtraction in increasing rank computes the output bins.

For each retained summary $(j,t,a+b+d)$ and each $-5\le r\le2$, $1\le s\le5$, maximize $rj+st$ over the table, obtaining $B_{rs}$. Summing over triples gives

$$
r\sum_{b=3}^{n-3}Y_{3,b,b+3}
+s\sum_{b=3}^{n-2} Y_{3,b,b}\le T B_{rs}.
$$

This is where the information from the three-bit calculation enters the ordinary rank model. The integer verifier rebuilds the tables from scratch.

## 3. Keeping the empty weight in late projections

One certificate, the strong 19-column antichain without triples, uses a refinement of [the multiplicity recurrence](../feedback/notes/general_entropy_proof.md). It raises the correction from 1459 to 1474 at $c=2$, price 31 and two reserved coordinates. The refinement works for arbitrary positive integral empty weight. The support, the order of deletions, the edge prices and the transition to the next state are unchanged.

Let $j$ be the ordinary excess multiplicity, $d$ the number of ordinary splitting cells, $x$ the preceding edge count and $q=L-k$. A splitting cell contains histories both with and without the bit being revealed. For $d\ge2$, we may also evaluate the deterministic-absence step with

$$
(j,q)\longmapsto(j+c,q+c).
$$

Take the larger of this bound and the old step bound. The substitution applies **only inside the step cost**. In particular, the next state has $j+d$ excess and the recursion still stops at $j\ge q$.

**Proof.** Use $C(u,v)=(u+v)\log(u+v)-u\log u-v\log v$ and $g(z)=C(1+z,1)-C(1,1)$. Keep the same admissible trimmed split mass $r$ as in the earlier proof. It is at least $d$. Let $b$ count the ordinary absent mass in ordinary splits. If the empty input is deterministically absent at its history, it adds $c$ to the deterministic absent mass. The old split entropy bound still holds with the relaxed excess $j+c$. If it falls in an existing split, increase the corresponding absent endpoint by $c$. The excess bound becomes $j+c$ and the absent split mass becomes $b+c$. The old proof of (3)–(5) applies with the same $r$ and $x$.

The remaining possibility is that the zero history previously had only present inputs of total weight $v\ge1$. It now creates an additional split. The deterministic absence factor stays at least $(q-b)_+$, which equals $(q+c-(b+c))_+$. We may use $b+c$ as the new absent split mass in the cost formula while retaining the original count $d$. To see this, write the lower bound (4) for the old total split entropy as

$$
rC(1,1)+w g(1)+g(b-r-w),\qquad w=(x-j+b-r-1)_+ .
$$

Replacing both $j,b$ by $j+c,b+c$ leaves $w$ unchanged. By concavity and $g(0)=0$, the required increase is at most $g(c)\le C(c,1)\le C(c,v)$. The middle inequality follows from concavity of $C(u,1)$ in $u$ and $C(0,1)=0$. The new split therefore pays for the entire increase. The endpoint minimization remains valid. If a mass reaches the clipping threshold the deterministic contribution may be taken as zero. The price charge is unchanged. This proves the step, implemented by the optional argument [carry](../finite159/entropy/general_matched_entropy.py).

## 4. Coverage and replay

The earlier checker covers every ground outside this table and all larger triple counts on each listed ground. The comparable case on 18 points with three triples was the only missing branch for that count.

| Ground | New triple counts | Antichain pair threshold | Empty weight |
| ---: | --- | ---: | ---: |
| 18 | 0, 1, 2 and comparable 3 | 410 | 3 |
| 19 | 0 | 410 | 2 in the antichain, 3 otherwise |
| 19 | 1, 2 | 405 | 3 |
| 20 | 0, 1 | 399 | 3 |

The price is 32 except for the 19-column antichain without triples, where it is 31. Apart from the special three-triple case, every row covers a comparable order and both alternatives of the antichain pair test. [verify.py](verify.py) generates these obligations and accepts only strictly positive integer contradictions. The [replay log](replay.txt) lists all 36. The denominators and rounding rules are those of the [earlier verifier](../finite159/exact.py).

For the complete size calculation, run the [upstream replays](../../entropy/finite/universal-frontier/universal151/certificates/README.md), the [159-set package](../finite159/README.md#replay) and then the following commands from the repository root.

```sh
cd research/finite161
sha256sum -c SHA256SUMS
python3 -IB verify.py
python3 -IB audit.py
```

The extension uses Python 3.10 or later and GNU C++17. [search.py](search.py) is optional discovery code using MOSEK Fusion, NumPy and SciPy. Run it in a copy since it writes certificates. The numerical solver was sensitive to row ordering in the 18-column comparable case without triples. The replay always checks the multipliers in the declared order using integers, independently of the optimizer. These checks test the certificates and implemented enumerations. The mathematical reductions and their implementation still need independent review. The research and software were prepared with AI assistance.

### Feedback

Writing $B(D)$ for the maximum family size at degree cap $D$ on a nonempty union, this gives $B(D)\le2D$ for $1\le D\le79$ by trimming to $2D+1$. It improves [the third-degree consequence](../finite159/README.md#consequences-for-degree-caps) to **at least 80** after identification of equal columns. If the third degree is $c$, repeatedly delete a member minimal among those containing a point above cap $c$. Each deletion reduces the total positive excess by at least one. At least $m-d_1-d_2+2c\ge2c+1$ rows survive since the two largest degrees sum to less than $m$. Thus $c\le79$ is impossible. A third frequency strictly below 45% requires at least **178 members**. The earlier certified cap table for $80\le D\le85$ continues to apply.
