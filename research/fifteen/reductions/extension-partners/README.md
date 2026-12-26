# Counting partners at the two ends of an extension

Research draft for independent review · 12 December 2026

**Proposed result.** A smallest counterexample among families on at most fifteen points, normalized as below, would have odd size **301 to 1,525**. With no triples its ceiling is **1,379**. With three column centers its ceiling is **1,459**. One new forbidden configuration excludes every seven-triple pattern in this normalization. The sixteen-element problem is still open. These upper bounds concern a normalized minimum only.

## 1. Assumptions and scope

Suppose there is a strict counterexample on at most fifteen points. Minimize the number of members within that class and normalize as in the [marked interval argument](../marked-intervals/README.md). Use its Sections 1–5, including the earlier reduction to fifteen distinct columns, the empty row, odd size, the stabilized order of columns, local rank caps, the recursive deletion and mark constraints, and the ceilings of 1,553 in general and 1,407 in the absence of triples. These inputs need their own proofs. The [301-member argument](../../../finite401/README.md) gives the lower endpoint. The upper calculations themselves only require their own displayed lower endpoints to rule out larger sizes.

Write $m$ for the family size, $s$ for the minimum permitted nonempty rank, and $N_a$ for the number of members of rank $a$. The code uses the argument named `m` in the constraint generators for $s$. In a calculation assuming $m\ge l$, each first deletion retains at least $(l+1)/2$ members because strictly fewer than half the members contain the deleted point. We use this in the first-child size rows. For exactly three centers there are precisely twelve members of rank fourteen, since their missing points are exactly the noncenters. The extra inequality for this case is $15 X_{14}\le12$, where $X_{14}=N_{14}/15$.

## 2. A second member viewed from a marked set

For $s\le a<15$, sample an $a$-set $A$ uniformly from the entire ground. All counts in this section have weight zero unless $A$ is present. Its marks are $D=\{x\notin A:A+x\in\mathcal F\}$. Fix $d=|D|$ and put $R=[15]\setminus(A\cup D)$, $u=15-a-d$. Write $H_d$ for the joint probability of presence and this mark count. For each partner $B\in\mathcal F$ put
$$
 (i,t,j)=(|B\cap R|,|B\cap D|,|B\cap A|).
$$
Let $Y_d(i,t,j)$ denote the expected number of partners of that type, including the two conditions on $A$. Tag 320 stores this divided by $\binom ui\binom dt\binom aj$. Every resulting variable lies in $[0,1]$.

For $j=a$ these are exactly the interval counts $V_d(i,t)$ of the marked interval argument. For $i=0$ its value is $\binom dt H_d$ when $j=a$. A partner with $(i,t)=(1,0)$ is impossible because joining it to $A$ would mark the unmarked point. The empty partner has weight $H_d$. Summing over $d,i,t$ with $i+t=b-j$ gives the old pair probability $P(a,b,j)$ multiplied by $\binom aj\binom{15-a}{b-j}$. All these substitutions are used in `lifted.py`.

For fixed exterior part $B\setminus A$ the traces inside $A$ are union-closed. If occupied, the fibre includes $A$ as a trace by taking the union. Hence, abbreviating $Y_j=Y_d(i,t,j)$ and $V=Y_a$,
$$
 Y_j\le\binom aj V,\qquad
 (a-j)Y_j\le jY_{j+1}+\binom a{j+1} V\quad(1\le j<a).
$$
Indeed an absent $(j+1)$-trace contains at most one present $j$-trace. Sum over candidate $(j+1)$-traces. This argument also works when $V=0$.

In each class of size $v=a,d,u$ respectively, let $w=j,t,i$ respectively. With the chosen size interval $[l,h]$, we impose
$$
 lH_d\le\sum Y_j\le hH_d,\qquad vH_d+\sum(2w-v)Y_j\le0,
