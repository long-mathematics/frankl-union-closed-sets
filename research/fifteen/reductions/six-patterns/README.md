# Six possible triple patterns in a normalized minimum on fifteen points

Computer-assisted research draft for independent review, 13 December 2026

Assume a strict Frankl counterexample exists on at most fifteen points. Minimize the number of members within that class, then use the stable normalization of the [center argument](../../../finite203/companions/Frankl-centers.md). Let $m$ be its size, counting the empty set, and let $N_j$ be the number of members of size $j$.

**Claim.** This normalized minimum has at most **1,415 members**. If this normalized minimum contains three triples, they must be pairwise disjoint. If it contains no triples, it must have at least six four-sets. The following six patterns remain up to relabeling.

| Triple layer | Necessary odd size range | Four-set bounds |
|---|---|---|
| Empty | 461–1,379 | 6–67 |
| One triple | 461–1,415 | At most 67 |
| Two disjoint triples | 461–1,415 | At most 68 |
| Two triples sharing one point | 683–1,415 | At most 68 |
| Two triples sharing two points | 881–1,415 | At most 68 |
| Three disjoint triples | 461–1,415 | At most 68 |

The [eight-pattern argument](../eight-patterns/README.md) supplies the previous upper bounds and list. The [461-set proof](../../../finite501/stages/461/README.md) and [intersecting-triples argument](../intersecting-triples/README.md) supply the initial lower size bounds. Section 3 gives the stronger bounds for intersecting pairs. These are necessary conditions. No row represents a known counterexample.

## 1. Two patterns excluded over their entire size ranges

The two remaining three-triple configurations with an intersection consist of a pair and one isolated triple $T$. On the support $B$ of the pair, encode sets by bit masks with the first bit of value one. Use the name $D_2$ for masks 7 and 11 and $P_2$ for masks 7 and 28. Put $R=V\setminus(B\cup T)$ on the fifteen-point ground $V$. The system in `extra.py` combines the [local fibre inequalities](../nine-patterns/README.md) with the [coupling to recursive deletion](../eight-patterns/README.md). Here are the details of the combination.

Write $x_Y$ for the membership indicator. Average over all permutations preserving the two triples on $B$ as an unordered pair, and independently over all permutations of $T$ and of $R$. Denote the resulting means of $x_A$ and $x_A x_Y$ by $X(A)$ and $Q(A,Y)$. To classify an ordered pair, keep its two masks on $B$ up to one simultaneous permutation, and on each other part keep both sizes and the intersection size. This determines all four Venn region sizes in that part. Identify a simultaneous exchange of the two arguments. The verifier checks the orbit representatives on $B$ by generating all support permutations.

Fix the empty set, the top and all unions of the three triples as present. Exclude every other set of size at most three. Over the exterior $V\setminus B$ the intersecting-triples result forces the full cube for $D_2$. For $P_2$ it forces at least 29 traces including the empty trace and every trace of size at least three. In particular every coatom missing a point of $B$ is present. Over some exterior containing $B$ all eight traces on $T$ occur by the [singleton argument](../disjoint-triples/README.md). Require this separately for each trace by summing over all subsets of $R$.

Use the following global bounds before averaging.

* For $D_2$ use $551\le m\le1499$, and for $P_2$ use $467\le m\le1499$. In both cases $N_4\le68$, $N_{14}\ge12$ and $2d_i-m\le-1$ at each point of degree $d_i$.
* Every center has a distinct chosen leaf in $R$. Indeed, a leaf in any triple would have its superior in that triple, contrary to the singleton trace on that triple. For each center, at least five rows contain it without its chosen leaf, from the five edges in that direction. Thus
$$
 |R|+10(15-N_{14})+\sum_{Y\in\mathcal F}(2|Y\cap R|-|R|)\le0.
$$
* In a member $Y$, the number of missing centers in $B\cup T$ is at most $|R\setminus Y|$, since their leaves are missing. With $I=(B\cup T)\setminus Y$, this gives $(|I|-|R\setminus Y|)x_Y\le\sum_{i\in I}x_{V\setminus\{i\}}$.

