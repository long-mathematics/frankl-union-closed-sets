# Coordinate deletion, complete edges and separation of tight columns

A union-closed family with exactly two half-frequency columns cannot have those columns arbitrarily close if every smaller family satisfies Frankl. With $2h$ members, their Hamming distance is at least $2\lceil(\sqrt{4h+1}-1)/2\rceil$, provided all other columns have degree less than $h$ and $h\ge2$. The argument also yields conditional cuts for a smallest counterexample on any ground. A different idea, transferring a shared abundant column across deletion of a specified coordinate, fails on a 20-member example and can fail with arbitrarily many edges in that direction.

The [three-point completion theorem](ideals.md) drops the generator restriction when each exterior degree is at least six below half. Two local patterns survive at smaller gaps.

The [pair-product refinement](pair-products.md) bounds the counts of pair rows not obtainable from singleton traces. It also gives a completion allowance based on the marks available at just one maximal defective base.

The [three-point descent](three.md) applies with three distinct half-frequency columns, a missing singleton trace and an exterior degree gap of four. It gives a smaller strict counterexample. The follow-up argument forces full cubes over unions of singleton witnesses in the stated projections.

The [trace completion theorem](completion.md) strengthens the pair-rank requirement for a five-edge direction in a smallest unrestricted counterexample to rank at least five. It also gives an exact test for the height cost of a completion.

The [simultaneous projection argument](simultaneous.md) bounds the error in adding individual degree changes when erasing several points together. It gives a restriction on the size of point orbits in a counterexample minimal under projection. [Exact checks](simultaneous_checks.txt)

## A product of two trace layers

A *basis member* is a nonempty member that cannot be expressed as the union of two proper members. Every nonempty row is the union of basis members it contains, by induction on its size. Deleting any collection of basis members preserves union closure. Here a point is *abundant* if it occurs in at least half the members.

Fix two points $y,z$ in a finite union-closed family $G$ and denote its four trace layers by $G_{00},G_{10},G_{01},G_{11}$, keeping their rows on the original ground. If **no basis member contains both points**, then
$$
G_{11}=\{A\cup B:A\in G_{10},\ B\in G_{01}\}.
$$
Indeed, express a joint row as a union of basis members. Assign each basis member containing $y$ to the first group and each containing $z$ to the second, and assign any neutral ones to the first. Each group contains a member and its union has exactly its designated coordinate. The reverse inclusion follows from union closure.

In particular $|G_{11}|\le|G_{10}|\,|G_{01}|$. For a rank-resolved cut, write $f_{uv}(a)$ for the number of rank-$a$ rows in a given layer. Then
$$
 f_{11}(k)\le\sum_{\max(a,b)<k\le a+b} f_{10}(a)f_{01}(b).
$$
Each cross-layer pair is incomparable, so both ranks are strictly below the union rank. The same argument for several marked points gives an exact union of one singleton-trace row per selected point whenever every basis member meets the marked set at most once. Basis members with empty trace can be included in one of the groups.

### Two half-frequency columns

Suppose $|G|=2h\ge4$, $d_y=d_z=h$, and every other point has degree at most $h-1$. If a basis row contains both $y,z$, deleting it leaves $2h-1$ rows with all degrees at most $h-1$. Their union is nonempty, since at least three distinct rows survive. Thus either a smaller counterexample exists, or the layer-product identity holds. In the latter case let $e=|G_{10}|=|G_{01}|$. Then
$$
 h-e=|G_{11}|\le e^2,\qquad
 |\operatorname{supp}(y)\mathbin\triangle\operatorname{supp}(z)|=2e.
$$
This proves the separation bound above. The arithmetic product bound is attained by the four-row Boolean square at $h=2$.

### A direction with exactly five complete edges

Let $\mathcal F$ be a strict counterexample minimizing first its size $2t+1$, then its number of distinct nonzero columns. Assume it is in the normalized form used in the [directional-edge proof](../../../entropy/finite/rank-entropy/rank.tex). Delete $i$ to get the projection $G$. Let $P$ consist of the lower endpoints of the complete $i$-edges with $i$ erased. Write $r=|P|$, $j_y=|\{B\in P:y\in B\}|$ and $\delta_y=t-d_y$. Then $|G|=2t+1-r$ and $d_y(G)=t-\delta_y-j_y$ for $y\ne i$. The directional-edge proof gives $r\ge2d+1$ for $d=\min_{y\ne i}(\delta_y+j_y)$, and every minimizer has $j_y\ge2$.