$$
summing over all partner types. The latter sums $1+2\deg(x)-m\le0$ over the designated class. The class is chosen after seeing $A$ and all its marks, which is permissible because the bound holds simultaneously for every point. For each rank $b=s,\dots,7$ we impose the old cap $c(b,15)$ times $H_d$ on all rank-$b$ partners, and the cap $c(b,a+d)$ times $H_d$ on those with $i=0$ when $b\le a+d$.

Finally if $|A\setminus B|=1$ and $|B\setminus A|=e\ge1$, the unique point of $A\setminus B$ marks $B$. Each such edge from a rank-$(a+e-1)$ set allows at most $\binom{a+e-1}{a-1}$ choices for $A$.

## 3. Counting at both ends of an edge

Fix $a>s$, a member $C$ of size $a$, and a partner $B$ of size $b$ with $|C\cap B|=h$. Put $r=15-a$ and $j=b-h$. A removable point of $C$ gives a lower set $A=C-x$ and a mark $x$ at $A$. Count these incidences separately according as $x$ belongs to $B$ or lies outside $B$.

Let $T= c(a-1,a)$ and $P_q$ be the probability of both memberships and exactly $q$ removable points of $C$ for a uniformly sampled ordered candidate pair of this shape. This is tag 321. The sum over $q$ is the old pair probability. When $B$ is empty, the top or $C$ itself, the joint event reduces to $C$ present with $q$ predecessors, obtained by summing tag 310 over its marks.

Write $w=\binom ah\binom rj$. On the lower side use the partner table at rank $a-1$ and define
$$
 L=a\sum_{d,i+t=j+1} tY_d(i,t,h-1),\qquad
 O=a\sum_{d,i+t=j}(d-t)Y_d(i,t,h).
$$
Impossible terms are zero. The choices of $x$ are respectively the marks inside and outside $B$. Since $\binom{15}{a-1}/\binom{15}a=a/(r+1)$, counting at the upper end gives
$$
 L+O=(r+1)w\sum_q qP_q,\qquad
 L\le(r+1)w\sum_q\min(h,q)P_q,\qquad
 O\le(r+1)w\sum_q\min(a-h,q)P_q .
$$
The code also includes the weaker versions with $T$ in place of $q$ on the right of the bounds, and the bound $T$ on their total count. We apply the size and frequency bounds of Section 2 to partners of $C$ at fixed $q$, using its inside and outside as the two classes. No assumption of independence of the two ends is made.

## 4. Additional squares for arbitrary partners

Here is a generalization that can be tested without any new variables. Choose a uniform candidate $A$ of size $a$, **including absent candidates**. Let $Z_{bh}$ count members $B$ with size $b$ and $|B\cap A|=h$. Let $I_d$ indicate that $A$ is present with $d$ marks. Take the expected outer product of the combined list of $Z$ and $I$. The $I$ block is diagonal with entries $H_d$. Its cross terms with the $Z$ block are exactly the sums of $Y_d(i,t,h)$ over $i+t=b-h$.

To compute $E Z_{bh} Z_{ck}$, fix $A$ and randomly relabel the family. Choose $B$ in $\binom ah\binom{15-a}{b-h}$ ways. If $C$ meets $B$ in $x$ points inside $A$ and $y$ outside, the number of choices is
$$
 \binom hx\binom{a-h}{k-x}\binom{b-h}y\binom{15-a-b+h}{c-k-y}.
$$
Multiply by $P(b,c,x+y)$ and sum. This gives the entire block. The audit tests two integer directions per anchor rank directly, totaling 60 tests. The numerical search with this extra block did not improve the certified bounds below, which use only the earlier deletion squares.

A further version takes $l$ disjoint ordered pairs outside $A$. Weight each partner by the product of the $l$ differences of the membership bits on those pairs. Weight each $I_d$ by the same product evaluated on the mark set of $A$. Sum the squares over the lists and divide by $2^l$. The new factor for exterior sets of sizes $p,q$ with intersection $u$ is
$$
 \sum_{v=0}^l(-1)^v\binom lv
 (u)_{l-v}(15-a-p-q+u)_{l-v}(p-u)_v(q-u)_v.
