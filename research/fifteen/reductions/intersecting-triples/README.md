# When two triples intersect in a Frankl counterexample

Research draft for independent review, 13 December 2026

A strict counterexample is a finite union-closed family with nonempty union in which every point occurs in fewer than half the members. Count the empty member when present.

**Proposed results.** Suppose a counterexample exists on at most fifteen points. Minimize the number of members within this class and apply the stable normalization of the [center argument](../../../finite203/companions/Frankl-centers.md). For any two intersecting triples in that normalized minimum, let $B$ be their union and $E$ its complement in the ground. Then $E$ is a member, with the following additional restrictions.

| Intersection | Size of $E$ | Members containing $E$, at least | Family size, at least |
|---|---:|---:|---:|
| One point | 10 | 29 | **467** |
| Two points | 11 | 16 | **551** |

In particular a normalized minimum of size below 467 can have only disjoint triples. The [earlier list](../paths/README.md) of 17 triple patterns therefore reduces to six in this step, zero through five disjoint triples. The [disjoint-triples calculation](../disjoint-triples/README.md) then reduces six to four. This does not count the ways to complete a triple pattern to a family.

There is also a **ground-independent result**. For a pair of triples meeting in one point there are at least 29 members with the same exterior part, improving the previous 20. The assertion that this common exterior is all of $E$ uses the fifteen-point hypotheses.

## 1. A local restriction on the missing traces

Number support points from zero and encode a set by the sum of the corresponding powers of two. Use the names $P_2$ for masks $7,28$ and $D_2$ for masks $7,11$. Write
$$
 H_I=\{s\subseteq B:I\cup s\in\mathcal F\},\quad I\subseteq E.
$$
Let $h_s(I)$ be the membership indicator of trace $s$. A nonempty fibre is union-closed and stable under adjoining either triple. In particular it contains $B$. Write $o_I=h_B(I)$ for occupancy and $u_I=h_\varnothing(I)$ for purity. Let $G$ consist of the empty trace, both triples and their union.

The [four-singleton lemma](singletons.md), replayed by [the singleton check](singles.py), gives at least four different singleton traces each appearing in some pure fibre. Put $U=\bigcup_{I:u_I=1} I$. This is a member. Every trace from any fibre with $I\subseteq U$ occurs at $U$, by adjoining $U$. In particular $H_U$ contains at least four singletons. For $D_2$ this gives the entire cube.

For $P_2$, apply the following additional local checks. Each row says that for an occupied fibre $H$ avoiding all the listed masks,
$$
 \sum_{s\in H}\left(2\sum_{i\in s}w_i-\sum_i w_i\right)\ge0 .
$$
A yes in the third column means the inequality also holds for **every** impure fibre, even if it contains listed masks.

| Avoided masks | Weights in point order | Also all impure | Fibres checked |
|---|---|---|---:|
| 1, 3 | 0, 0, 1, 1, 1 | No | 428,627 |
| 1, 9 | 4, 6, 10, 5, 5 | Yes | 659,157 |
| 4, 5, 12 | 1, 1, 1, 1, 1 | Yes | 561,464 |

The program fibres.py checks all 808,154 occupied fibres, applying each test on its stated domain. Starting with the full trace, decide masks in decreasing order. Inclusion is allowed precisely when adjoining either triple and taking the union with any already included trace yields the mask itself or an already included trace. Every strict superset has a larger mask. Thus each admissible fibre occurs once. For $D_2$ the same enumeration gives 2,216.

Summing any one test over the entire family would contradict strict failure because its weights are nonnegative and not all zero. We can apply the last two tests to missing masks at $U$, since missing traces there must be missing at all pure fibres. We can apply all three to missing masks at $E$ if $E$ is pure.

If a singleton is missing at $U$, there are two cases up to symmetry.

* If it is private, take it to be mask 1. The second test and exchange of the other two private points force 9 and 17. Together with the other four singletons and triple 7 these generate every trace except possibly $1,3,5$. If $U=E$, the first test forces 3 as well.
* If it is the shared point 4, the third test forces at least one of 5 and 12. We may exchange the two private points of either triple. Thus a missing pair joining 4 to one side precludes a missing pair joining it to the opposite side. After exchanging sides if necessary, 5 and 6 occur. With the four other singletons and 28 this leaves only $4,12,20$ possibly absent.

This proves the 29 bound for any ground. When $U=E$ the two lists of possible omissions are $1,5$ and $4,12,20$ up to symmetry. In either case **every trace of size at least three occurs**. In particular all ground coatoms omitting a point of $B$ occur.

## 2. Inputs for the fifteen-point calculation