For each prescribed triple $g$, $x_Y\le x_{Y\cup g}$. For fixed exterior off $B$ or $T$ the occupied trace families are union-closed and stable under joining the prescribed generators of that component. The verifier enumerates these fibres by deciding masks from largest to smallest starting with the full mask. At each step all strict unions with earlier traces or generators have already been decided. Every score used is checked to have nonpositive sum on every such fibre, and the empty fibre contributes zero. The counts are 2,216 fibres with 26 score tests for $D_2$, 808,154 with 21 for $P_2$, and 90 with five for $T$.

### Ranks inside a fixed host

Apply the local bounds $c(b,k)$ of [recursive deletion, §3](../../../finite203/companions/Frankl-deletion.md) within selected $k$-sets $Y$ before averaging. The number of rank-$b$ members inside $Y$, for $b<k$, is at most
$$
 c(b,k-1)+(c(b,k)-c(b,k-1))x_Y.
$$
When $Y$ is absent all contained members together miss a point. The initial caps and the one-point averaging recurrence are in `upper/limits.py`. These bounds are used within individual orbits of hosts, in addition to the symmetric rank calculation.

Two distinct immediate predecessors of $Y$ force $Y$. For $k\ge5$ this gives $\sum_{j\in Y} x_{Y-j}\le1+(k-1)x_Y$. For a prescribed triple $g$ put $v=g\cap Y$. If $|v|\ge2$, we can also use
$$
 \sum_{j\in v} x_{Y-j}\le (|v|-1)x_Y+x_{Y\cup g}.
$$
Even one of the indicated predecessors forces $Y\cup g$. Two force both members on the right.

### Conditioning and coupling

Multiply the inequalities above separately by $x_A$ and $1-x_A$ for selected anchors $A$. Include the unconditioned inequalities, the elementary joint probability bounds, and the comparisons from forcing the union of $A$ and $Y$ while retaining either argument. In a fibre on a present anchor of size $a$, the trace counts $n_j$ satisfy $(a-j)n_j\le jn_{j+1}+\binom a{j+1}n_a$ for $1\le j<a$ by counting immediate predecessors. Multiply by $x_A$ before averaging. Using only selected representatives weakens the test.

The anchors cover unfixed four-sets, sets of size at least thirteen and sets lying entirely in $R$. For ranks $a=0,3,4$ use the double count
$$
 \sum_{A} o_A\sum_{|Y|=b,\ |Y\cap A|=h}Q(A,Y)
 =\binom{15}{a}\binom{a}{h}\binom{15-a}{b-h}P(a,b,h),
$$
where $P$ is the rank-pair probability after averaging over all permutations of $V$. The left side uses one representative per orbit not fixed absent with orbit size $o_A$, including all forced four-sets. Both sides count ordered pairs of members. The verifier checks orbit coverage directly. Set $P(3,3,h)=0$ for the impossible positive proper intersection size $h$.

The rank system is the linear part of the [extension and partner calculation](../extension-partners/README.md) at minimum rank three with the stated size interval. It includes the [marked deletion](../marked-deletion/README.md) and [marked interval](../marked-intervals/README.md) rows, the deficit constraints and both counts of partners at an extension. These constraints concern the same family as the block calculation. No semidefinite inequalities are needed for the two exclusions.

All rows have right hand side zero. Sum the indicated nonnegative integer multiples and substitute fixed entries. Add the negative coefficients of all remaining variables to the constant, a valid lower bound since each variable lies in the unit interval. Both resulting lower bounds are positive.

| Pair with $T$ | Anchors | Rows | Positive multipliers | Integer lower bound |
|---|---:|---:|---:|---:|
| $D_2$ | 38 | 896,552 | 806,589 | 999,999,853,376,349,112 |
| $P_2$ | 41 | 1,103,722 | 1,016,816 | 999,999,943,136,655,781 |

## 2. Six four-sets when there is no triple