$$
Here $(z)_k$ is a falling factorial. A positive pair uses the common intersection and common exterior, a negative pair the two differences. Use $(p,q,u)=(b-h,c-k,y)$ on the partner block, $(d,b-h,t)$ on each cross term and $(d,d,d)$ on the diagonal. This extension is not used in the certificates.


## 5. Exact certificate

Use the signed sum and retained slacks of [Section 5 of the marked deletion argument](../marked-deletion/README.md). The checker forms an integer linear expression by adding nonnegative multiples of all inequalities in the convention $\le0$, subtracting the specified Gram squares, then subtracting $Dm$ where $D$ is the square of the stored scale. If the resulting coefficients are $z_0,z_i$, all nonconstant variables lie in $[0,1]$, so the expression is at least $-B$ for $B=-z_0-\sum_i\min(0,z_i)$.

In particular $B\ge Dm$. Keep the size slack with multiplier $q$ on $(m-l)(m-h)$ and the slacks of $(m-h)X_a$ and $(m-h)(1-X_a)$ with multipliers $L_a,R_a$ respectively. Let $X_a=N_a/\binom{15}a$. The first root block is a sum of squares $\|VN\|^2$ of rank counts, omitting the top. Put $g=h-m$. For any integer vector $y$, the nonnegativity of $\|VN-gy\|^2$ gives
$$
 0\ge Dm-B+g\left(q(m-l)+\sum_a(L_aX_a+R_a(1-X_a))\right)
 +2g y^TVN-g^2\|y\|^2 .
$$
Use zero for $y$ unless the matching JSON file is present. At fixed $m$ the right side is affine in the rank counts. Fix the empty and top counts at one each. It suffices to check $N_{14}=12,15$ and $N_3=0,7$ (only zero for $s=4$), putting all remaining mass in turn at each rank from 4 to 13. These formal vertices need not be realizable. The checker proves concavity in $m$ at each vertex by a second difference and strict positivity at both endpoints of the exclusion interval. This contradicts the displayed inequality throughout that interval.

| File prefix | Scope | Assumed interval | Excluded interval | Odd ceiling |
|---|---|---|---|---|
| def3 | Three centers | 301–1553 | 1461–1553 | 1459 |
| par3 | General, Section 2 | 1001–1553 | 1543–1553 | 1541 |
| bri3 | General, Sections 2–3 | 1201–1541 | 1537–1541 | 1535 |
| bri4 | No triples | 1001–1407 | 1381–1407 | 1379 |

## 6. Reusing a large certificate in smaller searches

From each of par3 and bri3 retain the root membership and pair variables, the root variables tagged 301, 306 and 308 for anchors of size three, and the partner variables tagged 320 for those anchors. Form a new linear inequality from each certificate. Keep in the sum all weighted rows that use at least one other variable and subtract all the squares **except** the eight root blocks. This expression is nonpositive. For each variable to be discarded, replace its term $wx$ by $\min(0,w)$, a lower bound. The resulting expression is still nonpositive. No objective term is included in this operation.

The smaller calculations use these two inequalities, the individual retained-only rows with positive multipliers from bri3, the eight original root square blocks, the root rank and order constraints, the mark histogram constraints at the root and the interval $1491\le m\le1535$. These upper tests apply after bri3. For the branch $N_3\le6$ impose this bound times every rank membership indicator and times every indicator $I_d$ of Section 4 at rank three. The partner table counts triple partners by summing over $i+t+j=3$, including the anchor itself. The other branch sets $N_3=7$ and imposes the corresponding equalities.

For seven triples also impose two simple constraints. No triple can meet two others in two points apiece, since their union would have size at most five, where the local triple cap is two. Thus at most six ordered pairs meet in two points. Also the total intersection size of all ordered pairs of distinct triples is at least twelve. Indeed at a point in $e$ triples the contribution is $e(e-1)\ge 2(e-1)$, and the sum of $e$ is 21 over fifteen points.