Use the [361-member lower bound](../../../finite401/README.md), [structural reductions](../../../finite203/companions/Frankl-four-certificates.md) and [path exclusions and upper bound](../paths/README.md). They give fifteen distinct nonzero columns, the empty set, the top, odd size $361\le m\le1519$, no singleton or pair, at least twelve 14-sets and at most five triples. Every other triple is disjoint from $B$, so at most three lie outside it. In the size calculation some rows retain the weaker lower bound 351.

For rank $b$ in $k$ points use $c(b,k)$ from the [deletion proof, Section 3](../../../finite203/companions/Frankl-deletion.md). The triple bound is $\lfloor k/2\rfloor$ for $k\ge4$ and one for $k=3$. The other initial values at $(4,5),(4,6),(4,7),(4,8),(5,7),(6,8)$ are respectively $4,6,9,11,13,25$. Use one on the diagonal and otherwise the floor of $k c(b,k-1)/(k-b)$. In a host $K$ of size $k>b$ the bound is
$$
 c(b,k-1)+(c(b,k)-c(b,k-1))1_{K\in\mathcal F}.
$$
If the host is absent, the union of all members in it is proper. The same rule holds on the pure exterior family. These caps and the earlier reductions are mathematical inputs.

## 3. Forcing the entire exterior to be pure

If $E$ is absent, then $U\ne E$. Mark one point $y\in E\setminus U$. Put $R=E\setminus\{y\}$ and $r=|R|$. **No member has trace exactly $\{y\}$ on $B\cup\{y\}$**, since such a member would be a pure exterior containing $y$. This is the only choice required. We do not enumerate $U$ or its size.

Here are the row rules for system.py. Average over permutations of $R$ and automorphisms of the unordered pair of triples, keeping $y$ fixed. For $I\subseteq R$ write $X(i,s)$ for the mean of membership of $I\cup s$, where $i=|I|$ and $s\subseteq B\cup\{y\}$. For a second mask $A\subseteq R$ of size $a$ with $|A\cap I|=h$, the variable $F(a,x,i,s,h)$ is the mean of the product with membership of $A\cup x$. The anchor trace $x$ is empty, $B$, or $B\cup\{y\}$. All indicators and products lie in $[0,1]$. The empty key represents one and impossible events are omitted.

* Force the known bottom traces in $G$ and the top. Use the forbidden ranks and triples and the missing trace $\{y\}$. Products reduce if either factor is fixed or one forces the other by adjoining a trace of $G$ at the same exterior. Exchange factors when both are anchors.
* Bound a joint probability above by each marginal and below by their sum minus one. Both rows force the union, so bound the joint probability by the product of the union with either original event whenever represented. The union also forces the full $B$ trace with the same status of $y$.
* At each exterior and each fixed status of $y$, impose trace stability, the linear fibre tests below and the immediate-predecessor bound. For a trace $s$ on $B$ it is $\sum_{j\in s}h_{s-j}\le (|s|-1)h_s+o_I$ for $|s|\ge1$. Two distinct predecessors force $s$. The program also uses the linear tests after multiplication by an anchor. The unconditional list uses every profile row. The marked list uses the first five plus the score tests.
* Use the host cap on every indicated rank. For $I$ fixed and host $I\cup s$, subtrace $v\subseteq s$ occurs in $\binom i{b-|v|}$ candidates of rank $b$. For a pure exterior host of size $a$ conditioned on a partner, its $t$-subsets meeting $I$ in $j$ have multiplicity $\binom hj\binom{a-h}{t-j}$. For each fixed anchor trace, a missing exterior set admits at most one present immediate predecessor by closure. Multiply this last bound by any partner indicator.
* For the pure anchor count, fix $I\subseteq J$ with $|J|=a+i-h$. There are $M=\binom ih$ possible $A$ with $A\cup I=J$. If $I\cup s$ occurs then each pure $A$ forces $J\cup s$. At most $L=\min(M,c(a,|J|))$ such $A$ occur. If $J$ itself is absent and $|J|>a$, use $\min(L,c(a,|J|-1))$ instead. This gives the two coefficients at $J$ in the row with multiplier $M$.
* Use the size interval, coatom and exterior triple counts and $1+2\deg(j)-m\le0$, all multiplied by each anchor, including the constant anchor. There are $\binom ah\binom{r-a}{i-h}$ partners of shape $(i,h)$ per trace. For the points in $A$ and $R\setminus A$ the summed incidence contributions per partner are $2h-a$ and $2(i-h)-(r-a)$. Points in $B\cup\{y\}$ are counted individually.