Apply the extension and partner system at minimum permitted rank four on $425\le m\le1379$. Here are 3,880 additional integer inequalities, generated by diags.py. The first two paragraphs below concern extensions of a member. The last also tracks the parts of other members that lie inside it.

Fix a present $a$-set $A$, $4\le a<15$. Let $T=\{i\notin A:A+i\in\mathcal F\}$ and $U=V\setminus(A\cup T)$. Write $d=|T|$, $u=|U|$ and $r=d+u$. Let $V_{i,t}$ count present supersets of $A$ with $i$ new points from $U$ and $t$ from $T$. Let $Y_{i,t,j}$ allow any row with those same counts and $j$ points of $A$. In particular $V_{0,t}=\binom dt$ and $V_{1,0}=0$. Average all bounds with the indicator of $A$ present and $|T|=d$ over uniform $a$-sets. Before averaging the following facts hold.

* At fixed trace on $T$, every $(i+1)$-subset of $U$ hosts at most one present $i$-trace unless that larger trace occurs. Hence $(u-i)V_{i,t}\le iV_{i+1,t}+\binom dt\binom u{i+1}$ for $1\le i<u$.
* On $U$ join $x,y$ if $A+x+y$ occurs. Each pair of incident edges forces the member obtained by adding its three vertices to $A$. A triple accounts for at most three such pairs. Summing $\binom{v}{2}\ge kv-\binom{k+1}{2}$ over vertex degrees $v$ gives $2kV_{2,0}\le u\binom{k+1}{2}+3V_{3,0}$ for every positive integer $k$. The checker uses $1\le k<u$.
* For each $e\in T$, let $c_e$ count the single additions possible above $A+e$. All of $T\setminus\{e\}$ are among them. All unions of the remaining $c_e+1-d$ additions occur. Thus $V_{i,1}\ge\sum_{e\in T}\binom{c_e+1-d}{i}$ for $2\le i\le u$. Different choices of $e$ give different traces.
* Write $C(b,n)$ for the inherited bound on the number of $b$-sets in a host of size $n$, given by cap in limits.py. For every $x$-subset $D\subseteq U$ consider the host $A\cup T\cup D$, of size $n=a+d+x$. If it is absent, its contained members have union of size at most $n-1$. Summing the two possible caps for $4\le b\le\min(8,n-1)$ gives
$$
 \sum_{i,t}\binom{u-i}{x-i}Y_{i,t,b-i-t}
 \le \binom ux C(b,n-1) + [C(b,n)-C(b,n-1)]V_{x,d}.
$$
  Similarly every host $A\cup D$ with $D$ a $t$-subset of $T$ is present. Summing their caps gives $\sum_j\binom{d-j}{t-j}Y_{0,j,b-j}\le\binom dt C(b,a+t)$ in the tested ranges. Out-of-range terms are zero.

In the earlier notation, $H(d)$ is the probability of the conditioning event and $E(d,c)$ includes a uniformly chosen outside point which is a single addition with $c$ further additions. Thus the averaged sum over $e$ uses $rE(d,c)$. For $i>0$, the extension counts use $\binom r{i+t}$ times the corresponding probability from intervals.py, with the special diagonal variable from gaps.py for $(2,0)$. For $j<a$ the other nonempty rows use the joint probability in lifted.py times $\binom ui\binom dt\binom aj$. The auxiliary audit evaluates all the new inequalities on two explicit union closures at each of minimum ranks three and four.

The objective is $-N_4=-1365X_4$, where $X_4$ is the average membership probability of a four-set. The certificate combines 177,956 integer inequalities and 4,010 positive semidefinite blocks. From the sum of nonnegative multiples of inequalities subtract integer quadratic forms in the blocks. The resulting expression $q$ is nonpositive. If $q+s^2N_4=c_0+\sum c_i y_i$ at scale $s>0$, then
$$
 N_4\ge\frac{c_0+\sum_i\min(0,c_i)}{s^2}>5.59.
$$
The exact fraction is in the replay. Integrality gives $N_4\ge6$. This calculation does not require the earlier minimum-five exclusion.