If $r=5$, it follows that $d=2$. Thus $|G|=2h$ for $h=t-2$, and its abundant points are precisely its degree-$h$ points. Each has original degree $t$ and occurs in exactly two edge bases. There are at least two of them. If there were just one, removing an inclusion-minimal row containing it would leave a smaller strict failure with nonempty union. Consequently **at least three projected columns attain half, or the two that do have distance at least $2\lceil(\sqrt{4(t-2)+1}-1)/2\rceil$**. The same distance lower bound holds in the original family because collapsing double fibres can only erase disagreements. At $t\ge75$ it gives at least 18 disagreements. The points are distinct incidence columns: deletion of $i$ preserves any distinguishing row for the other points.

The [five-edge follow-up](five-edges.md) determines the order of all five bases and forces a complementary pair closure of rank at least four. With pair ranks at most four the alternative of three half-frequency points in the projection is impossible.

### Exactly three tight columns of a minimum

A *tight* column has degree $t$ in the normalized minimum. An earlier deletion argument shows that any two basis members jointly miss a tight point. When there are exactly three tight columns, every basis member therefore meets them in at most one point. Otherwise one basis member containing two tight points and a basis member containing the third would cover all three, contrary to the deletion restriction. This structural result is already in the literature. Fieldnote–Echo's exact-three corollary gives the complementary meet-irreducible formulation, including existence of the three tight pair traces on the intersection side. [Earlier basis deletion](../../../entropy/finite/fourteen/context/frankl_restrictions.md#a-smallest-counterexample) · [Fieldnote–Echo, exact-three corollary](https://github.com/Fieldnote-Echo/frankl-conjecture-audit/blob/1e182bffea21048ba817ed5a94213ed0e20f7c95/frankl-conjecture-audit.tex#L427)

Applying the product bound to each pair gives $e(e+1)\ge t$, where $2e$ is the pair's distance. All three pairs therefore have distance at least 18 when $t\ge75$. Also, every prescribed two- or three-point tight trace is the union product of the corresponding singleton-trace layers, with all other tight points omitted. Quantitatively, for pair traces on that three-point partition the number of rank-$k$ outputs is bounded by the displayed rank-resolved sum taken over the two singleton layers. These conclusions require exactly three tight columns. More tight columns may allow two of them on the same basis row.

There is also a cut when the number of tight points is unknown. Join two tight columns by an edge in a graph if their distance is $2e$ with $e(e+1)<t$. The product bound forces a basis row containing both endpoints of every such edge. For two disjoint edges the two witnessing basis rows together contain their four endpoints (the witnesses may even coincide). The basis-deletion property forces a fifth tight column outside their union. Hence **two disjoint close pairs imply at least five tight columns**. In particular if there are exactly four tight columns the graph of close pairs has matching number at most one. No nonempty graph of close pairs is possible when there are just three.

## Why two successful subproblems need not yield one witness

For *any* coordinate $i$, both $G$ and $P$ above are union-closed. The projection is an image under union. To see closure of $P$, take unions of the two lower endpoints, then of the two upper endpoints. The sums of their sizes and of their surviving degrees are exactly the size and surviving degrees of $\mathcal F$. It follows that **a point abundant in both nonempty families is abundant in the original**. More generally, repeat either operation at each step on a fixed list of coordinates. The resulting nonempty families are union-closed and the sums of their sizes and surviving degrees are still exact. Following the edge-base branch throughout selects precisely the bases of full faces on those coordinates. A common surviving abundant point would prove the desired result. The following construction disproves the assertion that such a common point always exists for a prescribed direction, even when both outputs have nonempty union.

Let $S=\{1,2,3\}$, $B=\{4,5,6,7\}$, $T_j=B\setminus\{3+j\}$ and let
$$
 H=\{\varnothing,S\}\ \cup\
 \bigcup_{j=1}^3\{T_j,T_j\cup\{j\},T_j\cup S\}\ \cup\
 \{B\cup A:A\subseteq S\}.
