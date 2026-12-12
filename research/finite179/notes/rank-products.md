# Rank counts and the next finite exclusions for Frankl’s conjecture

> **Correction, 12 December 2026.** Use this draft with the supplement `MARKED-OUTPUTS.md` and its separate verification archive `Frankl-marked-outputs-and-341-verification.zip`. That calculation supersedes the indicated star cases on 15 through 17 columns, including the corresponding repository cases. Apply the remaining certificates only after those exclusions, when the omitted marked terms vanish. Historical replay counts include superseded cases.

Draft for independent review · 12 December 2026

**Proposed bounds.** A strict counterexample needs at least **173 members**, counting the empty set if present. If it has at most fifteen distinct nonzero incidence columns, it needs at least **235 members**. Consequently any counterexample through 234 members would require at least sixteen elements. The unconditional sixteen-element bound and the 201-member bound are still open.

## Proof dependencies

This is an extension of the preceding draft, included as `crossed-splits.md`. That draft and its separate verification package supply the starting bounds 171 and 229, the normalization, the crossed-split and disjoint-pair inequalities, the order cases and integer dual method. The [pinned research repository](https://github.com/long-mathematics/frankl-union-closed-sets/tree/855edc6123cb7e6ece6f678cb31e49380284e1de) supplies the earlier mathematical inputs listed there. In particular we rely on the [finite rank proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md), the [overlap projection and signature bounds](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen/context/frankl_restrictions.md) and [isolation of triple points at all sizes](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/feedback/triple-support.md). The extension replays the new certificates. It does not verify every upstream theorem.

As before, minimize the size, then the number of columns, in the applicable class. Removing an inclusion-minimal row from an even minimum would preserve closure, the nonempty union and failure. Thus only odd sizes remain. We may replace a minimal row by the empty set if necessary and apply stable compression. The fourteen-element result rules out fewer than fifteen columns. The fifteen-column computation needs 229, 231 and 233. The other computation needs only 171 on at least sixteen columns. At 171 the ordinary degree cap and two ordinary edges per direction give at most 83 columns.

## Using the exact product of two rank counts

Let $F_a$ count ordinary members of size $a$, with the empty set, the maximal omissions and the top removed. Let $Y_{abu}$ count ordered pairs of ordinary members of sizes $a,b$ with union of size $u$. The crucial identity is
$$
\sum_{u=\max(a,b)}^{\min(n,a+b)}Y_{abu}=F_a F_b.
$$
For a vector of integer weights $w$ indexed by $3,\ldots,n-2$, put $z=\sum_a w_a F_a$. If $l\le z\le h$, the identity turns $(z-l)(z-h)\le0$ into the linear constraint
$$
\sum_{a,b,u}w_a w_b Y_{abu}-(l+h)\sum_a w_a F_a\le-lh.
$$
All ordered rank pairs enter, so a shared variable for unequal ranks gets both orientations. The rank-zero Gram constraint alone allows a large gap between the quadratic moment and the square of the mean. This upper bound removes much of that freedom.

The search used floating-point solutions to choose $w$, by rounding a leading eigenvector of the matrix with entries $\sum_uY_{abu}-F_aF_b$ in the relaxation. Every choice is safe. Branch 0 asserts $z\le l-1$, branch 1 asserts $l\le z\le h$ and adds the displayed constraint, and branch 2 asserts $z\ge h+1$. These branches cover every integral $z$. All previous branch bounds are retained. The checker never needs an eigenvalue or an assumption that a floating-point solution was optimal.

At 171 the deepest split is on twenty points with comparable columns and no triples. The first weight vector there is
$$
(0,-1,1,2,-2,-12,6,6,0,2,4,-1,-3,-1,0,0),
$$
with interval $[-137,147]$. Other vectors and thresholds are in the 22 size-171 `.split` files. The checker recursively requires all three children of every node. The ten subdivided roots give 54 leaves in total. At 229 and 231 the checker constructs the three-way subdivisions directly from `branches.py`. At 233 it uses another 16 split files.

## Why two triples cannot overlap at 231 members

Here we extend the overlap argument cited above. Two shared points are already excluded. For one shared point use its notation for the projection off the five points of the two triples. In the separating family there are $r\ge10$ exterior points. A projected row has weight equal to the number of underlying members. Write $w$ for the base weight, $t=115$ for the degree cap and $B=141t-69m-47-25\max(0,w-4)$ for the remaining score budget. When $B\ge0$, the cited proof gives a nonempty avoiding family $\mathcal Q$ with weights adjusted up to at least six, total at least $N=m-t-w$ and weighted degree cap
$$
C\le t-9\cdot6+\lfloor(5B-1224)/72\rfloor.
$$
After removal of unused and repeated columns write $u$ for the number of columns and $j$ for the number maximal under support inclusion. If $j\ge3$ the top has largest adjusted weight $v$. A signature records which maximal points occur. Write $h$ for the number of singleton signatures.

The previous capacity calculation excludes everything except equality at $C=59$, $N=112$, $v=8$, $u=j=5$ and $h=3$. The new test in `over233.py` works as follows. All five columns are maximal, so the five coatoms are present. The three singletons generate seven nonempty subsets. Each of their points lies in four of those rows, in four coatoms and in the top. Its weighted degree is already at least $8+8\cdot6=56$. Another row meeting any of those points would raise that degree to at least 62. Outside the three points only the remaining pair can occur since there are exactly three singleton signatures. There are at most $1+5+7+1=14$ rows. Total 112 requires all fourteen to weigh eight, giving degree 72 at a singleton point. Thus 111 is a valid upper bound in that parameter case.

The checker repeats the local fibre enumeration and all earlier capacity tests with this improvement. It excludes one-point overlaps through odd size 231 and even size 242 for at least fifteen distinct nonzero columns. This supplies the missing disjointness hypothesis at 231.

## A second improvement for 233 members

Keep the same exterior projection and put $t=116$. We only need to exclude a one-point intersection. For each nonbase fibre $H$ on the five points write $a=|H|$ and use the earlier score
$$
D(H)=\sum_{A\in H}(41|A\cap I|+25|A\setminus I|-69)
$$
where $I$ is the intersection of the two triples. Its total over nonbase fibres is at most $B=232-25\max(0,w-4)$. The earlier argument gives nonnegative scores and score at least 69 on each impure fibre, meaning one without the empty trace.

Call a fibre with just one trace exceptional. It consists of the five-point top and costs exactly 72. Let $b$ be the number of these fibres, so $72b\le B$. The local enumeration in `over233.py` verifies these further inequalities.

* For every other fibre, $D(H)+19(a-6)\ge0$. In particular $D(H)+19a\ge19\max(6,a)$.
* In the shared rows witnessing the two cubes, the sum of $D(H)+19(a-6)$ is at least 323. For one fibre with both cubes the bound is 323. For separate witnesses one is impure, and the individual lower bounds are 114 for pure and 209 for impure.
* Every fibre of weight seven has score above 16.

Take a maximal exterior column $x$ whose omission row is pure if possible. For a distinct maximal $y$ there are at least $r-1\ge9$ rows containing both, including the cube witnesses by the earlier argument. Sum the actual weights of the rows containing $y$, plus their scores divided by 19, **omitting the score of every exceptional fibre**. The sum is at most $116+(B-72b)/19$. Charge at least six to each shared row plus the cube surplus $323/19=17$. On rows containing $y$ and avoiding $x$ charge at least the adjusted weight. Each exceptional fibre costs at most five units of shortfall, whether shared or avoiding. Consequently the adjusted weighted degree cap in $\mathcal Q$ is
$$
C=116-54-17+5b+\left\lfloor(B-72b)/19\right\rfloor.
$$
Every nonzero column in the avoiding family is dominated by some maximal $y\ne x$ in the projection. The same bound therefore applies after identifying equal columns. The lower bound on total adjusted weight is $N=233-116-w$.

The integer capacity test leaves only $w=3,4$, $b=3$, $B=232$, $C=60$ and $N\ge113$. The upper bound for this cap is 115. An exceptional row in $\mathcal Q$ would increase its adjusted total by five over the actual total of at least 113, which is impossible. The other fibres have at most 16 score units together. Thus all rows of $\mathcal Q$ are pure and none has weight seven. Their adjusted weights are nondecreasing under inclusion by union with a pure row. This also holds after merging columns since inclusion is preserved in both directions.

The enumerated parameter list has $u=j$ throughout, so all columns of $\mathcal Q$ are maximal. The coatoms and the top are present. Seven tuples remain, handled as follows.

* For $(v,u,j,h)=(6,6,6,3)$ the three singletons force seven nonempty subsets. Each singleton point occurs in four of these and in six marked rows including the top. Its degree is already 60. Among the other three points only the three pairs and the triple can occur. This gives at most $7+7+4=18$ rows of weight six.
* The case $(7,5,5,3)$ is impossible by the weight-seven test.
* When $u=j=5$, $h=3$ and $v=8$ or $9$, the three singleton points each occur in at least nine rows. No further row meeting any of them fits since $8+9\cdot6>60$. There are at most fourteen rows, as at 231. Above a baseline of six per row the three points can absorb at most $3(60-54)=18$ units of excess weight in total. Only the pair on the other points can avoid all three and it adds at most three. Thus the total is at most $84+18+3=105$.
* When $u=j=h=4$ and $v=8$ all fifteen nonempty rows occur. In this case and the next, for every point $i$, joining its singleton pairs all rows avoiding $i$ with distinct rows of at least the same weight containing it, leaving the singleton unmatched. If the adjusted total is $M$, then $M+a_i\le120$ for singleton adjusted weight $a_i$. Hence $a_i\le7$ and therefore $a_i=6$. The four-point total is at most $4\cdot6+11\cdot8=112$.
* When $u=j=h=3$ and $v=23$ or $24$, the same pairing gives singleton weights six. The three pairs together weigh at most $3(60-6-v)/2$ by summing the three degrees. The total is at most $18+v+3(54-v)/2<113$.

This rules out the last overlap cases at 233. The seven-tuple enumeration and the stated local score tests are checked by the program. The arguments after enumeration are mathematical steps for review.

## Coverage and replay

For each ground the large-star certificate covers all orders with at least three leaves at a center. The other orders have stars of size at most three. The same promotion bound as in the preceding draft rules out five leaves at the sizes used. The earlier projection, fibre, degree, capacity and entropy arguments depend on the explicit parameters and triple restrictions, and continue to apply here.

* At 171, `n171.py` covers 16 through 25 columns. It uses every triple count on 17 through 21 points. On 22 and 23 points code 9 covers at least two triples. On 16, 24 and 25 points there is no count restriction. A small-star case is either unrestricted or split into comparable and antichain orders. Where needed the latter uses the two alternatives at the same threshold, 401 with no triples and 411 with one triple.
* At 229, 231 and 233 the large-star branch allows any triple count. Small stars have zero through five disjoint triples. For zero we check comparable and antichain separately. For one or two we check antichain, exactly one leaf and at least two leaves. For three through five the order is unrestricted within the small-star case.
* The unsharded prefix verification covers 26 through 85 columns at 171. The prior argument applies with $N'=171-n-1\le144$, degree cap 85, initial cell at most 85, pair product at most 7225, full cell at most 171, odd diagonal bin at most 169 and largest setup log argument at most 287. The same arrays, runtime bounds and undefined-behavior sanitizer are used.

From the extracted archive root, using Python 3.10 or newer on Linux and GNU C++17 with the undefined-behavior sanitizer, run

```sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB coverage_extra.py
python3 -IB finish.py
python3 -IB check.py -j 8
```

The verifier needs no optimizer or network. Reduce the worker count on machines with limited memory. The search used MOSEK Fusion. The replay uses only integer arithmetic for the certificate decisions and checks all 207 new certificates, with 119 at size 171, 20 at 229, 24 at 231 and 44 at 233. The least numerator is $138319430500882799600069939990000000000000000000$ at denominator $10^{48}$, in the twenty-point, one-triple comparable case. The independent coverage check expands 1,697 small-star cases with triple counts and 13 large-star cases. A valid integer contradiction at every leaf completes the proposed proof subject to the stated inputs. This is a computer-assisted research draft developed with AI assistance. Independent mathematical review remains necessary.