### 2.1. Upper bound on the size with any of the six patterns

The same inequalities work with lower nonempty rank three. Include $b=3$ in both host tests, where the inherited cap for $n\ge4$ is $\lfloor n/2\rfloor$, and include $a=3$ among the anchors. This gives 5,569 additional inequalities. Once the pair exclusions in §1 have been checked, we may use $455X_3\le3$. Start from the earlier upper bound of 1,499. On the single interval $1425\le m\le1499$ combine 318,328 linear inequalities and 7,850 positive semidefinite blocks by the same procedure. The objective is now $m=2+\sum_{a=3}^{14}\binom{15}{a}X_a$.

If the resulting nonpositive expression $q$ satisfies $q-s^2m=c_0+\sum c_i y_i$, the upper bound is
$$
 m\le-\frac{c_0+\sum_i\min(0,c_i)}{s^2}<1451.43 .
$$
See upper/verifyhigh.py for the exact rational value. This gives the intermediate odd upper bound 1,451.

### 2.2. Conditioning the rank bounds on the individual extensions

Use the same $A,T,U$ and $Y_{i,t,j}$ as above. For a fixed present anchor the sum of $Y_{i,t,j}$ over $i+t+j=b$ equals $N_b$. Hence all the following bounds hold before averaging within each extension count.

* Use $N_3\le3$, $N_4\le68$, $N_{14}\ge12$ and $\sum_b(15-2b)N_b\ge15+10(15-N_{14})$. For the last bound count one unit of deficit at each point, with ten more for each distinct matched leaf as in §1.
* When $a=3$, weight each other triple meeting $A$ by two and each disjoint triple by one. Their total weight is at most two by the six patterns. For a fixed trace outside $A$ let $n_j$ count its lifts meeting $A$ in $j$ points. Then $n_1\le n_2+n_3$ and $2n_1\le n_2+3n_3$. Indeed if any singleton occurs then $n_3=1$ by adjoining $A$, and pairs of singletons force at least $\binom{n_1}2$ doubletons. Sum at fixed $i,t$.

Now consider all hosts $D$ with pattern $(i,t,j)$ in $U,T,A$ respectively and size $v=i+t+j\ge4$. When $j<a$ use the immediate predecessor bound $1+(v-1)x_D$ from §1. When $j=a$, every present predecessor obtained by dropping an element of $A$ forces $D$ by union with $A$. Dropping a point $e$ of $T$ works as well, by union with $A+e$. This bounds the respective predecessor counts by $j x_D$ and $t x_D$. Summing over hosts weights each predecessor by the number of ways to restore the missing position in its part.

Apply the two host caps of §1 to selected ranks $3\le b\le\min(5,v-2)$, with $v\le9$ for $b=5$. The case $j=a,t=d$ is already covered in §2. A member of pattern $(h,e,l)$ is counted in
$$
 \binom{u-h}{i-h}\binom{d-e}{t-e}\binom{a-l}{j-l}
$$
such hosts. The number of present hosts is $Y_{i,t,j}$, so the summed bound uses the same variables. Invalid choices contribute zero.

These tests add 33,581 inequalities in upper/bands.py. On the single interval $1251\le m\le1451$, upper/verifyband.py combines 351,909 inequalities and 7,850 blocks with the same objective and residual calculation as §2.1. The exact bound is below 1,441.36, giving the intermediate odd ceiling 1,441.

### 2.3. Swaps and the joint distribution of both degrees

We now retain both immediate additions and immediate predecessors. Write $d_A$ for the number of additions leading to members, even for a missing $A$, and $t_A$ for the number of immediate predecessors present. For uniform $A$ of size $3\le a<15$ write $H_a(d)$ for the probability of membership and $d_A=d$, and $P_a(d,t)$ for the further restriction $t_A=t$. Put $r=15-a$.

