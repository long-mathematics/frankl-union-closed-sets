# Paired inputs and the entropy of their union on fifteen points

Computer-assisted research draft for independent review, 26 December 2026.

**Result.** A strict counterexample on at most fifteen points is impossible. We give the interval certificates for the [fifteen-point proof](../../fifteen/README.md). Assuming such a family exists, normalize a minimum in that class. The [601-set lower bound](../README.md) and [six-pattern hypotheses](../../fifteen/reductions/six-patterns/README.md) give $601\le m\le1415$ with $m$ odd. Six certificates reduce the ceiling to 929, 839, 781, 729, 681 and 633. The [final calculation](#the-interval-from-601-through-633) excludes all 17 remaining odd sizes together. The starting ceiling applies only to the minimum on at most fifteen points.

We retain the [earlier reductions](../../fifteen/reductions/README.md) through step 9, including fifteen distinct nonzero columns, the empty member, no singleton or pair, at most three triples (disjoint if three), at most 68 four-sets, at least twelve coatoms, and the earlier stability, deficit and directional bounds. The certificates start at those reductions. Use the [upper interval](#one-calculation-above-929) first to obtain 929. For the first calculation below 930 take $l=601$, $h=929$ and $l\le m\le h$. The common constraints through the [six-point rank calculation](../../finite551/sixranks/README.md) use these endpoints. The two specialized systems for the final triple split are unnecessary here.

The [star description](../../finite203/companions/Frankl-centers.md#1-why-six-pairs-suffice) includes every proper containment of columns. If a leaf were below two points, stability would make their columns identical. Thus the full order has at most three centers with at most two leaves each and all other points isolated. The largest member avoiding a point omits precisely that point and all its leaves. In particular each first deletion leaves a maximum of size at least twelve.

The [second-leaf estimate](stars.md) gives a further necessary condition on these stars. A center with two leaves costs at least 20 units of total degree deficit. All seven intervals can be checked with only one chosen leaf per center. A second certificate for the last interval uses the second-leaf estimate as well.

## The entropy budget

Let $X,Y$ be independent uniform members of the family $F$, and $W=X\cup Y$. Write $D$ for the relative entropy of the law of $W$ from uniform on $F$, in nats. For point $i$ let $r_i$ count pairs $A,A+i$ of members with $i\notin A$, and $u_i$ count members missing $i$ that have no such partner. Write $Q=\sum_i r_i u_i$.

Expose the points in uniform random order. When $t$ bits remain, including the current bit $i$, let $d$ be the probability that the preceding bits of $X$ force $i$ absent, for that fixed order. Put $L_t=m\,\mathbb E_{\rm order} d$. In particular $L_1=\sum_i u_i/15$.

For every $1\le k\le15$,
$$
 m^2D+(2-\phi)\ln 2\left(\frac{2k}{15}Q-h\sum_{t=2}^k(L_1-L_t)\right)
 \le (1-\phi/2)m^2\ln m-(\phi/2)m\ln m,
 \qquad \phi=(1+\sqrt5)/2. \tag{1}
$$

Indeed let $b,b'$ be the conditional entropies of the current bit of $X,W$ given their respective pasts. Put $q=(m+1)/(2m)$. For two independent copies $a,c$ of the conditional omission probability for $X$, we have $\mathbb E a\ge q$ by strict failure and oddness. Conditioning on both input pasts gives $b'\ge\mathbb E H_2(ac)$. The events where either input forces absence contribute $2db$ in total. On the event $a,c<1$ use [Chase and Lovett, Corollary 3.2](https://arxiv.org/pdf/2211.11689), as in the [601 proof](../manuscript/main.tex),
$$
 H_2(ac)\ge\tfrac{\phi}{2}\bigl(aH_2(c)+cH_2(a)\bigr).
$$
Independence gives a contribution of at least $\phi(\mathbb E a-d)b$ from this event because $H_2(1)=0$. Thus
$$
 b'-\phi q b\ge(2-\phi)db\ge0.
$$
Conditioning on all other bits gives $b\ge 2r_i\ln 2/m$. Since $md\le u_i$ and $2r_i\le h$,
$$
 2r_i md\ge 2r_i u_i-h(u_i-md).
$$
Average for each of the last $k$ positions and sum. The chain rule gives (1) since $H(W)=\ln m-D$. The same inequality holds with the parenthesis replaced by zero.

## Computing forced omissions

The [generator](paired.py) uses the inherited deletion probabilities $Z(j,s,a,b,c)$. For a specified host of size $j+s$, require that the union of all members inside it is a specified $j$-set $J$, and that two specified subsets of $J$ of sizes $a,b$ with intersection size $c$ are members. Probabilities refer to uniform relabelling. Omitted arguments are zero.

For $A\in F$ let $T$ be the remaining $t$-set. Take the host $A\cup T$ and its maximum $J$. A point of $T$ is forced absent exactly when outside $J$. Indeed $J$ contains $A$ and agrees with it off $T$. If the host has size $n$ and $|A|=a$, it allows $\binom a{t-n+a}$ choices of $T$. Thus the contribution of nonempty maxima to $L_t$ is the sum of
$$
 \frac{\binom{15}n\binom nj\binom ja(n-j)\binom a{t-n+a}}
 {t\binom{15}t}Z(j,n-j,0,a,0).
$$
The remaining contribution is $1-\sum_{j=3}^t\binom tj Z(j,t-j)$, since then $A$ is empty. The empty maximum has no nonempty deletion path.

## Counting paired inputs

Fix a distinguished point $i$ and two bases $A,B$ missing it. Group these choices by $a=|A|, b=|B|, c=|A\cap B|$. All counts below include the choice of $i$. A base is paired if both it and its enlargement by $i$ are present. Let $K$ count choices where $A$ is paired and $B$ present, $U$ those where $A$ is paired and $B+i$ present, and $R$ those where both are paired. Primes exchange the bases. Then $Q=\sum(K-R)$.

For a member $A$ let $D_A$ be the set of points that can be adjoined separately, and put $d=|D_A|$. The inherited Yentry counts, multiplied by $\binom{15}a$, count ordered member pairs by $d$, the intersection $c$, the number $v$ of points of the second member outside $A\cup D_A$ and the number $s$ in $D_A$. Within that group, write $N_s$ for the count. For $b=c+v+s$, the contributions to $K,U$ are $(d-s)N_s,(s+1)N_{s+1}$ respectively. Matching the second members across the toggle gives
$$
 R\le U,\qquad R+\sum_{d,v,s}[(d-s)N_s-(s+1)N_{s+1}]_+\le K .
$$
The generator uses one auxiliary variable for each positive part. A cell is bounded by its positive coefficient times a probability, and also by $15m^2$. The paired count $R$ is at most the lesser of $15h^2$ and the number of choices of bases and point.

The lower pairs counted by $K+K'-R$ can all adjoin $i$ to their union. Subtract the lower pairs for which the maximum in $(A\cup B)+i$ is $A\cup B$ from the total number of lower pairs to bound this sum. Similarly $U+U'-R$ is at most the number of pairs with both enlarged members present. The mixed sum $U+K'-R$ is bounded by the number with $A,B+i$ present.

## Grouping the outputs

Group members $C$ by rank $j$ and $d=|D_C|$. In a second calculation refine ranks 7 through 14 also by the number $t$ of immediate predecessors in $F$. In each cell write $N$ for its number of members, $M=mN$ and $P$ for the number of ordered pairs with union in that cell. Both $M,P$ are at most $10^6$ when $h\le929$. See the [upper interval](#one-calculation-above-929) for the larger scale. Their marginals are obtained as follows.

* Grouping the first input of all pairs gives $M$ by rank and $d$ via Yentry, or by rank and $t$ via the predecessor counts. The refinement sums to each marginal and $lN\le M\le hN$.
* Grouping all pairs by union size gives the rank marginal of $P$. At rank $j$, the sum of $(15-j-d)P$ counts ordered pairs with a marked outside point that cannot be adjoined to their union. Sum $(15-j)\binom{15}j\binom ja\binom ac Z(j,1,a,b,c)$ over $a+b-c=j$. Also, $D_A\setminus B\subseteq D_{A\cup B}$. This gives the lower bounds on the tails in $d$ from Yentry.
* For the refined ranks, $(3+2t)N\le P\le 3^j N$. Each member has its two ordered representations with the empty member and one with itself, plus both orders with every immediate predecessor. Each point in a union has three possible input patterns.

There is a further lower bound on the sum of $tP$ at rank $j$. Start with any ordered lower pair with union of size $j-1$. Enlarge the first input by a marked outside point $i$ if possible, or the second if possible. If both are possible there is a third choice, enlarging both. In each case the output has immediate predecessor obtained by deleting $i$. The new pair and the marked point recover both bases and which inputs were enlarged. Consequently
$$
 \sum_{d,t} tP_{jdt}\ \ge\ \sum_{a+b-c=j-1}(2K+R).
$$

By data processing and the tangent inequality, for either grouping
$$
 m^2D\ge\sum_{\rm cells}\big[P\ln(P/M)-P+M\big]
 \ge\sum_{\rm cells}\big[P\ln y+(1-y)M\big]
$$
with a separate positive rational $y$ in each cell. Empty cells contribute zero. Each middle summand is nonnegative and at most $10^7$ since $P/M\le m$ when $M>0$. Use that scale for the divergence variables. The code imposes a finite list of tangents on each variable, then (1) with their scaled sum in place of $m^2D$ for $3\le k\le9$.

## Rounding and first replay

The function loglower returns an integer $f(x)$ with $f(x)\le10^8\ln x\le f(x)+2$. Reduce by powers of two and use the series for $2\operatorname{arctanh} z$ through degree 33 with $0\le z\le1/3$. The absolute error after scaling is at most $33\cdot10^8\cdot2/(35\cdot3^{35}(1-1/9))<1$. The code checks by rational arithmetic that the interval obtained by adding and subtracting this error bound lies within the stated endpoints at every argument used.

The chord of $-\ln x$ on $[1/h,1/l]$ majorizes $\ln m$ at $x=1/m$. Use upper endpoints there for the positive quadratic term, and a lower endpoint at $l$ for the subtracted linear term. Replace $\phi/2$ by $.80901699$ on the right of (1). On the left use $.38196 f(2)/10^8$ for $(2-\phi)\ln 2$. A negative parenthesis causes no problem by the zero version of (1).

The [integer replay](verify.py) checks nonnegative multipliers on 684,648 inequalities and integer directions on 7,874 Gram blocks. Subtract $10^{40}m$ from the resulting nonpositive form. The constant plus the sum of negative nonconstant coefficients bounds it from below because each variable is in $[0,1]$. The [recorded result](replay.txt) gives $m<840.265$, hence $m\le839$ by oddness. Discovery used Gurobi 14 with five threads. Replay uses Python 3.11 or newer and C++20.

The [direct test](direct.py) compares the combinatorial counts on six explicit union-closed families, including direct enumeration of forced omissions at each of the fifteen positions. These families are smaller than the size interval. It substitutes their actual size for the two endpoints in the refined cell bounds and omits the fourteen final entropy comparisons that assume strict failure and the size interval.


## A second calculation with three sections

For the next interval keep the lower endpoint 601 and use the first certificate to reduce the upper endpoint to 839. Group the bases at each point $i$ into three overlapping families on the other fourteen points,
$$
 F_1=\{A:i\notin A,\ A\in F\},\qquad F_2=\{A:i\notin A,\ A+i\in F\},\qquad F_0=F_1\cap F_2 .
$$
The [new rows](sections.py) use the counts $M_{xa,yb,c}$ of ordered pairs of bases of ranks $a,b$ and intersection size $c$ in $F_x,F_y$ respectively, summed over $i$. When $x=y=0$ this is $R$. For $x=0$ and $y=1,2$ use $K,U$ respectively. When both indices are positive, count the corresponding original pairs with the marked point excluded or included as indicated. The multiplicity is $15\binom{14}a\binom ac\binom{14-a}{b-c}$.

If $A\subseteq B$, $A\in F_0$ and $B\in F_1$, then $B\in F_0$ by adjoining $A+i$. Consequently $M_{0a,1b,a}\le M_{0a,0b,a}$. For each rank $3\le a\le14$, also multiply $|F_2|+1\le |F_1|$ by the count of rank-$a$ bases in each of $F_0,F_1\setminus F_0,F_2\setminus F_0$, then sum over $i$. The empty base always belongs to $F_1$, which accounts for the constant term.

For $0\le k\le7$ form a matrix on the allowed section and rank indices $(x,a)$, with $k\le a\le14-k$. Its entry at $(x,a),(y,b)$ is the sum over $c$ of
$$
 M_{xa,yb,c}
 \sum_{j=0}^k(-1)^j\binom kj
 (c)_{k-j}(14-a-b+c)_{k-j}(a-c)_j(b-c)_j
$$
where $(z)_j$ is a falling factorial. To prove positive semidefiniteness, for each $i$ and ordered list of $2k$ distinct other points $s_1,t_1,\ldots,s_k,t_k$, use the vector with entries
$$
 \sum_{A\in F_x,\ |A|=a}\prod_{v=1}^k
 (\mathbf1_{s_v\in A}-\mathbf1_{t_v\in A}).
$$
The sum of the outer products is $2^k$ times the matrix. A contributing pair of points either joins the intersection to the complement of the union, or joins the two differences and contributes a minus sign. Each has two orientations. Use the diagonal inequalities and the [listed integer directions](directions.json). There are 348 additional linear inequalities altogether.

The [second replay](verify_sections.py) gives $m<782.708$ from 684,996 inequalities and 7,874 inherited Gram blocks. By oddness $m\le781$. The [exact numerator](second/replay.txt) uses the same denominator as before. Discovery used Gurobi 14 with nine threads. The [section tests](examples.py) compare every section pair count with direct enumeration, check the comparable-base identities and compare signs of the weighted degree residuals on the six examples.

## Conditioning on exact membership

Keep the same lower endpoint and allow the slightly wider upper endpoint 783 after the preceding 781 bound. The [third calculation](verify_status.py) retains the earlier three-section directions and includes additional [integer directions](third/directions.json). It also uses [exact membership](status.py) in the two sections. For each base there are three occupied possibilities, encoded by bits 1, 2 and 4 respectively.

| Bit | Members present |
|---|---|
| 1 | Only the base |
| 2 | Only its enlargement by the distinguished point |
| 4 | Both |

The indicator for bit 1 is the difference of those for $F_1$ and $F_0$, and similarly bit 2 uses $F_2-F_0$. Bit 4 uses $F_0$. A mask represents the sum of the indicated disjoint events. In particular masks 5, 6 and 7 represent $F_1,F_2$ and their union. Use zero for impossible ranks. For each of the three occupied states of the anchor $A$ impose nonnegativity of pair counts and the exact diagonal identities. With the anchor fixed, sum $2\deg(j)\le m-1$ separately over points inside $A$ and points outside $A$ other than the distinguished point. Obtain the two contributions to each degree by using masks 5 and 6 on the second base. The empty base in state 1 counts the anchor once.

If $B$ has mask $y$, union closure forces $A\cup B$ into mask $z$ for the following pairs $(y,z)$.

| Anchor state | Pairs of masks |
|---|---|
| 1 | $(1,5),(2,6),(4,4),(5,5),(6,6),(7,7)$ |
| 2 | $(7,6)$ |
| 4 | $(5,4),(7,6)$ |

At fixed exterior size $e=|B\setminus A|$ and intersection size $u=|A\cap B|$, each resulting union permits at most $\binom{|A|}u$ choices of $B$. This proves the corresponding inequalities.

Finally masks 4, 5, 6 and 7 each give union-closed families. The last one is a projection. At each fixed exterior trace let $n_u$ be the number of occupied $u$-subsets inside the $a$-point anchor for one of these masks. A missing $(u+1)$-set has at most one occupied immediate predecessor. Counting upward incidences gives
$$
 (a-u)n_u\le u n_{u+1}+\binom a{u+1}.
$$
Sum over $\binom{14-a}e$ exterior traces and the selected anchors. The [example test](status_examples.py) checks the 14,468 new rows independent of the degree cap.

Using 699,588 linear inequalities and the 7,874 inherited Gram blocks, the [integer replay](third/replay.txt) gives $m<729.826$. Discovery used Gurobi 14 with nine threads.

## Counting a common edge from above

For a member $B$ write $T_B=\{i\in B:B-i\in F\}$. The [fourth calculation](verify_overlap.py) takes $601\le m\le733$, which includes the entire remaining interval. It keeps the preceding rows and adds 303 [directions](fourth/directions.json) for the three sections and 4,131 [overlap inequalities](overlap.py).

Fix the ranks $a,b$ and intersection size $c$ of two members $A,B$. Write $R_{a,b,c}$ for the count of bases paired in a common distinguished direction, as above. There are two additional descriptions of this count.

* For $3\le a\le14$ and $4\le b\le14$, summing $|D_A\cap T_B|$ over the specified ordered pairs gives $R_{a,b-1,c}$. Delete the distinguished point from $B$ to obtain the bases. The intersection size stays fixed because the distinguished point lies outside $A$.
* For $4\le a\le b\le14$, summing $|T_A\cap T_B|$ gives $R_{a-1,b-1,c-1}$ when $c\ge1$. Here delete the distinguished point from both members.

In the first description set $x=|D_A\cap B|$, $y=\min(|T_B|,b-c)$. In the second take $x=|T_A|$, $y=\min(|T_B|,c)$ or interchange the two members. The count for each ordered pair is at most
$$
 \min(x,y)\le \min(x,k)+(y-k)_+
$$
for any nonnegative integer $k$. For the first description the generator tests integers strictly between zero and $b-c$, and for the second those strictly between zero and $c$. Sum the right side using Yentry for $|D_A\cap B|$ and the predecessor histograms for $|T_A|,|T_B|$, keeping the diagonal $A=B$. The [example check](overlap_examples.py) includes the predecessor histograms at ranks four through six in addition to those in the first test.

The [integer replay](fourth/replay.txt) for 704,022 linear inequalities and 7,874 inherited Gram blocks gives $m<682.508$. The odd ceiling is therefore 681. Discovery used Gurobi 14 with nine threads.

## Joint counts at the two ends of an edge

The [fifth calculation](verify_joint.py) takes $601\le m\le681$. It adds 144 [directions](fifth/directions.json) for the three sections and 13,125 [linear inequalities](joint.py). It uses no further restriction on the triple pattern.

For $3\le a,b\le14$, let $J_{abdt}$ count ordered pairs of members $(A,B)$ of ranks $a,b$ with $|D_A|=d$ and $|T_A|=t$. Its marginal in $d$ comes from Yentry and its marginal in $t$ from the predecessor counts, including the diagonal. At rank three, $t=0$. At all higher ranks we use the inherited local rank cap for $t$. If $N_{adt}$ counts possible first members with these statistics, then
$$
 2N_{adt}+\sum_{b=3}^{14}J_{abdt}=mN_{adt}.
$$
The two other choices for $B$ are the empty member and the top. For $a\ge7$ the right side already occurs in the refined grouping of union outputs. At smaller ranks bound it between $601N_{adt}$ and $681N_{adt}$.

Put $E_0(A)=D_A$, $E_1(A)=T_A$ and $E_X(A)=\bigcup_{i\in X}E_i(A)$ for nonempty $X\subseteq\{0,1\}$. The two sets in this union are disjoint. In the following sum take all ordered pairs of members of ranks $a,b$ and write $R_{pq}=\sum_c R_{p,q,c}$, with zero for an impossible rank. Then
$$
 \sum_{A,B}|E_X(A)\cap E_Y(B)|=\sum_{i\in X,\ j\in Y} R_{a-i,b-j}.
$$
For each common point, its presence in the two members specifies the unique pair $(i,j)$. Deleting that point wherever present gives two paired bases. Conversely, the bases, the marked point and $(i,j)$ recover both members.

For each $1\le k\le15$ let $L_k$ count the same ordered pairs with $|E_X(A)|\ge k$ and let $H_k$ count those with $|E_Y(B)|\ge k$. These are linear sums of $J_{abdt}$ and $J_{badt}$, respectively. We have
$$
 \sum_{i\in X,\ j\in Y}R_{a-i,b-j}
 \le\sum_{A,B}\min\{|E_X(A)|,|E_Y(B)|\}
 \le\sum_{k=1}^{15}\min\{L_k,H_k\}.
$$
Indeed the number passing both tests is at most the smaller of their two counts. The checker uses auxiliary variables bounded by both counts when at least one selection is $\{0,1\}$. These variables and the joint counts are at most $m^2$ and are scaled by $10^6$. The [example test](joint_examples.py) substitutes the actual row count in the size comparison on six smaller families.

The [integer replay](fifth/replay.txt) for 717,291 inequalities and 7,874 inherited Gram blocks gives $m<634$. This leaves the odd sizes 601 through 633. Discovery used Gurobi 14 with nine threads.

## One calculation above 929

This calculation gives a shorter route to the starting ceiling. Assume the [first nine reductions](../../fifteen/reductions/README.md#dependency-order), ending with the [six-pattern result](../../fifteen/reductions/six-patterns/README.md). They give $m\le1415$ and all six allowed triple patterns. Use the common system and the added inequalities through the joint counts with $l=931$, $h=1415$. The lower comparison for $J$ retains the weaker 601 in place of 931. Use the same [555 section directions](fifth/directions.json) as for the fifth calculation. The common system still uses the local rank caps and all structural inputs explained below.

* Use [recursive deletion](../../finite203/companions/Frankl-deletion.md) and [marked deletion](../../fifteen/reductions/marked-deletion/README.md) with the center, order and partner restrictions in the [dependency list](../../fifteen/reductions/README.md). Take the ambient-host and interior **inequalities** from [ambient deletion](../../fifteen/reductions/host-deletion/README.md) and [interior counts](../../fifteen/reductions/interior/README.md). Their proofs count members in a host and hold throughout the larger interval.
* Use the [intermediate-set inequalities](../../finite551/middle/README.md) and the common constraints through the [six-point rank calculation](../../finite551/sixranks/README.md). The size-dependent rows use the stated endpoints, including the minimum size after one deletion. A rank-count tangent at an integer $t$ uses $(N-t)(N-t-1)\ge0$ for every integer $N$, even outside the range of selected tangents. Any list of directions gives valid square inequalities.
* For the [face inequalities](../../finite551/middle/fib.py), fix the part of the trace off a face of dimension $k\le5$. When the exterior of the anchor is occupied, its full anchor trace occurs by closure. The constant term of each inequality is multiplied by this indicator. If the exterior is absent all terms vanish. Otherwise the family on the face is union-closed and may have support $d<k$, including zero. The [face check](check_subfaces.py) enumerates the nonzero ranks on a full support of each size $d$, sets ranks above $d$ to zero and checks **all** entries of [facets.json](../../finite551/middle/facets.json). The empty trace has coefficient zero. For the remaining face cuts, $s$ occupied singleton extensions above a base force all $\binom{s}{2}$ double extensions. Use $\binom{s}{2}\ge ts-\binom{t+1}{2}$ and sum over bases. The averaging factor for a rank $j$ on the face, with $b$ fixed points present in an anchor of size $a$, is $\binom{k}{j}/\binom{a}{j+b}$.

For the higher interval the checker increases the scale for counts of ordered pairs from $10^6$ to $3\cdot10^6$. This exceeds $1415^2$. In the positive-part test use the smaller of the coefficient bound and 15 times the new scale. For each divergence summand use ten times the new scale since $P\le m^2$, $M\le m^2$ and $P/M\le m$ when $M>0$. The old scales remain unchanged on the smaller intervals.

The [integer certificate](upper/replay.txt) has 717,291 inequalities and 7,874 inherited Gram blocks. Its bound for $m$ is negative, a contradiction on the entire interval. Thus $m\le929$ by oddness. Discovery used Gurobi 14 with five threads. This one check replaces the earlier size exclusions from 1,415 down to 929. It still needs the proofs of the common constraints and the independently verified input bounds.

## The interval from 601 through 633

The [last calculation](verify_final.py) starts after the joint-count certificate has given $m\le633$. It uses all six triple patterns together. We keep the counts, bounds and Gram matrices from that calculation and use [690 directions](sixth/directions.json) in the three-section matrices. The new comparisons use the input degrees and the number of edges in each direction of the family.

Take $l=601$ and $h=633$. The [short certificate](#closing-the-last-interval) uses only the next two sections in addition to the preceding calculations. We include a [second certificate](#a-second-certificate-for-the-last-interval) to show how further information about the inputs, their union and the column order affects the bound.

## Products within a section

At each point $i$ take the three families $F_0,F_1,F_2$ on the other fourteen points as above. Write $L=|F_1|$, $U=|F_2|$, $r=|F_0|$, $H=L-U-1=2\delta_i$ with $\delta_i=(m-1)/2-\deg(i)$. Write $D_*=\sum_i\delta_i$ and let $c_i$ be the indicator that $i$ is a center. The constant one is the rank-zero count of $F_1$. Write $c=\sum_i c_i=15-N_{14}$, where $N_a$ is the number of rank-$a$ members.

The [products](products.py) are computed by multiplying linear forms in the section rank counts, then summing over $i$. This is a linear combination of the section pair counts, since every product of two counts includes all ordered pairs with every possible intersection. The generator takes selected products from the following list. For example, $(r_i-5)(m-1-2\deg(i))\ge0$ uses both the minimum number of edges and the degree cap. For each $i$ the following forms are nonnegative.

* The two indicators $c_i,1-c_i$, $m-l$, $h-m$, $H$, $r-5$, $2D_*$, $2D_*-H$ and $2D_*-10c$.
* Counts in the three disjoint states of each rank, $3-N_3$, $68-N_4$, $15-N_{14}$ and $N_{14}-12$.
* In $F_1$ the local caps on ranks 3 through 13 use a host of size 14 if its top is present and 13 otherwise. In $F_1,F_2,F_0$ and $F_1\cup F_2$ use the immediate-predecessor inequality on the 14-point ground. Each family is union-closed.

Here $2D_*=\sum_{A\in F}(15-2|A|)-15$ and $N_a$ is the sum of the rank-$a$ count in $F_1$ and the rank-$(a-1)$ count in $F_2$. This expresses the global counts in each pair of sections. The coatom missing $i$ belongs to $F_1$ exactly when $i$ is not a center. Thus $c_i$ is the rank-zero count minus the rank-fourteen count of $F_1$. To see that $D_*\ge5c$, choose a leaf $y$ for each center $x$. The strict containments of the stable column order form disjoint stars. Every row containing $x$ and missing $y$ is a lower endpoint in direction $y$, by stability. No other row is such an endpoint. Each upper endpoint in direction $x$ is among these rows because its lower endpoint misses $x$ and hence misses $y$. Thus
$$
 \delta_y-\delta_x=r_y\ge r_x\ge5,\qquad
 \sum_{x\ {\rm center}}(r_x+2\delta_x)\le D_*.
$$
Indeed $\delta_x+\delta_y=2\delta_x+r_y$ and the chosen pairs are disjoint. The checker adds the last inequality. At each rank $a$ it also equates the total number of paired bases at centers to the number of marks that are centers. This is $3\binom{15}a\sum_{d=1}^{15-a}x_{309,a,d}$ in the [marked-interval notation](../../fifteen/reductions/marked-intervals/README.md#2-charging-the-loss-of-a-mark).

Finally, in the derivation of (1) the omission probability is actually $q+\delta_i/m$. This supplies a further term $\phi m\sum_i\delta_i b_i$ on the left, averaged over orders, where $b_i$ is the conditional bit entropy. Since $m b_i\ge2r_i\ln2$ and $\phi\ln2>28/25$, we may add
$$
 \frac{28}{25}\sum_i 2\delta_i r_i.
$$
The [example check](product_examples.py) compares all 1,444 products of section rank counts with direct counts on each of six families. It tests the count identities on these families without assuming strict failure.

## Retaining information about the order

The [additional comparisons](gains.py) keep three further terms in the proof of (1). Here $H_2$ is binary entropy in nats. Put $q_i=s_i/m$, where $s_i$ counts members missing $i$, and $U_i=m-s_i$.

**Loss when a point moves earlier.** For a particular order with $t$ bits left set $w=u_i-md$. Here $md$ counts the rows that force absence at the current bit. Thus $0\le w\le u_i=s_i-r_i$, and $\mathbb E w=L_1-L_t$ in the notation of (1). For any real $a$,
$$
 2r_i w\le2(s_i-w)w\le 2aw+\tfrac12(s_i-a)^2.
$$
The last gap is $2(w-(s_i-a)/2)^2$. In (1) we can therefore replace each $h(L_1-L_t)$ by
$$
 2a_t(L_1-L_t)+\frac1{30}\sum_i(s_i-a_t)^2.
$$
Use either the old penalty or this one with $a_t=b-2v_t$, where $b=300,308,316$ and $(v_2,\ldots,v_9)=(8,16,25,36,48,62,78,96)$. All squares are products of section counts with a constant term.

**The first bit.** The first point is uniform. At this position $b_i=H_2(q_i)\ge 2U_i\ln2/m$ by concavity. Thus, in addition to the deficit term above, add $(28/375)\sum_i 2\delta_i(U_i-r_i)$. This correction uses only the event that $i$ is first, of probability $1/15$. The first bit has $d=0$ since some member contains $i$. The first union bit also gives an exact scalar surplus
$$
 f(q_i)=H_2(q_i^2)-\phi q_i H_2(q_i).
$$
On $[1/2,1]$ we have
$$
 f(x)\ge \frac{3}{2000}-\frac3{125}(x-1/2).
$$
Indeed $f(1/2)>3/2000$, $f'(1/2)=\ln3-\phi\ln2>-3/125$ and $f''(1/2)=2\ln3-16/3+2\phi>0$. On $[1/2,3/5]$,
$$
 x(1-x)^2(1+x)^2 f'''(x)
  = \phi(2-x)(1+x)^2-4(1+x^2).
$$
The right side is concave and positive at both endpoints, so the tangent bound follows. Above $3/5$ the proposed lower bound is negative and the scalar inequality of Chase and Lovett gives $f\ge0$. The [rational check](check_values.py) verifies the endpoint estimates. Multiply the lower bound by $m^2$ and average over the first point. This gives $(27/2000)m^2-(3/1875)m\sum_i s_i$, another linear combination of section products.

**Early leaves.** For each center $x$ choose one leaf $y$ as above. When both are among the first $15-k$ points and $x$ precedes $y$, the conditional probability of forcing the absence of $y$ is at least $s_x/m$, because $y$ implies $x$. Here $d$ denotes the forced-omission probability at the position of $y$. The corresponding contribution $2r_y md$ is at least $(m+1)r_x\ge602r_x$. The chosen leaves are distinct. They lie outside the last $k$ positions and none is first on its event. Thus add
$$
 602\frac{(15-k)(14-k)}{2\cdot15\cdot14}
 \sum_{x\ {\rm center}}r_x
$$
inside the parenthesis on the left of (1). This bonus and the modified last-position bound share the earlier factor $(2-\phi)\ln2$. The exact sum before replacing either contribution by a lower bound is nonnegative. This justifies the same downward rounding when their combined lower bound is negative.

## Closing the last interval

Relative to the fifth calculation, the [last checker](verify_final.py) adds 135 section directions, 1,415 inequalities from section products and their consequences, and 56 comparisons using the position of a bit. The total is 718,897 linear inequalities and 7,874 Gram blocks.

Let $C(x)\le0$ be the sum of the linear forms with nonnegative integer multipliers and the negatives of the Gram forms evaluated on the supplied integer directions. Write
$$
 C(x)-10^{40}m=z_0+\sum_j z_jx_j .
$$
Every coordinate, including each scaled count, lies in $[0,1]$. It follows that
$$
 10^{40}m\le -z_0-\sum_j\min(z_j,0).
$$
The [integer replay](sixth/replay.txt) gives
$$
 10^{40}m\le 5019672650076743876521053608385014134768535 < 601\cdot10^{40}.
$$
This contradicts $m\ge601$ and completes the proof. The [combined replay](../../fifteen/replay.txt) checks that the seven intervals together exclude every possible odd size.

Both certificates for this interval use candidate multipliers from Gurobi 14 with six threads. We stopped the numerical searches before an optimum was established. The conclusions use only the integer comparisons. The supplied multipliers are nonnegative integers, while the components of vectors in the Gram forms may have either sign.

## A second certificate for the last interval

The [strengthened checker](verify_strengthened.py) uses the same interval and the same section directions. In addition it uses the 166 [star inequalities](stars.py) proved in the [second-leaf argument](stars.md) and the further counts and inequalities below. The short certificate is independent of these additions.

## Common directions at fixed intersection size

The [threshold inequalities](thresholds.py) keep both the input ranks and the size of their intersection. Take ordered pairs of distinct members $A,B$ of ranks $a,b$ with $|A\cap B|=h$. For a point $i$ put $u=1_{i\in A}$ and $v=1_{i\in B}$. The four regions $00,01,10,11$ have sizes $15-a-b+h,b-h,a-h,h$ respectively. In a fixed region of size $s$, count points that can be toggled at both inputs. Deleting $i$ wherever present gives the exact total
$$
 R_{a-u,b-v,h-uv}.
$$
Conversely adding $i$ back at the prescribed positions reconstructs the original pair. Simultaneous deletion leaves distinct bases when $u=v$ and $A\ne B$. When $u\ne v$ even identical bases reconstruct distinct inputs.

For each pair of members let $x,y$ be the numbers of directions in the region active at the first and second member, respectively. The common count is at most
$$
 \min(x,y)=\sum_{k=1}^s 1_{x\ge k}1_{y\ge k}.
$$
At each $k$ the sum of these products is at most the smaller of the two tail counts. For $u=0$ use the exact tail for $|D_A\setminus B|$ or $|D_A\cap B|$ according as $v=0$ or $1$. Both come from Yentry. For $u=1$ use the upper bound $|T_A|$. Exchange the two members for the second tail. Nonnegative auxiliary counts for the joint tails are bounded by each of the two resulting counts. We use the regions of size at least two for which both base ranks are at least three.

## Counting representations using the two inputs

Write $C=A\cup B$, $j=|C|$, $t=|T_C|$, and $d=|D_C|$. The [predecessor calculation](representations.py) groups outputs of rank $7\le j\le14$ by $t$, and the [extension calculation](extensions.py) groups outputs of rank $3\le j\le14$ by $d$. In either grouping let $M_a$ count incidences of an output $C$ in the group and a member $A\subseteq C$ of rank $a$. These are the predecessor histograms or Yentry counts already present. Let $P_{ab}$ count ordered representations of the outputs by input ranks $a,b$. Then $P_{ab}=P_{ba}$, $P_{aj}=M_a$ and $P_{ab}=0$ when $a+b<j$. The sum over $a,b$ is the output count in the group. Summing over groups instead gives the pair count with intersection $h=a+b-j$.

For every incidence $(A,C)$, the possible partners are members in $[C\setminus A,C]$. Their traces on $A$ form a union-closed family, with rank $r=a+b-j$ for a partner of size $b$. Thus for $3\le a,b<j$ and $r\ge0$ we have
$$
 P_{ab}\le\min\left\{\binom a{j-b},\operatorname{cap}(b,j)\right\} M_a,
 \qquad
 (a-r)P_{ab}\le rP_{a,b+1}+\binom a{r+1}M_a.
$$
The second estimate counts immediate predecessors and is used for $0<r<a-1$. The first uses the inherited cap on the number of rank-$b$ members in a host of size $j$.

For the grouping by $t$ write $P_{ab}(t)$ for the count. The possible partners of size $j-1$ correspond to $T_C\cap A$, so
$$
 (t+a-j)_+M_a\le P_{a,j-1}\le\min(t,a) M_a,
 \qquad P_{j-1,j-1}=t(t-1)M_j .
$$
In the last equality two immediate predecessors have union $C$ exactly when they differ. Also
$$
 \sum_t t P_{ab}(t)\ge K_{a-1,b,h}+K_{b-1,a,h}+R_{a-1,b-1,h-1},
$$
taking impossible terms to be zero. These three counts mark removable points of the union lying in $A\setminus B$, $B\setminus A$ and $A\cap B$ respectively. For example, removing the marked point of $A\setminus B$ from the first input gives a paired base of size $a-1$ and the unchanged second input of size $b$. In the intersection we require that both inputs allow deletion.

For the grouping by $d$ write $P_{ab}(d)$ for the count. The same marking of a point that cannot be adjoined to $C$ as in the original output grouping gives
$$
 \sum_d(15-j-d)P_{ab}(d)
 = (15-j)\binom{15}{a}\binom ah\binom{15-a}{b-h} Z(j,1,a,b,h).
$$
For each $k$ the sum over $d\ge k$ is at least the number of these input pairs with $|D_A\setminus B|\ge k$. The same holds with $A,B$ exchanged. Both follow from closure.

All new auxiliary counts are bounded by $m^2<10^6$ on the interval. On six explicit families the [threshold test](threshold_examples.py) computes actual restricted tails, and the tests for [predecessors](representation_examples.py) and [extensions](extension_examples.py) enumerate all ordered representations.

## Coupling successive positions

Here we charge the forced omissions in all fifteen positions. We use $\mathbb E_i$ for a uniform point. The notation $v_t$ below is local to this argument. Fix a point $i$. To define $v_t$, take a random order of the other fourteen points and expose the first $15-t$ of them. Let $v_t$ be the expected number of members on which the exposed bits force the absence of $i$. Then $v_1=u_i$, $v_{15}=0$ and $v_t$ is nonincreasing in $t$. Indeed exposing fewer points preserves every completion previously available. Averaging over $i$ gives $L_t$. Write
$$
 p_j=(v_j-v_{j+1})/u_i,\qquad 1\le j\le14.
$$
Here $u_i=s_i-r_i\ge1$ by strict failure. The $p_j$ form a probability distribution. The exact term inside the factor $(2-\phi)\ln2$ is bounded below by
$$
 B=\mathbb E_i 2r_i\sum_t v_t=\mathbb E_i\sum_j2jr_i u_i p_j .
$$

Choose an integer $k$ with $3\le k\le9$ and put $c=(h+1)/2$, so $s_i\le c+\delta_i$. Start with $2kQ/15$. For $j<k$ put $d=k-j$. For $b$ equal to $25(k-2)$, $32(k-2)$ or $40(k-2)$, take $a_d=\lfloor b/\sqrt d\rfloor$, $M=\max_d d a_d$ over $1\le d<k$. The adjustment for this position, before multiplying by $p_j$, satisfies
$$
 -2d r_i u_i\ge -2cd u_i+4d a_d u_i-2b^2-2M\delta_i-(k-1)\delta_i^2/2 .
$$
This follows from $r_i=s_i-u_i$, the square $(u_i-a_d-\delta_i/2)^2\ge0$ and $d a_d^2\le b^2$. Now $v_k=u_i\sum_{j\ge k}p_j$ and $u_i\le c-5+\delta_i$, so
$$
 \sum_{j<k}p_j\le 1-(v_k-\delta_i)/(c-5).
$$
Use this bound for the $-2b^2$ term and the bound one for the two remaining nonpositive terms. For $t>k$ use $2r_i v_t\ge10v_t$. For the early-leaf estimate, apply the earlier reasoning to $2(r_y-5)$ and use $r_y-5\ge r_x-5$.

Thus the [transition inequalities](transitions.py) replace the parenthesis in (1) by
$$
\begin{aligned}
 &\frac{2k}{15}Q+\sum_{j=1}^{k-1} (4d a_d-2cd)(L_j-L_{j+1})+10\sum_{t=k+1}^{14} L_t \\
 &\quad -2b^2\left(1-\frac{L_k-\mathbb E_i\delta_i}{c-5}\right)
 -2M\mathbb E_i\delta_i-\tfrac{k-1}2\mathbb E_i\delta_i^2 \\
 &\quad +602\frac{(15-k)(14-k)}{2\cdot15\cdot14}
       \sum_{x\ {\rm center}} (r_x-5).
\end{aligned}
$$
Here $d=k-j$ within the sum. The deficit and first-bit corrections outside the parenthesis are unchanged. As before a negative lower bound for $B$ is harmless because $B$ is nonnegative.

As an arithmetic cross-check, [transition_examples.py](transition_examples.py) takes each possible transition index $j$, choice of $k,b$, odd $m$ in the interval and integer deficit $\delta_i$ compatible with at least five edges. The difference between $2jr_i u_i$ and the proposed lower bound for this single transition is quadratic in $u_i=s_i-r_i$. After multiplication by $2(c-5)$ its leading coefficient is $4(c-5)(k-j)$. It suffices to test the two endpoints of $1+2\delta_i\le u_i\le s_i-5$ and, in the convex case, the two integers adjacent to the vertex if they are in range. The [record](transition_examples.txt) covers all 231,767,256 scalar choices in 3,243,146 evaluations. The early-leaf term is justified separately by the order argument.

## From the formulas to the integer rows

The [entropy test](entropy_examples.py) compares the generated rows to separate evaluations using counts on six explicit families. It computes degrees, edges and deficits directly, interpolates the logarithm at $1/m$, then compares each side after accounting for the scale of the divergence variables. The [output](entropy_examples.txt) covers 126 identities per family. These are exact identities even when the family is outside the interval and some deficits are negative. The hypotheses of the inequalities enter the proof above.

The strengthened calculation adds 10,052 threshold rows, 9,498 rows grouping representations by predecessors, 5,412 grouping them by extensions, 42 transition comparisons and 166 star inequalities. It uses 744,067 linear inequalities and the same 7,874 Gram blocks. The numerical search allowed a slack of $2\cdot10^{-8}$ in scaled one-sided inequalities. The [exact replay](strengthened/replay.txt) uses the original inequalities with zero slack and gives
$$
 10^{40}m\le 4172826511627053893585244104401597181113654 < 601\cdot10^{40}.
$$
Both contradictions depend on the assumed interval $601\le m\le633$. Neither numerical right side bounds the size of a counterexample on other grounds.

## Reproduction

~~~bash
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB check_subfaces.py | diff -u subfaces.txt -
python3 -IB direct.py | diff -u direct.txt -
python3 -IB examples.py | diff -u examples.txt -
python3 -IB status_examples.py | diff -u status_examples.txt -
python3 -IB overlap_examples.py | diff -u overlap_examples.txt -
python3 -IB joint_examples.py | diff -u joint_examples.txt -
python3 -IB star_examples.py | diff -u star_examples.txt -
python3 -IB product_examples.py | diff -u product_examples.txt -
python3 -IB entropy_examples.py | diff -u entropy_examples.txt -
python3 -IB check_values.py | diff -u check_values.txt -
python3 -IB threshold_examples.py | diff -u threshold_examples.txt -
python3 -IB representation_examples.py | diff -u representation_examples.txt -
python3 -IB extension_examples.py | diff -u extension_examples.txt -
python3 -IB transition_examples.py | diff -u transition_examples.txt -
tmp=$(mktemp -d)
g++ -O3 -std=c++20 -Wall -Wextra ../../finite551/fibres6/profiles.cpp -o "$tmp/profiles"
g++ -O3 -std=c++20 -Wall -Wextra ../../finite551/sixranks/rank6.cpp -o "$tmp/ranks"
"$tmp/profiles" > "$tmp/p"
"$tmp/ranks" > "$tmp/r"
python3 -IB verify_upper.py "$tmp/p" "$tmp/r" | diff -u upper/replay.txt -
python3 -IB verify.py "$tmp/p" "$tmp/r" | diff -u replay.txt -
python3 -IB verify_sections.py "$tmp/p" "$tmp/r" | diff -u second/replay.txt -
python3 -IB verify_status.py "$tmp/p" "$tmp/r" | diff -u third/replay.txt -
python3 -IB verify_overlap.py "$tmp/p" "$tmp/r" | diff -u fourth/replay.txt -
python3 -IB verify_joint.py "$tmp/p" "$tmp/r" | diff -u fifth/replay.txt -
python3 -IB verify_final.py "$tmp/p" "$tmp/r" | diff -u sixth/replay.txt -
python3 -IB verify_strengthened.py "$tmp/p" "$tmp/r" | diff -u strengthened/replay.txt -
~~~
