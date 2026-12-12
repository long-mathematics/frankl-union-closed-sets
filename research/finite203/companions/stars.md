# How large can a star be on fifteen points?

Research note · 12 December 2026

Consider a strict counterexample on fifteen points after the usual normalization. Its family of distinct sets is closed under unions, contains the empty set and has odd size $m=2D+1$. Every point occurs at most $D$ times. The columns are distinct and the family is stable under upward compression. A leaf of a center $x$ is a point whose column is strictly contained in the column of $x$. Stability means any missing leaf can be added to any member containing its center.

**Proposed theorem.** Every center has at most **three leaves**. This holds at every family size, including families containing triples or four-element sets. In particular every maximal omission has at least eleven points. These statements concern the normalized order. Antichains remain possible, so the fifteen-point problem remains open.

The proof counts exterior incidences. For four leaves the exterior has ten points. Members avoiding the center will have a total shortfall of at most 152 relative to six exterior points per nonempty member. Members containing the center will contribute a surplus of at least 158 relative to four exterior points each. Both estimates hold without the new finite certificate calculations.

## Inputs and counting tools

Use the [normalization and directional argument](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/rank-entropy/rank.tex) with the [fourteen-point result](https://github.com/long-mathematics/frankl-union-closed-sets/tree/855edc6123cb7e6ece6f678cb31e49380284e1de/entropy/finite/fourteen) for smaller projections. In particular every direction has at least five full edges. A singleton or a pair is impossible by adjoining it to members avoiding its points. We use the local bounds from [Pulaj and Wood](https://arxiv.org/pdf/2301.01331) as in the [repository’s rank proof](https://github.com/long-mathematics/frankl-union-closed-sets/blob/855edc6123cb7e6ece6f678cb31e49380284e1de/research/finite159/proof.md). A strict counterexample has at most eleven four-sets on any eight points, thirteen five-sets on seven and twenty-five six-sets on eight. We also use the [three-set theorem of Pulaj, Corollaries 11 and 12](https://arxiv.org/pdf/1903.02317), which permits at most five triples on ten points. A bound $c$ on rank $j$ inside $v-1$ points gives $\lfloor vc/(v-j)\rfloor$ on $v$ points by summing over the point deletions.

In any union-closed family on $v$ points with rank counts $h_i$,
$$
(v-i)h_i\le {v\choose i+1}+i h_{i+1}.
$$
Count inclusions from present $i$-sets into all $(i+1)$-sets. An absent set admits at most one present immediate subset. This inequality applies even to a family with an empty rank zero.

Fix a center $x$ with exactly $s$ leaves. Call the remaining $14-s$ points the exterior. Let $\mathcal A$ be the members avoiding $x$. They avoid every leaf too. Write $P$ for the members $B$ in $\mathcal A$ for which $B\cup\{x\}$ is present and put $r=|P|\ge5$. Every such $B$ lifts with $x$ and each of the $2^s$ possible choices of leaves, so
$$
 |\mathcal A|\ge D+1> D\ge 2^s r.
$$
For $B\in P$ and $A\in\mathcal A$, union of $A$ with both ends of the edge over $B$ shows $A\cup B\in P$. In particular the exterior top belongs to $P$, by taking the union of all members of $\mathcal A$. Every exterior point occurs there because its column is not below $x$.

A fixed image under $A\mapsto A\cup B$ determines $A$ outside $B$. This gives the useful general restriction
$$
 |\mathcal A|\le 2^{|B|}r,\qquad |B|\ge s+1\quad(B\in P).
$$

## Five or more leaves

Here $s\ge5$ and the exterior fits inside nine points. Pad it with unused points up to nine if necessary. Write $a_i$ for the rank counts of $\mathcal A$. The local bounds and point deletions give
$$
 a_4\le19,\qquad a_5\le76,\qquad a_6\le75.
$$
The inclusion inequality yields $6a_3\le126+3a_4$, hence $a_3\le30$. The total number of exterior omissions in $\mathcal A$ is at most
$$
9+6\cdot30+5\cdot19+4\cdot76+3\cdot75+2\cdot36+9=894.
$$
These members contribute at least $9(D+1)-894$ exterior incidences. The distinct lifts over five edge bases contribute at least $5\cdot32\cdot6=960$ further incidences. This exceeds the total budget $9D$, excluding this case.

## Four leaves

Assume now that $s=4$. Write $f$ for the number of members containing $x$, so $80\le16r\le f\le D$. The exterior top has size ten.

### Members avoiding the center

For $a_i$ the rank counts of $\mathcal A$, we have $a_3\le5$, $a_4\le\lfloor10\cdot19/6\rfloor=31$, and $a_{10}=1$. Applying the inclusion inequality at ranks five, six and seven gives
$$
a_5\le42+a_6,\qquad a_6\le30+\tfrac32a_7,\qquad
a_7\le15+\tfrac73a_8.
$$
Hence $a_5-a_7-2a_8\le72+15/2-5a_8/6\le79.5$. The total shortfall from six points per nonempty member is an integer bounded by
$$
3a_3+2a_4+a_5-a_7-2a_8-3a_9-4a_{10}
\le 15+62+79.5-4=152.5.
$$
It is therefore at most 152. The $2D-f$ nonempty members of $\mathcal A$ contribute at least $6(2D-f)-152$ incidences. At least $V=D-36$ of them have size at least five. Write $\mathcal A_5$ for these members of size **at least** five.

### Members containing the center

For each of the sixteen subsets $S$ of the leaves, let $\mathcal H$ consist of the exterior parts of the rows containing $x$ and exactly the leaves in $S$. The family $\mathcal H$ is union-closed, contains $P$ and is preserved by union with any $A\in\mathcal A$. Write $u=|\mathcal H|$, let $h_j$ be its rank counts and put
$$
T=\sum_{C\in\mathcal H}(|C|-4).
$$
Each of the other fifteen traces has at least five members. Thus $u\le D-75$.

Choose $B\in\mathcal H$ of least size $b$. We have $b\ge2$. Indeed, if $B$ is a singleton, adjoining the corresponding full member injects all rows missing both $x$ and the exterior point into rows containing both, since every row missing $x$ lacks the leaves. This forces the sum of their degrees to be at least $m$. For $B$ empty the same injection with $x$ alone gives a contradiction.

We use the following count for any fixed $B\in\mathcal H$. The map $A\mapsto C=A\cup B$ on $\mathcal A_5$ has images of rank $j\ge5$ in $\mathcal H$, including the exterior top. For $b=|B|$, each image has at most
$$
p_b(j)=\sum_{i=0}^{\min(b,j-5)}{b\choose i}
$$
preimages since only points of $B$ can be deleted and at least five must remain. There are at least $V/2^b$ images. Here are the relevant bounds.

| $b$ | $p_b(5)$ | $p_b(6)$ | $p_b(7)$ | $p_b(8)$ | $p_b(9)$ | $p_b(10)$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 3 | 4 | 4 | 4 | 4 |
| 3 | 1 | 4 | 7 | 8 | 8 | 8 |
| 5 | 1 | 6 | 16 | 26 | 31 | 32 |

**Traces with $b\ge4$.** There are no negative contributions to $T$. The top and four other members of $P$ give at least $6+4=10$ since every edge base has size at least five. If $D\ge108$, we get at least twelve. Indeed if all bases have size at least six we get at least fourteen. Otherwise choose a size-five base in $P$ for the map above. Since $j-4\ge2p_5(j)/13$, we get $T\ge 2V/13\ge144/13>11$.

**Traces with $b=3$.** On the image, $j-4\ge 3p_3(j)/7$. Each row off the image costs at most one. Therefore
$$
T\ge3V/7-(u-V/8)=31V/56-u. \tag{1}
$$

**Traces with $b=2$.** On the image, $j-4\ge2p_2(j)/3$. The top has an extra $6-8/3=10/3$ available. Every row off the image costs at most two. Thus
$$
T\ge 2V/3+10/3-2(u-V/4)=7V/6+10/3-2u. \tag{2}
$$

### At most one exceptional trace

Call a trace exceptional if $b\in\{2,3\}$ and $T<12$. By (1) or (2), an exceptional trace satisfies
$$
u>31V/56-12.
$$
For (2) use $7V/12-13/3\ge31V/56-12$. Two such traces would together have more than $31(D-36)/28-24>D-70$ members, although the other fourteen traces need at least 70. Thus at most one trace is exceptional.

### Paying for the exceptional trace

If $D\le107$, substituting $u\le D-75$ into (1) and (2) gives $T\ge8$ by integrality. Both lower bounds decrease with $D$ and at 107 are strictly above seven. The sixteen traces then contribute at least $15\cdot10+8=158$ in total surplus.

Suppose $D\ge108$. We prove $T\ge-22$ for any exceptional trace. For larger $D$ it helps to count immediate subsets inside $\mathcal H$. The inclusion inequalities give
$$
8h_2\le120+2h_3,\quad 7h_3\le210+3h_4,\quad 6h_4\le252+4h_5.
$$
In particular $h_3\le48+2h_5/7$.

* For $b=3$ and $D\le135$, (1) gives $T\ge31(D-36)/56-D+75>-6$. For $D\ge136$, using $h_2=0$ yields
$$
T\ge -48+\tfrac57h_5+\sum_{j=6}^{10}(j-4)h_j
\ge-48+3V/7>-6.
$$
The second inequality follows by comparing the coefficients with $3p_3(j)/7$ on the image.

* For $b=2$ and $D\le160$, (2) gives $T\ge7(D-36)/6+10/3-2(D-75)\ge-22$. For $D\ge161$, use $2h_2+h_3\le30+3h_3/2\le102+3h_5/7$. Thus
$$
T\ge -102+\tfrac47h_5+\sum_{j=6}^{10}(j-4)h_j.
$$
Compare with $2p_2(j)/3$ on the image. At size five the shortfall is $2/21$ for at most $\binom83=56$ images containing $B$. The top contributes a surplus of $10/3$. The other coefficients suffice, so
$$
T\ge -102+2V/3-56\cdot2/21+10/3=-104+2V/3>-22.
$$

For $D\ge108$ the sixteen traces therefore contribute at least $15\cdot12-22=158$ in total surplus as well.

### Contradiction

Counting all exterior incidences gives at least
$$
6(2D-f)-152 + 4f+158=12D-2f+6\ge10D+6,
$$
but the ten exterior points together have degree at most $10D$. This eliminates four leaves without any upper bound on $m$.

## Verification and scope

Run `python3 -IB stars.py` to check the numerical bounds using exact fractions. The proof uses the normalization, edge and local-cap results cited above. No new rank certificates or overlap exclusions are needed. The argument was developed with AI assistance and requires independent mathematical review.