For uniform $x\notin A$ let $F(d,c,t)$ be the joint probability that both $A$ and $A+x$ occur, $d_A=d$, $d_{A+x}=c$ and $t_{A+x}=t$. Union closure gives $c\ge d-1$. Thus $\sum_t F(d,c,t)=E(d,c)$ and $(a+1)\sum_d F(d,c,t)=tP_{a+1}(c,t)$ by reversing the edge.

For uniform $i\in A$ let $D=A-i$. Track the event $A$ present, $d_A=d$, $d_D=e$, according as $D$ is present or missing. Write $G(e,d)$ and $W(e,d)$ for these two probabilities. The first is the previous rank's edge probability, zero when $a=3$. We have $1\le e\le d+1$, since $D+i=A$ and any other addition at $D$ gives one at $A$ by union. Summing $G+W$ over $e$ gives $H_a(d)$. Also $(r+1)\sum_d W(e,d)$ is $e$ times the probability that a uniform $(a-1)$-set is absent with $e$ additions.

Write $\bar Y_{0,j,a-1}$ for the expected count of §2 multiplied inside the expectation by the indicator of $A$ present with $d_A=d$. For $1\le j\le d$,
$$
 a\sum_e\binom{e-1}j (G(e,d)+W(e,d))\le\bar Y_{0,j,a-1}.
$$
Indeed, joining $j$ additions at $D$ other than $i$ gives a member counted on the right. For $j=1$ this is equality, and the same count equals $r\sum_{c,t}(t-1)F(d,c,t)$ by counting predecessors of $A+x$ other than $A$. If we count only present $D$, there can be at most $C(a-1,a)$ choices of $i$ per $x$. This bounds the sum with $G$ alone by the latter expression with $t-1$ replaced by $\min(t-1,C(a-1,a))$ when $a>3$. For $j\ge2$, each $A\cup J$ with $J\subseteq T$, $|J|=j$, already has $j$ predecessors obtained by deleting from $J$. Hence
$$
 \bar Y_{0,j,a-1}\le\binom dj [C(a+j-1,a+j)-j]H_a(d).
$$
These tests give 3,121 rows in upper/swaps.py. The new probabilities $F,W$ use tags 325 and 326.

For the quadratic tests let $A$ range over **all** $a$-sets. Use coordinates $Z_{b,h}(A)$ counting members of rank $b<15$ meeting $A$ in $h$ points. Include the constant $Z_{0,0}$. Append the indicators for $A$ present with each value of $d_A$, and for $a>3$ append the indicators for $A$ present with each value of $t_A$. The sum of outer products over $A$ is positive semidefinite. Its entry at $(b,h),(c,j)$ is
$$
 \binom{15}a\binom ah\binom r{b-h}
 \sum_{u,v}\binom hu\binom{a-h}{j-u}\binom{b-h}v\binom{r-b+h}{c-j-v} X_{b,c,u+v},
$$
where $X$ is the membership probability of both sets of a uniform pair with the indicated ranks and intersection. Here $u,v$ count common points inside and outside $A$.

For a $d$ indicator the cross entry with $Z_{b,h}$ is $\binom{15}a\sum_i\bar Y_{i,b-h-i,h}$. For a $t$ indicator it is $\binom{15}a\binom ah\binom r{b-h}$ times the joint pair probability with predecessor count $t$ at $A$ from upper/bridge.py. For the empty row or $B=A$ the latter probability is just the indicator mean. Within each indicator group the events are disjoint. Between groups use $\binom{15}aP_a(d,t)$. The verifier upper/enrich.py expands the negatives of 109 integer quadratic forms in these matrices. Each is nonpositive independently of how its vector was found.

Finally upper/verifyjoint.py combines 355,139 linear inequalities and 7,850 semidefinite blocks on $1379\le m\le1441$. The exact upper bound from §2.1's residual calculation is below $1435.44$. By oddness, **1,435** is an upper bound for the normalized minimum within the class on at most fifteen points. The argument gives no such ceiling for arbitrary larger counterexamples.

### 2.4. Looking inside the rows that meet an anchor

