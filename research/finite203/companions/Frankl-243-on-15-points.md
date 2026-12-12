# A proposed minimum of 243 sets on at most fifteen points

Research draft for independent review · 12 December 2026

**Claim under the preceding mathematical inputs.** Any strict counterexample through 242 members needs at least sixteen distinct nonzero incidence columns, hence at least sixteen points. The argument also rules out a pair of triples with one common point in a separating counterexample on fifteen points at each odd size from 239 through 247.

## Inputs and scope

Use the [239-member argument](Frankl-239-on-15-points.md) and its inputs, with the [marked-output corrections](../../finite179/notes/MARKED-OUTPUTS.md) applied first to the indicated cases. Prior certificates are in their separate archives. In particular use the [fourteen-point theorem](https://github.com/long-mathematics/frankl-union-closed-sets/tree/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/fourteen), [two-triple proof, Sections 1–3](https://github.com/long-mathematics/frankl-union-closed-sets/blob/e2edf2816f95c0631be49eb523259bddd05e4a79/entropy/finite/fourteen/context/frankl_restrictions.md) and [rank proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/e2edf2816f95c0631be49eb523259bddd05e4a79/research/finite159/proof.md).

Minimize the number of members, then columns, among strict failures with at most fifteen nonzero columns after merging equal columns. A strict failure has nonempty union and every point in fewer than half the rows. Deleting a minimal member rules out an even minimum. The previous results reduce the claim to sizes 239 and 241 with fifteen columns. Use the same normalization with the empty member and the stable column order. No two triples meet in two points by the earlier theorem through odd size 269. We give a new proof for one common point.

## Distinct degree bounds for the avoiding family

Let $m$ be odd from 239 through 247 and $d=(m-1)/2$. Project off the five points in the two triples, leaving ten distinct nonzero columns. The fibre $H$ over an exterior row consists of its traces on the five points. It has weight $a=|H|$ and is pure if it contains the empty trace. Write $i$ for the number of traces containing the common point. Sum 41 per appearance of that point, 25 per other appearance and $-69$ per trace to obtain $D$. Put $G=D+19(a-6)$ and $Z=2a-3i$.

The program `over247.py` enumerates all 808,154 nonempty union-closed fibres stable under adjoining either triple, deciding larger masks first. The base at empty exterior contains both triples, has minimum nonempty size at least three, weight $3\le w\le17$ and score at least $47+25\max(0,w-4)$. Thus the sum of all nonbase scores is at most
$$
 B=141d-69m-47-25\max(0,w-4)<276.
$$
Every score is nonnegative and impure fibres cost at least 69. There are at most three impure nonbase fibres. Weight-one fibres are exceptions, each impure with $D=72$ and $Z=-1$. If there are $b$ exceptions, set $R=B-72b$. For nonexceptions the enumeration gives $G\ge\max(0,9Z)$ and $G\ge18$ if impure. For weights at most eight, $D\ge3Z$. Write $P(v)$ for the minimum $G$ of a pure fibre with adjusted weight $\max(6,a)\ge v$. In particular $P(9)=57$.

For a column $z$ write $M_z$ for the union of exterior rows omitting it. The ten omission rows and top are distinct, and each maximal column by support occurs in all except its own omission. As in the two-triple proof, each maximal column occurs in some pure row. Uniting the two cube witnesses with the union of all pure exterior rows moves the witnesses into rows containing every maximal column. If they are in different rows at least one is impure. The enumeration gives combined $G\ge323$ since a double witness costs 323 or more and single witnesses cost at least 114 if pure and 209 if impure.

Choose a maximal $x$ with $M_x$ pure and of least adjusted weight among such omissions if possible. Otherwise choose any maximal $x$. Let $\mathcal Q$ be the nonempty exterior rows omitting $x$, with adjusted weights. Their total $M$ is at least $N=d+1-w$. For any other maximal $y$, its adjusted degree in $\mathcal Q$ is at most
$$
 C=d-54-17+5b+\lfloor R/19\rfloor.
$$
Indeed, start with 19 times the actual degree bound $d$ plus $R$. For each nonexception containing $y$ we can pay $19a+D=114+G$. This covers 19 times its adjusted weight. For the at least nine rows shared with $x$ pay 114 each and also the cube surplus 323. An exception containing $y$ lacks 95 units to pay 114, covered by the $5b$ allowance.

Merge equal columns and remove zeros on $\mathcal Q$. Each of its $j$ maximal columns lifts to a distinct global maximal column other than $x$. For the degree of such a lift $y$ deduct the following additional costs **before** division by 19.

* If $M_y$ is an exception, deduct 95 because its shortfall is unused. If impure and a nonexception, deduct 69 because its score is unused.
* For each other chosen lift $z$, the row $M_z$ is shared by $x,y$ and cannot witness a moved cube since it misses $z$. Deduct 18 if impure and a nonexception, zero for an exception, and $P(v)$ if pure, where $v$ is the adjusted weight of the chosen pure $M_x$. Minimality of $v$ justifies this last deduction.

If no pure omission was available there are at most three global maximal columns, so $j\le2$ and the first deduction alone lowers each cap to at most $C-3$. One maximal column sees all rows. With two and $u$ distinct nonzero columns, at least $u-1$ rows hit both by the omission argument. For $u=2$ the three possible rows weigh at most 96 in total. Otherwise $M\le2(C-3)-12$. These bounds are below $N$.

For pure $M_x$, adjoining it shows every adjusted weight is at most $v$. For $j\le2$ use $C$ for one, 96 for $u=2$, $\min(7v,2C-v-6)$ for $u=3$, and $2C-18$ for $u\ge4$ with two maxima. Again the bounds are below $N$.

## When all adjusted weights are six

If $v=6$, at most one lifted degree reaches 66. Otherwise $C\ge66$ and the slack in the charge for each of two such lifts is at most $F=19(C-66)+(R\bmod19)$. The checker gives $F<\min(69,P(9))$. Their own omissions are pure by the first deduction, and each omission has weight at most eight by the second deduction for the other lift, using its actual weight. Fix one of these lifts $y$. Every nonbase row missing $x$ or $y$ has weight at most eight by adjoining the corresponding pure omission.

The sum of $Z$ is at least $2m-3d$. The base contributes at most $2w$, exceptions contribute negatively, and unshared nonexceptions contribute at most $R/3$. Hence the shared nonexceptions have total $G$ at least $9(2m-3d-2w)-3R>323+F$, a contradiction. We may round all caps down to multiples of six and lower all but the largest to at most 60. Round the required total up to a multiple of six.

## Signature calculation

For $j\ge3$ enumerate the counts of exceptions and other impure omissions among the $j$ lifts, bounded respectively by $b$ and $\lfloor R/69\rfloor$. Sort the resulting caps in decreasing order. Remove the full top of weight $v$ and six units from each of the $u$ distinct omission rows in $\mathcal Q$. Let $c_i$ be the caps less $v+6(u-1)$, and $R'$ the remaining weight. Skip negative allowances. It suffices to take $3\le j\le u\le\min(9,1+\lfloor(C-v)/6\rfloor)$ and $(2^u-1)v\ge N$.

Use the signatures of Section 3 of the two-triple proof, recording the maximal points of a row. If $h$ singleton signatures occur, unions force signatures of sizes $s=2,\ldots,\min(h,j-2)$ on these points. Put $d'=\sum_s\binom{h-1}{s-1}$ and $p=\sum_s(s-2)\binom hs$. The $h$ points need at least $6d'$ residual degree each. Assign each nonmaximal point to a maximal one dominating it. For an upper bound give the singleton points the $h$ largest allowances, since every term increases with its allowance. The singleton weight is at most
$$
 A=\max_{\sum_{i=1}^j a_i=u-j}\sum_{i=1}^h\min(c_i-6d',2^{a_i}v)
$$
over nonnegative integer assignments. With $D'=\sum_i c_i+A$ the degree sum gives $2R'\le D'-6p$.

The two refinements in the cited proof still apply. For $u=j\ge4$, $h\ge2$, use the pure coatom matching only if $c_h\ge6d'+v$, so $A=hv$. Each match saves $v-6$ in the bound on $2R'$. For $j\ge5$ use the pair graph with $t=2^{u-j}v$. If $H'$ is the residual weight at signature sizes at least three, $H'\le D'-2R'$. A maximal matching gives $R'\le A+t\lfloor j/2\rfloor+(1+2t/6)H'$. If $h>0$, fixing one singleton gives $R'\le A+c_1+(1+t/6)H'$ since each pair avoiding its point forces a distinct triple. These substitutions give the two integer quotients in the code.

Finally for $u=j=6,h=3,v=6$ with all caps at most 60, the seven nonempty singleton unions, six coatoms and top use ten rows through each singleton point. Further rows must avoid these three points and cannot be singletons. At most four remain, giving $M\le108$. The checker verifies that every allowed total is below the required minimum at all five sizes.

## Rank cases at 239 and 241

Use the same orders and rank systems as in the [preceding fifteen-point calculation](Frankl-239-on-15-points.md). Five leaves would require $155+15-5>d$. The corrected large-star case handles at least three leaves at one center. For smaller stars, isolation of triple points and disjointness permit zero through five triples. At zero distinguish antichain and comparable orders. At one or two distinguish antichains, exactly one leaf and at least two leaves. At three through five combine the orders. No pair or triple score subdivision is used.

For 16 of the 24 roots use the [one-exterior-point bounds](exterior.md) with threshold 10 and $K=23$ in place of 15. The displayed joint inequality there holds for any such $K$ by the identical two cases. All these roots have small stars, so marks have rank at least twelve. The nine intervals have successive upper endpoints $15,21,27,33,40,50,65,85,m-17$. Further [rank splits](../../finite179/notes/rank-products.md) cover all integral values with three branches each. This gives $8+16\cdot9+2\cdot103=358$ leaves, with maximum subdivision depth nine.

## Verification

From the extracted root, using Python 3.10 or newer and GNU C++17 on Linux, run

~~~sh
sha256sum -c SHA256SUMS
cd research/crossed
python3 -IB check.py -j 11
~~~

The 358 certificates passed, with minimum numerator $3837052221416164056138834581195540000000000000000$ at denominator $10^{48}$. The overlap and auxiliary trace checks passed. MOSEK was used for discovery. No solver or network is required for this replay.

This AI-assisted research draft requires independent review of the hand arguments, the encoding and the inherited mathematical results. The computation at 243, 245 and 247 in this archive is confined to triple overlap.