The raw rational bounds in `reuse.py` have floors 1526 for at most six triples and 1533 for seven. Oddness gives **1525 and 1533** respectively. The checks use 20,753 and 20,782 linear rows and eight blocks each. This reduction reuses the previously verified large multipliers. It does not assume feasibility of any fractional model. In particular the **1533** ceiling is independent of the path classification in the following section.

## 7. One obstruction for all seven-triple patterns

**Claim.** In a strict failure on fifteen points with the empty member and at least twelve fourteen-sets, there cannot be three disjoint blocks of sizes four, four and three, each four-block supporting two triples meeting in two points, with the three-block itself present. Additional triples are allowed.

This extends the [complete layer 19 calculation](https://github.com/long-mathematics/frankl-union-closed-sets/blob/4a80a201bb89510e27f2260476e0e07cd4935e84/entropy/finite/fifteen/solver/hull.md) by permitting all other triples subject to the cap of seven. Use zero-based point indices and the five required triples encoded by the masks $7,11,112,176,1792$. Symmetrize by permuting the two common and two private positions separately within each four-block, interchanging the four-blocks, permuting the three-block and permuting the four exterior positions. Each orbit has a common mean membership variable. All unions of the required triples, the empty set and the top have value one. Singletons and pairs have value zero. **No unspecified triple is set to zero.**

Fix one block and fix an exterior subset $E$. The traces of rows with this exterior form a union-closed family on the block, stable under joining each required triple on that block. If occupied, the traces contain the whole block. Enumerate all such families by bit mask, retaining their counts in each local orbit. In checking a support inequality, restrict these counts where the global variable is fixed. For each list of orbit weights in `disjoint.json`, take the largest weighted count among the permitted profiles and zero. It bounds the weighted sum of the local orbit sizes times their global mean variables. This follows by applying the trace bound after each relabeling and averaging. The same statement applies to either four-block by symmetry.

The independent checker `disjoint.py` adds 263 such inequalities, four positive multiples of strict point rarity, the bounds $N_3\le7$, $N_{14}\ge12$ and the four-set cap in two nine-point hosts. In each such host $K$ the count is at most $11+8x_K$. If absent, all its members lie in at most eight points. If present, summing the cap of eleven on eight points gives at most $\lfloor99/5\rfloor=19$. These are the local inputs of the deletion argument. Even minimizing the combined left side separately on each free orbit variable in $[0,1]$ gives a value exceeding the right side by **21,367,680,698**. This proves the claim.

To pass to seven triples, use the [triple-system classification and four-path exclusions](https://github.com/long-mathematics/frankl-union-closed-sets/tree/4a80a201bb89510e27f2260476e0e07cd4935e84/entropy/finite/fifteen/triples). The 14 upstream checks were replayed separately, as recorded in `classification-replay.txt`. The mathematical classification is an external input. On fifteen points each component of the intersection graph consists of at most three triples. An ordinary path of $j$ triples uses $2j+1$ points. A path with a double overlap uses $2j$. Seven triples need at least three components, and at most one can be ordinary, since $2\cdot7+2>15$. Select a double overlap in each of two components and any triple in a third. Distinct components have disjoint supports. The claim rules this out, covering all five seven-triple patterns at once.

Thus **at most six triples** occur in the normalized problem. The earlier repository also reported numerical exclusions of seven-triple layers. This argument supplies one integer obstruction covering all of them without prespecifying the remaining triples. It does not certify all the earlier numerical six-triple exclusions.


## 8. Reproduction

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
set -eo pipefail
sha256sum -c SHA256SUMS
{ python3 -IB check.py && python3 -IB audit.py && python3 -IB disjoint.py; } | diff -u replay.txt -
~~~

MOSEK and HiGHS supplied candidate directions and multipliers only. The exact checks use the Python standard library. The audit constructs three union-closed families with 24, 45 and 129 members. It computes the partner tables and edge statistics by direct counting. The examples have frequent points, so for the new frequency rows it compares the signed expressions with direct degree sums. Passing this audit and replay does not establish the inherited mathematical inputs or replace independent review of the reductions.