Fix a present anchor $A$ of size $a$ and use $T,U$ from §2. For a fixed exterior $D\subseteq T\cup U$, the traces on $A$ form a union-closed family. Whenever this family is nonempty it contains $A$ itself, since $A$ can be adjoined. Write $n_j$ for the number of traces of size $j$, so $n_a$ records occupancy.

Fix $k$ free positions in $A$ and fix a further $b$ positions present, setting all others absent. The traces in this face, after dropping the fixed positions, are union-closed, possibly empty. If their rank counts are $z_j$, consider an inequality $R_*+\sum_{j=0}^kR_j z_j\le0$ valid for every such family. Average over the choices of free and present positions. An individual position in face rank $j$ is uniform in rank $b+j$ of the anchor. On an occupied exterior this gives
$$
 R_* n_a+\sum_{j=0}^k R_j\frac{\binom kj}{\binom a{b+j}}n_{b+j}\le0 .
$$
The same inequality is zero on an empty exterior. The checker upper/auditfaces.py verifies the complete list used here by deciding every mask from largest to smallest, including the possibility of omitting the top. On adding a mask, all its strict unions with previously included masks have already been decided. This enumerates each union-closed family once.

| Free positions | Families including the empty family | Rank profiles | Tests |
|---|---:|---:|---:|
| 3 | 122 | 34 | 3 |
| 4 | 4,960 | 176 | 7 |
| 5 | 2,771,104 | 1,538 | 20 |

There is a second test for every $b$-subset of $A$. If $v$ of its one-point extensions are traces then their $\binom v2$ two-point unions are traces. This holds whether or not the $b$-subset occurs. Sum $\binom v2\ge kv-\binom{k+1}2$ over the $b$-subsets on an occupied exterior. Thus for integral $k\ge1$,
$$
 k(b+1)n_{b+1}-\binom{b+2}2 n_{b+2}\le \binom ab\binom{k+1}2 n_a .
$$
Again the empty case is automatic. Sum either test over the exteriors with $i$ positions from $U$ and $t$ from $T$. Multiply by the anchor event with specified $d$ and average. This replaces $n_j$ by $\bar Y_{i,t,j}$. The checker upper/fib.py clears denominators and uses selected rows of these two types.

### 2.5. Integer rank counts

The fully symmetric pair variables determine all products of rank counts by
$$
 N_a N_b=\sum_h\binom{15}a\binom ah\binom{15-a}{b-h}X_{a,b,h}.
$$
Use $(v-j)(v-j-1)\ge0$ for integer $j$ and $v=N_a$ or $N_3-N_{14}$. The selected values of $j$ in upper/integer.py impose no assumed range on $v$. Multiply the bounds $12\le N_{14}\le15$, $N_3\le3$ and $N_4\le68$ by each $N_a$. Finally let $I$ count ordered pairs of distinct intersecting triples. Section 1 and the earlier list imply
$$
 N_3^2-3N_3+I\le0.
$$
Indeed if there are three triples they are disjoint, if there are two then $I\le2$, and otherwise $I=0$.

Take $1401\le m\le1435$ and now use 352 joint quadratic forms and 4,186 fibre inequalities. The checker upper/iverify.py combines 360,082 rows and 7,850 semidefinite blocks. Its rational upper bound is less than $1420.87$. By oddness, $m\le1419$. This conclusion also holds below the interval. It uses the three-triple classification of §1 and is independent of §3.


### Following a second member along an edge

The additional inequalities in route.py and carry.py use the same variables as the upper bound calculation. Fix a member $A$ of size $a-1$ and put $T_A=\{e\notin A:A+e\in\mathcal F\}$. Choose $e\in T_A$, put $C=A+e$ and take another member $B$ of size $b$. Fix $h=|B\cap C|$, $j=b-h$ and $r=15-a$. Count one of three classes of edges according as the direction must belong to $B$, must lie outside $B$, or may be anywhere. Let $t,f$ count the points of $T_A\setminus\{e\}$ inside and outside $B$ respectively. Require $t\ge l$ and $f\ge p$.