The profile rows are integer weights on trace counts in orbits ordered by smallest mask. Each weighted sum is at most zero. The program fibres.py verifies all of them on individual fibres. It checks the additional score rows in the form $dD\ge q|H|+b o+(v-b)u$, where $D=\sum_{s\in H}(w(s)-t)$. The weights and threshold are $(31,31,24,24),54$ for $D_2$ and $(25,25,41,25,25),69$ for $P_2$. The tuples $(d,q,b,v)$ are $(1,0,50,0),(7,4,342,-40),(3,8,90,-80)$ and $(1,0,69,0),(3,16,-145,-368)$ respectively. Empty fibres give zero. Multiplying by nonnegative indicators and averaging preserves the inequalities.

With the squares of Section 5 the first two certificates contradict the marked system. Thus $E$ is present. In particular $U=E$ and Section 1 applies to the entire projection.

## 4. Using the forced projection to bound the size

Return to the exterior $E$ itself, now of size $r=11$ or $10$, with no extra marked point. Use the upper endpoint $H=549$ for $D_2$ or $465$ for $P_2$ and lower endpoint $L=361$. In large.py the constraints at $E$ are the full cube for $D_2$. For $P_2$ let $\alpha$ be the indicator for the private case, chosen arbitrarily if all singletons occur. In each trace orbit of size $N$, let $a,d$ count the masks from $\{1,5\}$ and $\{4,12,20\}$ respectively. The orbit count at $E$ is at least $N-a\alpha-d(1-\alpha)$. All expressions are invariant under the chosen group.

**Counting the rows below a pure coatom.** Fix $A=E\setminus\{j\}$ and suppose $u_A=1$. Write $O$ for the number of occupied indices $I\subseteq A$ and $z=|H_A|$. Every member avoiding $j$ has its trace in $H_A$, by adjoining $A$. Thus
$$
 Oz\ \ge\ m-\deg(j)\ \ge\ (m+1)/2,\qquad O+t z\ge\sqrt{2t(m+1)} .
$$
For $t=1,\ldots,17$ lower bound the square root by its chord between $L,H$, rounding each endpoint down to a thousandth by integer square root. Multiply by $u_A$ before averaging. This only requires pair variables. The size factors on the chord are counts of all members multiplied by the same anchor.

**Other exterior constraints.** The basic system in core.py is the [path system, Section 3](../paths/README.md) with the present weights, two prescribed triples, at most three exterior triples, at least twelve coatoms and size in $[351,1519]$. Use the actual interval $[L,H]$ unconditionally and for the pure coatom above. The two anchor indicators are $u_A,o_A$. For clarity, the following details specify the remaining rules.

* Use the joint bounds, union implications, fixed entries, frequency rows, immediate-predecessor inequalities, local profile and score rows, host caps and pure anchor counts of Section 3. Multiply as applicable by a pure, occupied or impure anchor, or the complement of an anchor. The host cap with an anchor uses multiplicities $\binom hg\binom{i-h}{e-g}$ for an exterior subset of $I$ of size $e$ meeting $A$ in $g$. Among at least $r-3$ occupied exterior coatoms at most $i$ fail to contain $I$. The members of rank $b$ with a particular exterior $I$ lie inside $I\cup B$, so their number is at most $o_I c(b,i+|B|)$.
* When $A$ is pure, $H_I\subseteq H_A$ for every $I\subseteq A$. Among $i$-subsets of $A$, at most $c(i,a)$ are pure. Thus the count carrying trace $s$ is at most $c(i,a)h_s(A)$ plus the number of impure occupied indices. Summing over $s$ permits the latter indices to be charged $2^{|B|}-1$ times each because they lack the empty trace.
* For $J=A\cup I$ we have $u_A h_s(I)\le o_I h_s(J)$. On the right one may also use any of $u_I h_s(J),u_J h_s(I),u_J h_s(J)$ after adding $u_A(o_I-u_I)$. Indeed, when $I$ is pure and the left side is one, $J$ is pure too. For $J=A$ one also has
$$
 u_A h_s(I) + (o_A-u_A)h_s(A)
 \le o_I h_s(A)+(o_A-u_A).
$$
This follows separately for a pure, impure or empty anchor. These are the transport rows in large.py. For any $g\in G$ the immediate predecessors $s-j$ with $j\in s\cap g$ all force $s\cup g$. Thus the sum of their indicators is at most $(|s\cap g|-1)h_s+h_{s\cup g}$ when $|s\cap g|\ge2$. Also, for a fixed trace the exterior sets form a union-closed family. Its immediate-predecessor bound can be used after marking an anchor.

**Center losses on the exterior.** A point is a center when another column is strictly contained in its column. The number $c$ of exterior centers is $r-\sum_{|A|=r-1}o_A$, because a missing ground coatom is exactly the signature of a center. The [stable normalization and edge lemma](../../../finite203/companions/Frankl-centers.md) give disjoint pairs of a center and one chosen leaf with at least five more occurrences of the center. Every chosen leaf of an exterior center is exterior, since each support point occurs in a prescribed triple. Therefore
$$
 r+10c+\sum_{X\in\mathcal F}(2|X\cap E|-r)\le0.
