# A smaller linear error for the Frankl-complete four-set threshold

Research note · 14 December 2026 · Computer-assisted argument

**Claim.** With unused points allowed, set $F(n)$ equal to one plus the largest cardinality of a non-FC four-uniform family on $n$ points. Then

$$
 F(n)\le 1+\left\lfloor\frac{3n^2+3053n}{12}\right\rfloor
 =1+\left\lfloor\frac{n^2}{4}+\frac{3053}{12}n\right\rfloor .
$$

This improves the explicit upper coefficient in [Elijah Faviel, *The Frankl-complete threshold for four-sets*](https://github.com/efaviel/systems-theology/blob/eeab12481f51d258223f7377d1ee8067d3a4dbba/research/papers/frankl-four-set-threshold/main.tex), including his written refinement using [Christopher D. Long, *Frankl-completeness of linear set systems*, Theorem 2](https://hexagonmath.org/pdf/2612.01186v1). The latter refinement gives $7(8\cdot11289599+32)/12+48+432\cdot12288-1/4$ as the coefficient of $n$. The order of the error and the lower bound are unchanged.

An earlier version of this argument gave $1087/3$ in place of $3053/12$. Section 3 replaces its uniform link estimate of 421 with 236 by charging different traces at different rates. The resulting constraint (6) also applies to any union-closed counterexample, taking the family itself as the test. It imposes a local restriction on its four-sets. A [recursive extension](recursion.md) works with sets of different sizes. Neither result settles the unrestricted conjecture.

The proof uses Faviel's separator, leaf ordering and intersection graphs. It counts a missing top once per fibre, estimates the cost of common leaves by counting rows that can actually enter a slice, and charges only the excess over half the support in the final graphs. The finite inequalities have an integer replay in the accompanying files. This draft awaits independent review. The global argument is written mathematics and has not been formalized in Lean.

## 1. Endpoints and missing tops

Fix a non-FC family $G$ of four-sets. A test is a union-closed family of subsets of the ground set stable under union with every member of $G$. For point $i$ its balance is the number of rows containing $i$ minus the number omitting it. A family is FC if every finite union-closed extension containing it has a point of its support in at least half the rows. A non-FC witness gives a list of tests with strictly negative total balance at every point, by slicing the extension by its outside trace. Unused points may be relabelled to be absent from the witness. Conversely a nonzero nonnegative weighting with nonnegative weighted balance on all tests rules out such a witness. We also use this implication on subfamilies, since non-FC passes to subfamilies.

For direction $P$, count rows disjoint from $P$ whose union with $P$ is missing by $L(P)$, and rows containing $P$ whose deletion of $P$ is missing by $H(P)$. Pool counts over the list of tests. For singletons and pairs, $H(P)<L(P)$ by cancellation of the intermediate traces. Write $\ell_x=L(\{x\})$. For disjoint directions $H(P\cup Q)\le H(P)+H(Q)$ by deleting first $P$ then $Q$ and charging the first failure, injectively within each case.

For a triple $T$, let $S_T=\{x:T+x\in G\}$, $m_T=|S_T|$, and let $M(T)$ count nonempty fibres with missing top. A fibre fixes every coordinate outside $T$, and its top is the row containing all of $T$ with that fixed outside trace. In particular $L(T)\le M(T)$. Write $Q(T)=H(T)-L(T)$, equivalently the number of rows containing $T$ minus the number disjoint from $T$.

Two useful bounds are

$$
 m_T M(T)\le\sum_{x\in S_T}H(x)\le\sum_{x\in S_T}\ell_x\le 7H(T).
 \tag{1}
$$

For each leaf $x$, a missing top in a nonempty fibre must omit $x$, and adding $x$ makes it present by stability. This gives a distinct upper endpoint for $x$ per missing top. For the last inequality use the following exchange argument from Faviel. For disjoint petals $P_i$ outside a core $C$, with $C\cup P_i$ generators, each lower endpoint $X$ for $P_i$ gives $Y=X\cup C\cup P_i$ and the proper trace $X\cap C$. The row $Y\setminus C$ is absent, since union with $X$ would give the missing $X\cup P_i$. For a fixed petal the record recovers $X$. Two different petals with the same record would have input union $X\cup P_i$, also impossible. Thus $\sum L(P_i)\le(2^{|C|}-1)H(C)$. Use $C=T$ and singleton petals. In particular

$$
 Q(T)\ge (m_T/7-1)M(T). \tag{2}
$$

We will also use the exchange argument for a single partition $T=P\sqcup\{c\}$ with $|P|=2$, even though $T$ need not be a generator. If $X\cup T$ is present, the same argument charges an upper endpoint for $c$. Otherwise there are at most two inputs per missing top since $X$ avoids $P$. Hence

$$
 H(P)< L(P)\le H(c)+2M(T).
$$

Take $c$ minimizing $\ell_c$ on $T$. We obtain $H(T)\le 2\ell_c+2M(T)$. For $m_T\ge118$, (1) gives

$$
 \sum_{x\in S_T}\ell_x\le \frac{14m_T}{m_T-14}\ell_c <16\ell_c. \tag{3}
$$

At most 15 leaves fail to be strictly later than all of $T$ in decreasing $\ell$ order, counting ties as failures.

## 2. The finite inequalities

All numerical claims in this section are checked by `verify.py` with `certificates.json`. The indices below are zero-based certificate IDs. A mask represents its set of 1-bit positions. For a pattern $\mathcal A$ of triples on $v$ points let $s_w(B)$ be the sum of the balances in $B$ with point weights $w$. Every weight vector used is strictly positive.

**Robust inequalities.** For every union-closed $B$ on the pattern points, with no stability assumption, the certificates prove

$$
 s_w(B)\ge\sum_{T\in\mathcal A}\big(Q_B(T)-K M_B(T)\big). \tag{4}
$$

The table gives the minimum leaf count $m=7(K+1)$ on each triple that rules out the pattern. Indeed, slice the tests by all coordinates outside the pattern. The balances, $Q$ and $M$ add exactly. Now (2) contradicts strict negativity.

| ID | Triple masks | $m$ |
|---|---|---:|
| 0 | 11,13,14 | 73 |
| 1 | 19,22,25 | 73 |
| 2 | 35,38,56 | 118 |
| 3 | 7,11,28 | 73 |
| 4 | 7,25,50,196 | 73 |
| 5 | 7,25,50,100 | 73 |
| 6 | 7,25,26,100 | 73 |
| 7 | 7,25,44,50 | 73 |
| 8 | 7,11,52,88 | 73 |
| 9 | 7,11,52,56 | 73 |
| 11 | 7,35,76,152,304 | 73 |
| 17 | 7,11,19,35 | 42 |
| 18 | 7,25,97,385 | 73 |
| 19 | 131,133,152,224 | 73 |
| 20 | 67,69,88,104 | 73 |
| 21 | 67,69,73,112 | 73 |

**Common leaves.** Let $B$ be a test stable under the triples, and $R\supseteq B$ any family satisfying $X\cup T\in B$ for every $X\in R$, $T\in\mathcal A$, and $X\cup Y\in B$ for $X\in R,Y\in B$. The second kind of certificate proves

$$
 s_w(B)\ge |R\setminus B|. \tag{5}
$$

| ID | Triple masks | Description | Maximum common leaves $b$ |
|---|---|---|---:|
| 10 | 7,56,67,140,304 | Path 2,1,1,2 | 10 |
| 12 | 7,35,76,152,784 | Path 2,1,1,1 | 10 |
| 13 | 7,11,19 | Three triples through a pair | 11 |
| 14 | 7,25,97 | Three triples meeting only at their center | 11 |
| 15 | 7,25,98,388 | Claw | 10 |
| 16 | 7,28,35,88 | Path 2,1,2 | 10 |

Here is why (5) gives these bounds. Put $W=\sum w_i$. The verified weights satisfy $W\le b+1$ and $2W\le b+2$. Suppose $m\ge b+1$ leaves are common to the pattern. Consider only the four-sets joining each triple to each such leaf. On a test for these generators let $B_U$ denote the slice with leaf trace $U$, and $s_U=s_w(B_U)$. For nonempty $U$, $B=B_U$ is stable under the triples. Take $R$ to be $B$ together with all predecessor slices $B_{U-y}$ for $y\in U$. Stability and union closure give exactly the hypotheses for (5). A row outside $B$ occurs in at most one predecessor, because two copies would unite into $B$.

If $|U|\ge2$, we have
$$
 m s_U+W\sum_{y\in U}(|B_U|-|B_{U-y}|)\ge(m-W)|R\setminus B|\ge0.
$$
For a singleton $U$, write $A=B_\varnothing$. Every row score has absolute value at most $W$, so
$$
 m s_U+s_\varnothing+W(|B|-|A|)\ge (m+1)s_U-2W|A\setminus B|\ge0.
$$
Summing these inequalities gives nonnegative balance on every test with weights $mw_i$ on the pattern and $W$ on the leaves. This is impossible for a non-FC subfamily.

## 3. Heavy triples and the pair capacity

Write $\mathcal H_j=\{T:m_T\ge j\}$. For a point $v$ its link graph in a triple family has the edges $T-v$ for triples through $v$.

* In $\mathcal H_{42}$ at most three triples contain any given pair, by ID 17. This also follows from (6) since $a(42)=1/4$.
* In $\mathcal H_{73}$ every point has degree at most three. IDs 0 and 1 exclude a triangle and a three-edge path in a link, so a link is a disjoint union of stars. Four edges in such a graph have component sizes $4$, $1+1+1+1$, $2+1+1$, $2+2$ or $3+1$, excluded by IDs 17 through 21 respectively. Thus $|\mathcal H_{73}|\le n$.
* In $\mathcal H=\mathcal H_{118}$ each link is a single star or a matching. ID 2 also excludes two adjacent edges and a disjoint edge.

### A mixed bound for a pair link

Use the same tests and counts as in Section 1. Fix a pair $C$. Choose points $i$ outside $C$ with $m_i=m_{C+i}\ge14$. Also choose pairs $P$ disjoint from $C$ with $C\cup P\in G$. Give the singleton and pair petals nonnegative weights $t_i,t_P$ with total weight at most one through each outside point. Then
$$
 \sum_i t_i a(m_i)+\frac19\sum_P t_P <1,
 \qquad a(m)=\frac{m-14}{3m-14}. \tag{6}
$$
In particular three high degrees in the link restrict every other degree, even when the fourth is well below 42. The statement allows the petals to overlap.

For a singleton petal $i$, write $a=a(m_i)$, $z=(1-a)/2$ and $r=1-3a$. Count lower endpoints $X$ for $i$ with $Y=X\cup C\cup\{i\}$ present, giving each weight $a$ if its trace on $C$ is empty and $z$ for either singleton trace. Call the result $D_i$. A full trace cannot occur. We claim
$$
 D_i+(1+a)M(C+i)\ge
 z(L(i)-H(i))+rQ(C+i)+\frac r2(L(C)-H(C))+aL(C). \tag{7}
$$

Fix the trace outside $C+i$. Write $E,F,G',A$ for the four bits of row membership on the empty, first singleton, second singleton and full traces of $C$, with subscripts $-$ and $+$ according as $i$ is absent or present. Put $\Delta B=B_- - B_+$ for any bit pair. Using $Q=A_+-E_-$ on this fibre and $z-r/2=a$, the right side of (7) is
$$
 a(\Delta E+\Delta A)+z(\Delta F+\Delta G')
 +a\big(E_-(1-A_-)+E_+(1-A_+)\big).
$$
When $A_+=1$, the $\Delta A$ term pays for $E_-(1-A_-)$ and positive differences on the proper traces count towards $D_i$. When $A_+=0$, the terms at weight $a$ sum to $a(E_-+A_-+E_-(1-A_-))\le2a$. The others cost at most $2z$. A nonempty fibre contributes $1+a=2a+2z$ on the left, and an empty fibre gives zero throughout. This proves (7).

Now $r(m_i/7-1)=1+a$, so (2) and strict negativity of the balances give $D_i>aL(C)$. For a pair petal $P$ count every lower endpoint with weight $1/3$, giving $D_P=L(P)/3>L(C)/9$ by the reverse exchange $L(C)\le3H(P)$.

All these charges use the same upper endpoints $Y$ of $C$. For a fixed $Y$ and proper trace on $C$, the charging petals have a common point. Indeed each input is obtained from $Y$ by removing the petal and the missing part of $C$. If the petals had empty intersection, the union of the inputs would be the forbidden row obtained by adding the petal to any one input. Hence their total fractional weight is at most one.

For different traces, singleton and pair charges have different weights. To justify combining them, observe that **all petals charging the empty trace intersect every petal charging either singleton trace**. When there are empty-trace charges, if a petal charging a singleton trace were disjoint from the intersection of the empty-trace petals, uniting its input with all empty-trace inputs would give its forbidden row. Thus every singleton petal charging a singleton trace must belong to the intersection of the empty-trace petals.

* If a singleton petal charges the empty trace, every petal charging any trace contains that point. Each petal separately costs at most one over all three traces, since $a+2z=1$ and $3(1/3)=1$.
* Otherwise let $s$ be the total fractional weight charging the empty trace, all from pairs. On either singleton trace at most one singleton petal can charge, and its fractional weight is at most $1-s$ by the intersection property. Thus that trace costs at most $1/3+(1-s)/6$, since the total fractional weight is at most one and $z\le1/2$. Together with $s/3$ for the empty trace the cost is at most one.

The total is at most $H(C)<L(C)$. This proves (6), including the zero packing since $L(C)>0$.

### Counting light sets

Call a four-set light if it has no triple in $\mathcal H_{73}$. The link graph at $C$ has an edge $xy$ for each light $C+x+y$. Its maximum degree is at most 72. Delete all $k$ vertices of original degree $d_i\ge19$. Write $e$ for the remaining edge count.

Take two copies of the remaining vertex set, placing both orientations of every edge between the left and right copies. A maximum bipartite matching of size $q$ satisfies $2e\le18q$. Indeed, start at unmatched left vertices and follow alternating paths, using unmatched edges forward and matched edges back. The unreached left vertices and reached right vertices cover all edges and number exactly $q$, since no unmatched right vertex is reached and each matched edge contributes one end. Each vertex covers at most 18 edges.

Apply (6) with weight one for each deleted vertex and half per matched orientation of each remaining pair. Since $m_i\ge d_i$ and $a$ increases,
$$
 \sum_{i=1}^k a(d_i)+q/18<1,\qquad
 |E(\text{link})|\le\sum_{i=1}^k d_i+9q.
$$
As $a(19)>1/9$, we have $k\le8$ and $q\le17$. The maxima of the right-hand count under this numerical constraint are

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Maximum | 153 | 180 | 207 | 234 | 236 | 211 | 189 | 187 | 162 |

For reproducibility, start with $B_0(0)=0$ and all other entries infinite. Compute $B_{k+1}(s)=\min_{19\le d\le72}(B_k(s-d)+a(d))$. Retain $s+9q$ if $B_k(s)+q/18<1$. The table is exact for this relaxation. The list $(72,72,72,20)$ has price $2304/2323$, without implying a realizing non-FC family.

Consequently each pair belongs to at most **236** light four-sets. Give each light set capacity $1/236$. [Long's Theorem 2](../../generators/completeness/linear-frankl-completeness.tex) allows arbitrary intersections and forces FC at total capacity $7n/12$ when each pair load is at most one. Thus there are at most $1652n/12$ light sets.

The remaining sets without a triple of $\mathcal H$ cost at most $117(|\mathcal H_{73}|-|\mathcal H|)$, by summing leaf counts. It remains to count the four-sets containing a triple of $\mathcal H$.

## 4. Excess over half the support

Put $h=|\mathcal H|$. For each $x$ let $\mathcal A_x$ consist of triples $T\in\mathcal H$ with $x\in S_T$ and $\ell_x<\min_{y\in T}\ell_y$. Equation (3) bounds the ordering loss by $15h$. Put $p_x=|\{y:\ell_y>\ell_x\}|$, so $\sum p_x\le\binom n2$.

Every point of degree three in $\mathcal H$ determines a triple of triples of type 13 or 14. There are at most $h$ such points by the degree sum. For each such configuration, delete one of its triples from each $\mathcal A_x$ in which all three occur. This costs at most $11h$ altogether, by the common-leaf bounds. Each remaining family has point degrees at most two.

Make a multigraph for each remaining family. Its vertices are triples and each shared point gives one edge. The maximum degree is three and multiplicity is at most two. For $v$ vertices and $e$ edges the support size is $3v-e\le p_x$, so
$$
 v\le p_x/2+(e-v)/2.
$$
Peel vertices of degree zero or one until the remaining graph has minimum degree at least two or is empty. The quantity $e-v$ can only increase. In the remainder it equals half the number of vertices of degree three. Thus we need only charge **one quarter** per remaining degree-three vertex.

Partition the original $\mathcal H$ into $D$ (triples sharing a pair with another triple) and $J$ (all others). The link description at 118 shows that for a triple in $D$, both points of the shared pair can occur only in triples through that pair. Indeed, at either point the link has two adjacent edges and therefore is a single star. Thus the pair is unique, there are at most two partners through it, and all single intersections with that triple use its third point. There are at most two such neighbours. A triple in $J$ has at most two neighbours at each of its three points.

In each peeled graph a surviving $D$ vertex has a double edge, since without one its degree is at most one. A $J$ vertex has only single edges. Reading multiplicities on induced subgraphs is legitimate because point degrees are at most two, so every edge uses a different point and all remaining points of a vertex are private within the subgraph.

**Vertices from $J$.** A degree-three vertex from $J$ and its three neighbours form a claw. Indeed, one, two or three single edges among the neighbours give IDs 4, 5, 7. A double among them gives ID 6, with no further edge possible. Thus for each fixed center there are at most $2^3$ choices and at most ten common leaves per choice by ID 15. This contributes at most $20|J|$ after division by four.

**Vertices from $D$.** Start at a degree-three vertex $T\in D$, with double partner $T'$ and single neighbour $U$. In the following counts we choose just one continuation per occurrence if several are possible. A fixed ordered list of triples can occur at no more than ten distinct $x$, as justified below.

* If $U\in D$, continue across its double. This gives a path of multiplicities $2,1,2$. A closing edge would give ID 9. The path has ID 16.
* If $U\in J$, continue by a different single edge to $V$. If $V\in D$, take its double to $W$. Otherwise continue from $V$ by another single to $W$. This gives $2,1,1,2$ or $2,1,1,1$.

For clarity, the last walk cannot return to $T$ because $T$ is saturated. A return to $T'$ at $V$ or $W$ gives a triangle or four-cycle with a double, excluded by IDs 3, 8, 9. A return along the edge just used is disallowed. A chord $T'U$ or $T'V$ is excluded by the same short cycles. A chord $UW$ produces either a triangle with a double or a claw with an extra edge, already excluded. The remaining possible chord $T'W$ creates a five-cycle. With one double this is ID 11. With two doubles the four triples $T,T',W,V$ give an induced $2,1,2$ path. In the absence of chords the paths have IDs 10 and 12. In every allowed case at least one of IDs 10, 12, 16 occurs on the list, giving the asserted bound of ten common leaves.

Let $E$ be the number of single intersections in $\mathcal H$ between $D$ and $J$. There are at most $2|D|-E$ directed single intersections from $D$ to $D$. Each allows at most $2\cdot2$ choices for the two double partners. Their contribution after division by four is at most $10(2|D|-E)$.

For $U\in J$, let $d_i$ count its $D$ neighbours at point $i$ of its three points, and $a=\sum_i d_i$. Thus $0\le d_i\le2$, and $\sum_{U\in J}a=E$. The number of possible lists through $U$ in the second case is at most
$$
 g=2\sum_{i\ne j}d_i\big(2d_j+4(2-d_j)\big)
 \le \min(32a,16a+32).
$$
Here $T$ uses point $i$, there are at most two choices for $T'$, and $V$ uses a different point $j$. A $D$ choice for $V$ gives at most two partners. A $J$ choice gives at most four exits at its other two points. For the second bound use $\sum_{i\ne j}d_i(2-d_j)\le8$, since a multilinear expression on $[0,2]^3$ attains its maximum at a corner.

Including the claw contribution, $20+10g/4\le90+45a$ (use the first bound up to $a=2$ and the second thereafter). The total excess is therefore at most
$$
 10(2|D|-E)+90|J|+45E
 \le90(|D|+|J|)=90h,
$$
using $E\le2|D|$.

The four-sets containing a triple of $\mathcal H$ thus number at most
$$
 \tfrac12\binom n2+(15+11+90)h=\tfrac12\binom n2+116h.
$$
An incidence count is an upper bound even if some four-sets have multiple heavy triples. Adding the other two classes gives
$$
 |G|\le\frac{n(n-1)}4+\frac{1652}{12}n
      +117(|\mathcal H_{73}|-h)+116h
 \le\frac{n^2}{4}+\frac{3053}{12}n.
$$
Taking the integer part and adding one proves the claim.

## 5. How to check the finite evidence

Run `python3 link.py` for the fibre and link calculations and `python3 verify.py` with `certificates.json` in the same directory. The first script checks both endpoints of the affine inequality (7) on all 256 fibres and the entire link table. Only Python 3.10+ and its standard library are needed. The search used Gurobi. Replay uses integer arithmetic for the inequalities and rational arithmetic for the final coefficient. It also checks graph shapes, extra chords on the walks, and the neighbour counts. The script does not verify the general theorems invoked or the entire written proof.

Here are the elementary inequalities behind the replay. Write $u_X$ for membership in $B$.

* For (4), $f_{T,Z}$ is one if $Z\supseteq T$ is missing but some row has the same trace outside $T$. Its sum over $Z$ is $M_B(T)$. A step $X\to X\cup T=Z$ gives $u_X\le u_Z+f_{T,Z}$. If $X,Y$ can each reach $Z$ by such steps in a listed set of steps $P$, then $u_X+u_Y\le u_{X\cup Y}+u_Z+\sum_{(T,A)\in P} f_{T,A}$. With no failure, either selected input forces the target. With a failure, the bound follows from union closure. A shared step needs only one copy.
* For (5) use $r_X$ for membership in $R$ on rows containing no triple, and use $u_X$ elsewhere since $r_X=u_X$ there. Always $r_X\ge u_X$. If adjoining one or more pattern triples to $X$ gives $Z$, then $r_X\le u_Z$. When $Y$ can also reach $Z$ we have $r_X+u_Y\le u_{X\cup Y}+u_Z$. This follows from the defining properties of $R$. We can also use $u_X$ as the first input.
* For IDs 13 and 17 a small binary branching proof uses $1+u_{X\cup Y}\ge u_X+u_Y$ and the one-step constraints directly. ID 13 uses point weights $75/48$ on the pair, $50/48$ elsewhere. ID 17 uses $3$ on the pair and $3/2$ elsewhere, with $K=5$. Each branch fixes a bit to both of its possible values in its two children. Every leaf is certified by nonnegative combinations of the constraints and the bit bounds.

For the other IDs the data give the masks, a common-leaf flag, a denominator $d$, integer point-weight numerators, and nonnegative integer multipliers. The replay subtracts the certified combinations from the target after scaling by $d\cdot10^9$. It bounds the residual below by adding all negative coefficients, since each variable is a bit. It clears the remaining denominator 7 and checks the lower bound is strictly above $-10^9$. A negative target would be at most $-1/(7d)$, so this proves exact nonnegativity. The branching proofs use the same integrality principle with scale $10^8$ after clearing their denominators.