Count from $A$ using the averaged $Y$ of Section 2, with $|T_A|=1+t+f$. If $e\in B$ the indices are $(j-t,t+1,h-1)$ and the multiplicity is $t+1$. If $e\notin B$ they are $(j-t,t,h)$ with multiplicity $f+1$. Sum the allowed terms.

By union closure $T_A\setminus\{e\}\subseteq T_C$. From $C$ the pair must therefore pass the relaxed test
$$
 |B\cap T_C|\ge l,\qquad |T_C\setminus B|\ge p.
$$
Again the count of such pairs is a sum of $Y$ with indices $(j-t,t,h)$ and $|T_C|=t+f$, now using the counts at $C$. Put $H=h,a-h,a$ in the three cases respectively and $D=C(a-1,a)$ in the cap notation of Section 2. The number of possible incoming edges per eligible pair is at most $M=\min(D,H)$. This gives route.py. When comparing the two averages, multiply the source by $a$ and the target by $r+1$, since $a\binom{15}a=(r+1)\binom{15}{a-1}$.

For carry.py choose $0\le k\le M$ and charge $k$ per eligible pair. For each possible number $v>k$ of present immediate predecessors of $C$, bound the remaining excess by either of two methods, independently for each $v$.

* Ignore the relaxed test. Charge $\min(v,M)-k$ per present pair of this type. The averaged count is $\binom ah\binom rj$ times the joint probability for $C,B$ present with $v$ predecessors at $C$ (tag 321). The calculation uses distinct $B,C$ here.
* Keep the relaxed test and allow every candidate $B$, even absent ones. For $d=|T_C|$, multiply the probability of a present $C$ with parameters $(d,v)$ (tag 310) by
$$
 \left[\sum_x\binom vx\binom{a-v}{h-x}(m(x)-k)_+\right]
 \left[\sum_{i\ge l,\ d-i\ge p}\binom di\binom{r-d}{j-i}\right].
$$
  Here $x$ counts predecessor directions inside $B$, so $m(x)$ is $x,v-x,v$ in the respective cases. The second factor counts the exterior choices. Sum over $d$.

Both methods bound the excess for each family before averaging. The mask in each saved inequality selects the second method at the indicated values of $v$.

### Products of rank inequalities

Work on $1381\le m\le1419$. Since a minimum without triples has at most 1,379 members, $N_3\ge1$. In slacks.py take the nonnegative differences in these bounds.

* $1\le N_3\le3$, $N_4\le68$, $12\le N_{14}\le15$, and the two size bounds above.
* $165-10N_{14}+\sum_{a=3}^{14}(2a-15)N_a\le0$ from the degree deficits for the centers and leaves. The empty and full rows cancel in the sum.
* For $3\le a\le9$ and $a<b\le14$, sum the host bound on $a$-sets over $b$-sets, using the smaller cap on absent hosts. With $c=C(a,b-1)$ this gives
$$
 \binom{15-a}{b-a}N_a\le c\binom{15}b+(C(a,b)-c)N_b .
$$
* Counting immediate predecessors gives $(15-a)N_a\le\binom{15}{a+1}+aN_{a+1}$ for $3\le a<14$. A missing host has at most one present immediate predecessor.
* Each $N_a$ is nonnegative.

Every two listed differences have nonnegative product. Expand and use the ordered rank-pair counts for $N_aN_b$, taking $N_0=1$ for the constant. The additional rows are the negatives of these products, so the sign agrees with the upper-bound certificate.

For $1381\le m\le1419$ the upper/xverify.py certificate combines 373,323 inequalities and 7,850 semidefinite blocks. Its exact upper bound is below 1416.88. Oddness therefore gives $m\le1415$. The earlier 1,419 ceiling supplies the upper endpoint and every smaller odd size outside the interval already satisfies the revised bound.

## 3. Combining the two descriptions of an intersecting pair