$$
This is the 19-row family of van der Hout and Roos, up to relabeling. Distinct $T_j$ unite to $B$, and each exterior fibre is closed under union and adjoining $S$, proving closure. The degrees in the displayed order are $9,9,9,14,14,14,17$. Adjoin a new coordinate $i$. Retain $\varnothing,S$ without it and also take every nonempty row of $H$ with $i$ adjoined. Unions of two unflagged rows remain unflagged and all other unions are available flagged rows. This gives 20 distinct members with minimum nonempty size three. Erasing $i$ recovers $H$. The only double fibre has base $S$, so the projection's four abundant points and the double fibre's three abundant points are disjoint. The flag itself is abundant. [Original 19-row example, §4, Figure 1](https://pure.tudelft.nl/ws/portalfiles/portal/282508754/JANO2026-1-2.pdf#page=4)

**Minimality in a specified class.** Suppose there is exactly one double fibre, its base is a triple $S$ of minimum nonempty size in $G$, and $\varnothing\in G$. If the two witness lists are disjoint, all points of $S$ are rare in $G$. Pacheco's Theorem 4.1 yields $|G|\ge19$, so $|\mathcal F|\ge20$. Its short counting proof uses the integer excess $3\sum_{A\in H_T}|A|-4|H_T|$ of each occupied triple fibre $H_T$. All such excesses are nonnegative, as the checker verifies on all 128 possibilities before the closure filter. The empty-exterior fibre is $\{\varnothing,S\}$ and contributes 1. Pacheco's Theorem 4 forces a different full fibre, contributing 4. Consequently $9\lfloor(|G|-1)/2\rfloor\ge4|G|+5$, giving the bound. Minimality over arbitrary double-fibre sizes or arbitrary ground sizes without these assumptions has not been established here. Pacheco also gives an 11-set example for a different question, where projecting off an entire triple loses its multiplicities. [Pacheco, Theorems 4 and 4.1 and §7](https://mathdb.com/api/solution-artifacts/def79bfe-8155-411c-9fd5-b4d49ea3f540/media#page=11)

**Arbitrarily many edges in the chosen direction.** For any $k\ge1$ form $k$ independent copies of $H$ on disjoint grounds; write $G=H^k$. Let $D$ consist of the empty row and the $r$ largest binary masks in $\{0,\ldots,2^k-1\}$, interpreting masks as unions of whole marked triples, where $1\le r<2^k$. This is a union-closed subfamily of $G$, since bitwise union is at least as large as either operand. Take the unflagged rows $D$ and all nonempty rows of $G$ with the flag adjoined. The flag has exactly $r$ double fibres, supported entirely on marked triples. Every marked point remains rare in $G$ by the product formula, and every double-base family has a nonempty union. The two sets of abundant points are disjoint; for example each selected nonempty mask contains the largest-position bit on at least half of the selected masks.

To enforce at least five edges in **every** direction, replace $H$ by the 21-row family obtained by adjoining $B\setminus\{7\}$ and $(B\setminus\{7\})\cup S$. The new fibre is closed and unions with any original nontrivial exterior equal $B$. The marked degrees are now $10/21$ and all seven directions have a complete edge between nonempty rows (on direction 7, the new exterior and $B$ suffice). In $k$ factors each old edge yields at least $21^{k-1}$ flagged edges. With $k=3,r=5$ there are 9,266 members, minimum nonempty rank three, and at least five edges in every direction. Separation of columns follows from the distinguishing rows in each factor, and the unflagged nonempty rows distinguish the flag from the marked points while the many flagged rows distinguish it from the exterior points. The flag itself remains abundant. This construction gives no exclusion of a rule choosing a rare direction or choosing the direction adaptively.

## Reproduction

The Python checker uses only the standard library. It tests union-product and rank-capacity identities through four points, verifies the 20-row example and three products, and recomputes Pacheco's finite local excess. The C++ program enumerates all labeled separating families on two through five points containing both empty and top. It visits potential members in decreasing integer order, so a missing union with a previously chosen row cannot occur later. For each direction with a nonempty union of edge bases it tests every surviving column as a possible shared witness. At five points every one of 6,715,400 such directions has a common witness; this small-ground behavior is consistent with the larger counterexample. [Python checks](check.py) · [Observed output](checks.txt) · [Exhaustive enumerator](small_scan.cpp) · [Census](small_scan.csv)

~~~sh
python3 -B check.py | diff -u checks.txt -
c++ -std=c++20 -O3 small_scan.cpp -o /tmp/frankl-projection-census
/tmp/frankl-projection-census | diff -u small_scan.csv -
~~~