$$
Multiply by each anchor as above. For a particular member with exterior $I$ let $A_I,D_I$ count present and absent exterior centers. Then $A_I+D_I\le3$ and $2D_I\le r-|I|$, since a missing center has its chosen leaf missing as well. By summing the degree tests separately over centers and other exterior points we get
$$
 c+\sum_X(A_I-D_I)\le0,\qquad
 r+9c+\sum_X(2|I|-r-A_I+D_I)\le0 .
$$
Here $I=X\cap E$. All terms count incidences with the missing coatom of the corresponding point and so use only pair variables.

**Recursive deletion.** Apply the [deletion argument, Sections 1–3](../../../finite203/companions/Frankl-deletion.md) to the pure exterior family, which contains both endpoints. Keep two steps. At each step delete a uniformly chosen point of the current ground and replace the ground by the union of all remaining pure sets inside it. For a path $p$ of ground sizes ending in $k$, let $M_p(a,b,h)$ be the probability of that path and of two prescribed subsets being pure after uniform relabeling, with sizes $a,b$ and intersection $h$. At the root this is the corresponding exterior pair probability. For $t=a+b-h<k$,
$$
 \binom{k-1}t M_p(a,b,h)=\sum_{j=t}^{k-1}\binom jt M_{pj}(a,b,h).
$$
Only allowable child sizes are summed. A pair survives exactly when the deleted point misses its union. If $j=k-1$, the deleted ground is itself pure, so the child single-membership probability is the parent probability of a member together with this ground. A pair spanning this child forces the ground and has its parent probability. These identifications, together with symmetry, diagonal entries and the fixed bottom and top, are implemented in child.py. Use ordinary joint bounds relative to the probability of the path, union implications, host caps with an anchor and its complement, and the squares below. No degree test inside a child family is assumed.

## 5. Squares and replay

For a ground of $r$ points and $\ell$ ordered disjoint pairs of distinct points $(v_j,w_j)$, put
$$
 f(I)=\prod_{j=1}^{\ell}(1_{v_j\in I}-1_{w_j\in I}).
$$
For each anchor type and rank take the sum of $f(I)$ times its indicator over all masks of that rank. Form the outer product of this vector, sum over pair choices, divide by $2^\ell$ and average over the relabeling. The result is positive semidefinite. Under deletion, also multiply by the path indicator and use the current ground size. No distributional independence between masks is needed.

For ranks $a,i$ and overlap $h$, the coefficient of the joint probability in the corresponding matrix entry is
$$
 \binom ra\binom ah\binom{r-a}{i-h}
 \sum_{j=0}^{\ell}(-1)^j\binom\ell j
 (h)_{\ell-j}(r-a-i+h)_{\ell-j}(a-h)_j(i-h)_j ,
$$
where $(x)_j$ is the falling factorial. A contributing pair joins the common part to the common complement or the two opposite differences. Only the second choice gives a minus sign. Each orientation gives the same product, accounting for the divisor. Taking any subset of ranks and anchor types preserves positivity.

Write all linear rows with sign $\le0$. The verifier adds nonnegative integer multiples of the rows and subtracts integer-vector quadratic forms of these matrices. The result must be nonpositive. For its constant $C$ and other coefficients $v$, however, $C+\sum\min(0,v)>0$ in every certificate, since variables lie in $[0,1]$. This is an exact contradiction.

| Test | Rows used | Matrices | Squares | Integer margin exceeds |
|---|---:|---:|---:|---:|
| $D_2$, missing exterior | 106,236 | 6 | 101 | $9\cdot10^{43}$ |
| $P_2$, missing exterior | 109,161 | 5 | 83 | $9\cdot10^{43}$ |
| $D_2$, through 549 | 131,555 | 113 | 383 | $9\cdot10^{43}$ |
| $P_2$, through 465 | 129,852 | 83 | 264 | $9\cdot10^{43}$ |

Oddness yields the claimed thresholds. From this directory, use Python 3.10 or later with assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
{ python3 -IB singles.py && python3 -IB fibres.py && python3 -IB check.py && python3 -IB audit.py; } | diff -u replay.txt -
~~~

The [replay log](replay.txt) includes a diagnostic on twelve explicit union closures with frequent points and a recursive check of the pair coefficients. The diagnostic exercises the local rows, omitting global rarity and size hypotheses. MOSEK was used to find certificates. No optimizer is needed for replay.

This AI-assisted calculation requires independent review, including the inherited results and the translation into inequalities. The cases of zero to three disjoint triples remain unresolved. Neither the unrestricted 401-member bound nor the sixteen-element bound follows yet.