Now prescribe exactly the two triples on $B$, without an isolated triple. In §1 remove $T$ and its associated tests. Use the full exterior $R=V\setminus B$. For this case the anchors include the unfixed four-sets, the unfixed sets of size at least thirteen and the unfixed subsets of $R$. As before, link the rank and orbit counts at ranks zero, three and four. Use the upper endpoint 1,435 from §2.3 and the original lower bounds from the [intersecting-triples proof](../intersecting-triples/README.md). Add §§2–2.3 and 2,526 selected fibre tests of §2.4, taking 237 quadratic forms in the joint matrices of §2.3.

The checker verifylone.py sums nonnegative multiples of the resulting rows. To bound $m$ below, add $u m$ to the sum, where $u$ is the positive integer scale of the certificate. Substitute $m=2+\sum_{a=3}^{14}\binom{15}a X_a$, with $X_a$ the single-set rank probability. The constant plus all negative remaining coefficients gives a lower bound on this expression, since every variable is in the unit interval. Divide by $u$ to obtain a lower bound on $m$.

| Intersection | Anchors | Rows | Lower bound exceeds | Least possible odd size |
|---|---:|---:|---:|---:|
| One point | 20 | 439,837 | 491.50 | 493 |
| Two points | 18 | 415,315 | 551.03 | 553 |

### 3.1. Shared exterior counts

The [exterior calculation, §§4–5](../intersecting-triples/README.md) follows the family of exterior rows disjoint from $B$ through two recursive deletions. It also counts occupied exteriors and their traces. We impose this calculation on the same variables. Under the permutations in §1 the membership of a row with $i$ exterior points and trace $s$ is exactly the exterior marginal $X(i,s)$. A pair in the exterior model has one trace either empty or full. Thus the other trace up to a support permutation, the exterior sizes $a,i$ and their intersection size $h$ determine the entire pair orbit. Represent the first exterior by the first $a$ points of $R$ and the second by the first $h$ and the next $i-h$ points following the first $a$. This is the substitution in unite.py. It is valid even for products that reduce to a single event because of a forced union. Quantities particular to deletion paths or the choice of a missing singleton type keep separate variables.

Use core.py, large.py and child.py from that calculation with the size interval for the square-root chord changed to $[361,H]$. For a pure exterior coatom and $t=1,\ldots,17$ the inequality remains $O+t z\ge\sqrt{2t(m+1)}$, since $O$ occupied exteriors below it and its $z$ possible traces must account for at least $(m+1)/2$ members. The chord with endpoints rounded down is valid over this whole range. The older square directions are used only to test positive semidefinite matrices. No multiplier relying on the old size cutoff is transferred.

We can test the lower ends of the two intervals directly. The following two calculations use **the original lower bounds** 467 and 551, independently of the intermediate results of verifylone.py. They use the same orbit and rank constraints with the indicated size endpoints, along with the exterior inequalities. The square directions contribute the negatives of squares, expanded as linear inequalities in the exterior pair probabilities before the substitution. The checker verifymini.py then uses the same integer summation rule as verifylone.py.

| Intersection | Size interval tested | Rows | Positive multipliers | Lower bound exceeds | Least possible odd size |
|---|---:|---:|---:|---:|---:|
| One point | 467–801 | 526,532 | 444,436 | 682.56 | **683** |
| Two points | 551–1,001 | 504,500 | 423,539 | 880.66 | **881** |

Above each tested interval the claimed lower bound holds automatically. Thus **every triple is disjoint from every other triple below 683 members** in the normalized minimum. From 683 through 879 the only possible intersection is a single point, with exactly two triples in the family.

## 4. Verification

From this directory in Bash with Python 3.10 or later and assertions enabled, run

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
python3 -IB replay.py | diff -u replay.txt -
~~~

The optional argument `3` allows three concurrent checks. The [reference log](replay.txt) includes signed coefficients, margins and the rational bound. Gurobi and MOSEK were used for discovery. The verifier uses the standard library. The normalization, earlier reductions, external mathematical inputs and translation to the constraint systems require independent review. This AI-assisted draft leaves the unconditional sixteen-element problem open.
