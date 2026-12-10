# Frankl’s conjecture through fourteen elements and bounds for overlapping triples

Research note · 10 December 2026

Let $\mathcal F$ be a finite union-closed family with nonempty union. A **strict counterexample** has $m=|\mathcal F|$ and all frequencies $d_i\le t=\lfloor(m-1)/2\rfloor$. Count the empty set precisely when present. Write $q$ for the number of distinct nonzero incidence columns. Identifying equal columns preserves the number of sets and the frequencies of surviving columns.

## Findings

- The fourteen-element result has prior claimants and an independent public computer-assisted proof. Section 4 distinguishes the sources, the experiments replayed here, and the assumptions.
- Sections 1–3 give a separate, reproducible restriction on overlapping triples. It is a working proof for review. The local coefficients come from earlier work. No claim of priority is made for the resulting restrictions.
- Section 5 lists other usable restrictions and the hypotheses needed to combine them. The general conjecture and the general fifteen-element problem remain unresolved here.

**Overlap theorem.** Suppose $q\ge15$ and $S,T$ are distinct three-element members of a strict counterexample. Put $k=|S\cap T|$. The following lower bounds hold simultaneously.

| $k$ | Necessary linear inequality | Odd $m$ | Even $m$ |
|---|---|---:|---:|
| 1 | $87m\ge864q-625$ | $m\ge231$ | $m\ge244$ |
| 2 | $17m\ge196q-118$ | $m\ge269$ | $m\ge284$ |

In particular, for $m\le230$ the triples are pairwise disjoint. For $m\le268$ every two distinct triples share at most one point. These are exclusions, with no assertion that the boundary values are achievable. The hypothesis $q\ge15$ makes the result independent of the fourteen-point computation. Accepting that computation makes the restriction applicable to all strict counterexamples.

## 1. Local inequalities and the two cubes

No singleton can be a member, by adjoining it to the sets missing its point. If a pair is a member, adjoining it injects the rows missing both points into the rows containing both. The sum of the two frequencies is then at least $m$. These arguments exclude both possibilities. In particular a triple cannot contain two identical columns, since identifying them would give a pair. A point outside a triple differs from each of its columns on that triple itself. Hence compressing equal columns preserves both triples, their intersection and $m$. Work in the resulting separating family. No empty set needs to be added.

### A full cube above a disjoint member

Fix a triple $S=\{a,b,c\}$. Group the members by their exact part outside $S$. Every occupied group contains the trace $S$. The total number of members omitting $a,b$ exceeds the number containing both by $m-d_a-d_b>0$. Consequently some group contains both the empty trace and $\{c\}$. The union $M$ of members disjoint from $S$ therefore exists and belongs to the family. Union with $M$ gives $M\cup\{c\}$. Repeating for each singleton and taking unions produces all eight $M\cup A$, $A\subseteq S$. This is the full-fibre lemma attributed to [Pacheco, Theorem 4](https://mathdb.com/api/solution-artifacts/def79bfe-8155-411c-9fd5-b4d49ea3f540/media#page=11) in the thirteen-point proof.

There is also a useful quantitative form. Write $N_{110}$ for the number of members with trace $\{a,b\}$ on $S$. At least $m-d_a-d_b+N_{110}$ groups contain both the empty trace and $\{c\}$. Indeed the number of groups is exactly $N_{111}$, while the number of traces omitting $a,b$ is $m-d_a-d_b+N_{110}+N_{111}$. Each repeat uses an edge in direction $c$. This holds for every ordering of the triple.

### Projecting off both triples

Write $V=S\cup T$, $I=S\cap T$, and $R=U\setminus V$, where $U$ is the compressed union. Thus $r=|R|=q-6+k$. Let $\mathcal P$ be the union-closed projection on $R$. It contains $\varnothing$ because $S$ is a member. For each $K\in\mathcal P$ set
$$
H_K=\{A\subseteq V:K\cup A\in\mathcal F\},\qquad w_K=|H_K|.
$$
Each $H_K$ is nonempty, union-closed, stable under adjoining $S,T$, and contains $V$. Call $K$ pure when $\varnothing\in H_K$. Pure traces are closed under union. If $K$ is pure and $J\subseteq K$ occurs, then $H_J\subseteq H_K$ by union with $K$.

Use the first three coefficients from [Project Zeta, Proposition A.1](https://github.com/ZetaAstra/frankl-strict-abundance/blob/main/sections/overlap.tex). That source also credits Blok for the two-point overlap weights. The extra columns below serve the projection argument.
$$
D(H)=\sum_{A\in H}\big(a|A\cap I|+b|A\setminus I|-z\big),
\qquad g(H)=sD(H)+L(|H|-\ell).
$$

| $k$ | $a$ | $b$ | $z$ | $W=a k+b(6-2k)$ | $d_0$ | $d_*$ | $\ell$ | $s$ | $L$ | $G$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 41 | 25 | 69 | 141 | 47 | 69 | 6 | 5 | 72 | 1224 |
| 2 | 31 | 24 | 54 | 110 | 66 | 50 | 7 | 3 | 28 | 289 |

The local enumeration gives the following facts.

1. $D(H)\ge0$, $g(H)\ge0$. If $0$ (the empty mask) is absent then $D(H)\ge d_*$.
2. In the base fibre $H_\varnothing$, $w=w_\varnothing$ lies between 3 and 17 for $k=1$, or between 3 and 6 for $k=2$. Here $D(H_\varnothing)\ge d_0+25\max(0,w-4)$. This uses $S,T\in H_\varnothing$ and the exclusion of one- and two-element members.
3. Say $H$ contains an $S$-cube if for some fixed $J\subseteq V\setminus S$ all eight $J\cup A$, $A\subseteq S$, belong to $H$. Define a $T$-cube in the same way. The minima of $g$ are as follows.

| $k$ | Labelled fibres | Just one cube type, pure | Just one, impure | Both, pure | Both, impure |
|---|---:|---:|---:|---:|---:|
| 1 | 808,154 | 432 | 1,067 | 1,224 | 1,497 |
| 2 | 2,216 | 84 | 340 | 289 | 423 |

The local part of **overlap.py** labels the triples by masks $7,25$ or $7,11$ and starts with the forced top. In decreasing mask order it may skip a mask, or include it if its unions with the two triples and all previously retained masks are present or equal to the new mask. Every required strictly larger union was already decided. This gives all possibilities exactly once. It is an enumeration on at most five points. No global counterexample search or external certificate enters this step.

## 2. Charging two cubes to exterior frequencies

Set $B_0=Wt-zm-d_0-25\max(0,w-4)$. All nonbase scores sum to at most $B_0$ by the frequency cap. Thus $B_0\ge0$ is necessary.

Call a column maximal if its incidence support is maximal under inclusion. The $r$ exterior columns are still distinct and nonzero in $\mathcal P$. In any separating union-closed family containing the empty set, the union $M_i$ of the rows missing $i$ is a row. A column $j$ is missing from $M_i$ precisely when its support is contained in that of $i$. Hence the $M_i$ and the top are $r+1$ distinct rows. Every maximal column occurs in all of these except its own $M_i$. In particular two distinct maximal columns occur together in at least $r-1$ rows.

Suppose $B_0<r d_*$. Each maximal column occurs in a pure row, since otherwise its $r$ designated rows would cost at least $r d_*$. The union $B$ of all pure rows is pure and contains every maximal column. The full-cube argument supplies an $S$-cube and a $T$-cube in some fibres. Union each of these with the member $B$ itself. The resulting exterior indices contain every maximal column. If either index is pure, it must equal $B$. Thus the cubes either occur together in one fibre or can be witnessed in distinct fibres with at least one impure. In both cases their distinct witness fibres contribute at least $G$ to the sum of $g$, by the table. They have nonempty exterior indices.

For a maximal exterior point $y$ sum $sD(H_K)+Lw_K=L\ell+g(H_K)$ over rows containing $y$. This yields
$$
sB_0+Lt\ \ge\ L\ell r+G.
$$
Replacing $B_0$ by the weaker $Wt-zm-d_0$ gives $777t\ge345m+432r+1459$ for $k=1$, or $358t\ge162m+196r+487$ for $k=2$. Use $2t\le m-1$ and substitute $r=q-6+k$ to obtain the two linear inequalities. In the omitted range $B_0\ge r d_*$ the simpler bounds $3m\ge235+138r$ and $m\ge121+50r$, respectively, are stronger for the stated $r$.

### A second projection

For the finite exclusions below the checker verifies $B_0<4d_*$ throughout, so at most three nonbase indices are impure. Choose a maximal $x$ such that $M_x$ is pure if possible. Let $\mathcal Q$ consist of the **nonempty** rows of $\mathcal P$ avoiding $x$. It is union-closed. Use adjusted weights $a_K=\max(\ell,w_K)$. Its total adjusted weight is at least
$$
N=m-t-w>0.
$$
Every column occurring in $\mathcal Q$ is dominated in $\mathcal P$ by a maximal $y\ne x$. Among rows containing $y$, those that contain $x$ cost at least $L\ell(r-1)+G$ in the same summed inequality. Each remaining row contributes at least $L a_K$, since $D,g\ge0$. Thus every weighted degree of $\mathcal Q$ is at most
$$
C=t-(r-1)\ell+\left\lfloor\frac{sB_0-G}{L}\right\rfloor .
$$
For fixed $m,w,k$ this only decreases with $q$. It suffices to evaluate it at $q=15$.

If $M_x$ is pure, it is the top of $\mathcal Q$ and its adjusted weight $v$ is an upper bound on all adjusted weights in $\mathcal Q$. Otherwise all maximal omission rows are impure and there are at most three maximal exterior columns. Every nonzero column on $\mathcal Q$ extends to a maximal column on $\mathcal P$ distinct from $x$. A maximal support on $\mathcal Q$ equals the restriction of such a support. Thus after identifying equal columns $\mathcal Q$ has at most two maximal columns in this second case. This distinction enables a second, small integer bound.

## 3. Bounding the weight of the avoiding family

Merge equal columns of $\mathcal Q$ and discard unused columns. This induces a bijection of rows preserving union, inclusion, weights and purity labels. Let $u$ be the number of remaining columns and $j$ the number of maximal ones. Every nonempty row hits a maximal column. Write $b_*=2^{6-k}$ for the absolute weight bound.

With one maximal column the total weight is at most $C$. With two, the two weighted degrees count all rows, with at least $u-1$ common rows counted twice. Indeed the omission rows and top apply again because there is no universal point when $j\ge2$. Thus the weight is at most $2C-(u-1)\ell$. If $u=2$ there are at most three rows. Together these cases give the bound
$$
\max\{C,\ \min(3b_*,2C-\ell),\ 2C-2\ell\}.
$$
When $C<\ell$ the family must be empty.

For $j\ge3$ we have $\ell\le v\le b_*$ and every weight is at most $v$. Remove the entire top weight $v$ and remove exactly $\ell$ from each of the $u$ omission rows. The remaining weight, including any excess on omission rows, is denoted $R'$. The remaining degree allowance at each maximal point is $c=C-v-(u-1)\ell\ge0$. A **signature** is the set of maximal points in a row. Every omission row has signature size $j-1$ or $j$.

Let $h$ be the number of occurring singleton signatures. Their unions force every signature on these $h$ points of size $i=2,\ldots,\min(h,j-2)$. None of those signatures was charged at the removal step. They use at least $\ell d$ of the allowance at each of the $h$ points, where
$$
d=\sum_{i=2}^{\min(h,j-2)}\binom{h-1}{i-1},\qquad
p=\sum_{i=2}^{\min(h,j-2)}(i-2)\binom hi .
$$
Empty sums are zero. Skip the case if $c<\ell d$.

Assign each nonmaximal column to any maximal column dominating it. A row with singleton signature can only use nonmaximal columns assigned to that point. Thus the total mass of singleton signatures is at most
$$
A=\max_{\substack{a_1+\cdots+a_h\le u-j\\a_i\text{ nonnegative integers}}}
\sum_{i=1}^h\min(c-\ell d,2^{a_i}v).
$$
For $h=0$ set $A=0$. Let $T'$ be the sum of residual weights times $i-2$ over rows with signature size $i\ge3$. Counting the $j$ degrees gives
$$
2R'\le jc+A-T',\qquad T'\ge\ell p.
$$
The factor in $p$ is **$i-2$**. A forced two-point signature consumes two degrees but costs nothing extra in $T'$. This distinction prevents a double count.

The basic upper bound on the total is the smaller of $(2^u-1)v$ and $u\ell+v+\lfloor(jc+A-\ell p)/2\rfloor$. Maximize over all $v,u,j,h$ in the indicated ranges. It suffices to use $3\le u\le1+\lfloor(C-v)/\ell\rfloor$ and $3\le j\le u$. Comparing with $N$ already gives the first two numeric columns below.

### Two refinements

**Pure omission rows.** If $u=j\ge4$ and $h\ge2$, all columns are maximal. Each singleton signature represents just one row and each omission row is a coatom, missing one point. At least $j-3$ coatoms are pure. Match $\min(h-1,j-3)$ distinct singleton rows to distinct pure coatoms containing them. Greedily, each chosen coatom misses at most one of the singletons, and at least two unused singletons are available at each choice. If $j=h=4$ use three matches. Indeed the singletons force the whole nonempty four-cube. An impure coatom would need an impure row in each of its three disjoint singleton–complement pairs, giving four impure rows including itself.

Write $a=\min(v,c-\ell d)$. A matched singleton of weight $w'$ lies below a pure coatom, so the coatom has weight at least $w'$. Its residual weight contributes at least $(w'-\ell)$ to $T'$ since $j-3\ge1$. Combining this with the singleton’s contribution to $A$ saves at least $\max(0,a-\ell)$ per match in the upper bound on $2R'$. These coatom contributions are disjoint from those in $p$.

**Pair signatures.** For $j\ge5$ let $H$ be the total residual weight on signatures of size at least three. Put $D'=jc+A$ and $B'=2^{u-j}v$. Each fixed pair signature has weight at most $B'$, and $2R'\le D'-H$. Make a graph of the occurring pairs. A maximal matching has at most $\lfloor j/2\rfloor$ edges. Every other edge meets a matching edge and forces a triple by union. Each such triple accounts for at most two edges outside the matching. A triple is smaller than a coatom signature and so retains weight at least $\ell$. Consequently
$$
R'\le A+B'\lfloor j/2\rfloor+(1+2B'/\ell)H.
$$
If $h>0$, fix a singleton signature. Pairs through it have weight at most $c$ in total. Each other pair forces a different triple upon union with this singleton. Hence also
$$
R'\le A+c+(1+B'/\ell)H.
$$
Eliminating $H$ from each inequality separately using $H\le D'-2R'$ gives exactly the two divisions in the checker. They are separate upper bounds, so take their minimum.

| Overlap | Basic odd | Basic even | Refined odd | Refined even |
|---|---:|---:|---:|---:|
| One point | 225 | 240 | **231** | **244** |
| Two points | 265 | 280 | **269** | **284** |

All entries are necessary lower bounds. For each $m$ below the applicable cutoff and every permitted $w$, **overlap.py** rejects a negative budget or proves that the upper bound on total weight falls short of $N$. The minimum positive integer gap is one in each range. **crosscheck.py** tests the capacity arithmetic separately by enumerating integer allocations and the auxiliary mass $H$ directly, using the local constants as inputs. Both checks passed. The code and logs are in the accompanying archive. This is a computer-assisted argument with human-readable reductions. It has not been formally verified.

## 4. What establishes the fourteen-element result?

### Prior work

Jakub Koňařík and Jakub Teska, [*Franklova hypotéza*](https://dml.cz/bitstream/handle/10338.dmlcz/152929/PokrokyMFA_70-2025-1_1.pdf), *Pokroky matematiky, fyziky a astronomie* **70** (2025), no. 1, state the result on p. 6. Their largest member is the union of the family. On pp. 7–9 they outline linear programming, additional valid inequalities and case splitting, and report about one week of computation. They credit joint work with Jana Chrastinová and Adam Kabela and refer to a fuller account in preparation. The article points to Koňařík’s [2024 bachelor’s thesis](https://hdl.handle.net/11025/57294). The identification of Theorem 2.7.1 is from the independent archive below. The thesis itself and the original Czech calculation were not inspected for this report.

The [Asaka-Astronage research update](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/RESEARCH-2026-11-28.md) describes an independently developed Japanese proof and openly states the limits of its verification. Both public archive hashes matched. The proof reduces to a separating family containing the empty set on fourteen points after invoking the smaller-ground result. The overlap theorem above uses none of its conclusions.

### Audit of the independent route

| Component | Result checked in this pass |
|---|---|
| Thirteen points | Archived referee passed, with 899 distinct local inequalities. A separate data-only implementation replayed 212 linear leaves and directly minimized seven exterior layers in place of nine other terminals. |
| Fourteen points, minimum six | Three exact contradictions with gaps 14,264, 2,631,839 and 795,427. Minimum at least seven follows by total incidence since the top pays for the empty set. |
| Fourteen points, minimum four or five and at most 114 sets after normalization | 91 and 19 linear leaves respectively. These checks assume the cap. |
| Moment inequalities | Independent reconstruction gave upper bounds of 194 five-sets for minimum five, 93 four-sets for minimum four, and 98 four-sets when there are at most two triples and they are pairwise disjoint. |
| Minimum five, no size cap | The three trees at caps 50, 100 and 200 five-sets passed with 55, 103 and 105 leaves. The bound 194 makes the last range sufficient. |
| Avoidance for a triple and a specified fourth point | A separate implementation checked 35 cases, 38 matrices, 3,832 rows, 2,042 presence branches, 43 integer splits and 2,123 contradiction leaves. The target is at least 14 **nonempty** members disjoint from the four points. |
| Other stages of the alternate 14-point checker | 181 linear leaves for preliminary bounds, 333 for triple configurations, 89 for complement cases, 217 for minimum four, and 406 for the final cases with triples. The 406 final leaves used 249,383 weighted rows. |

In total the archived alternate 14-point checks covered **1,489 linear leaves** including the minimum-five trees, and another 44 direct conflicts. All the reported 14-point linear gaps matched. The 13-point referee sometimes recomputed a different positive gap, including 72 exact matches in 105 leaves of the last tree. It explicitly verifies strict positivity on every leaf. The new checker also obtained contradictions on all those leaves. The 14-point archive lacked a sibling module for the older size-specific verifier. Supplying the 13-point directory from the companion package resolved the import without changing any certificate.

The three dependencies highlighted in the 14-point archive as having only author checks were the avoidance lemma, four-set moment caps and the minimum-five result. Each received an additional implementation here. The replays still rely on the mathematical derivations of the rows, the correctness of the case reductions, the published theorem through twelve elements, and the published Frankl-complete thresholds. Some stages use the original case generators. These qualifications matter when citing the proof. This is an audit of research preprints, with no claim of formal verification or external peer review.

The older bundled report also claims the conjecture for families containing a triple and having at most 114 members in arbitrary dimension. Its integer replay and stored lattice catalogues passed. The long lattice enumerations were not regenerated. That broader theorem is not required by the fourteen-point manuscript’s triple branch, nor by Sections 1–3.

### Beyond fourteen

The avoidance checker includes a transfer of the same certificate to twelve exterior coordinates. For a triple $S$ let $e=q-3$ and let $u$ count nonempty members disjoint from $S$ and a most frequent point in the disjoint subfamily, breaking ties by full-family frequency. The affine certificate gives $22e\le23u-30$ (the elementary preliminary inequality rules out $u=0$). For $e\ge13$ this forces $u\ge14$. For $e=12$ it gives $u\ge13$. The transfer eliminates equality. The archived work already reports that conclusion via other certificates.

The transfer marks a subset of the exterior omission rows and counts the others as ordinary. It removes generic dimension bounds, checks the two join multipliers using the bound on the frequency of the chosen point and the count of rows missing it, and handles two remaining class-count tests in the path $(13,0)$. There are ten unselected coordinates. Omit a coordinate from every class of size exactly six, possible because two six-subsets of ten intersect. A retained count of at least six then implies an actual count of at least seven, preserving the required upper bound $2^{12-2-7}=8$. The separate checker records the details and assumptions. For $e=11$ the original fourteen-point avoidance data apply.

Accordingly, under these inputs, in any counterexample with $q\ge15$, for every triple $S$ and point $p$ outside it at least 14 nonempty members avoid $S\cup\{p\}$. There are then at least **29 nonempty members** disjoint from $S$. Otherwise the disjoint subfamily augmented by the empty set would have at most 29 members, some point would occur in at least half by the [small-family theorem](https://arxiv.org/abs/1706.06167), and at most 14 members including the empty set could avoid that point. This contradicts the preceding 14 nonempty omissions. These restrictions are independent of the two-triple bounds in Sections 1–3.

## 5. Other restrictions worth encoding

The following list is selective. The hypotheses matter as much as the constants. In particular, an exclusion for every family with a specified pattern can be used at any node of a search. A property obtained by choosing a smallest counterexample need not hold when a pattern or a height is imposed first.

### Arbitrary counterexamples

For a ground subset $X$ write $e_j(X)$ for the number of $j$-element members contained in $X$. The following are upper bounds, one below the corresponding Frankl-complete thresholds.

| $j$ | Ground size | Upper bound on $e_j(X)$ | Source |
|---|---|---|---|
| 3 | $n\ge3$ | $\lfloor n/2\rfloor$ | [Pulaj](https://arxiv.org/abs/1903.02317) |
| 4 | 5, 6, 7, 8 | 4, 6, 9, 11 respectively | [Morris](https://arxiv.org/abs/math/0702348), [Marić et al.](https://arxiv.org/abs/1902.08765), [Pulaj–Wood](https://arxiv.org/pdf/2301.01331) |
| 5 | 7 | 13 | Pulaj–Wood, Theorem 2.4 |
| 6 | 8 | 25 | Pulaj–Wood, Theorem 2.5 |

Also, no point lies in three three-element members, by Vaughan’s result as recorded by Pulaj. A cap $c_j(n-1)$ gives $c_j(n)\le\lfloor nc_j(n-1)/(n-j)\rfloor$ by summing over one-point deletions. The displayed values alone, extended by this recursion, need not be optimal.

For an indicator model $x_A=\mathbf 1_{A\in\mathcal F}$ the following cuts are useful. Their attribution to Koňařík’s inequalities (19) and (20) is from the [public note on fifteen points](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/verification-notes/15点への適用メモ.md). Each follows directly by taking unions.
$$
\sum_{i\in S}x_{S\setminus\{i\}}\le1+(|S|-1)x_S \qquad(S\ne\varnothing).
$$
For a fixed required member $A$, nonempty $B\subsetneq A$, and $C\subseteq U\setminus A$,
$$
\sum_{i\in B} x_{(B\setminus\{i\})\cup C}
\le (|B|-1)x_{B\cup C}+x_{A\cup C}.
$$
One selected term forces $A\cup C$. Two selected terms force $B\cup C$ as well. The basis incidence graph also gives exclusions via [Bruhn, Charbit, Schaudt and Telle](https://arxiv.org/abs/1212.4175). For the bipartite graph formulation, subcubic, chordal bipartite, bipartite series-parallel and bipartitioned circular interval graphs are covered. Apply these conditions to the generating incidence representation in their reduction.

The [Asaka-Astronage minimal-parent report](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/MINIMAL-PARENTS-7.md) reports a lower bound of eight maximal supports for **any** counterexample after merging twins. Indeed $M_i\subseteq M_j$ exactly when the support of $j$ is contained in that of $i$. Its Lean check was not rebuilt here.

### A smallest counterexample

Choose a counterexample minimizing $m$ first, then $q$, and with the empty set present. This convention costs no rows. If necessary, replace a minimal nonempty member by the empty set. Deleting the minimal row preserves closure, the top remains, and no frequency increases. This normalization can only decrease the number of distinct columns. In this minimum example, $m=2t+1$ and the maximum frequency equals $t$. Otherwise deleting a nonempty minimal row would preserve strict failure. A basis member here is a nonempty member not expressible as the union of other members.

- [Roberts and Simpson](https://ajc.maths.uq.edu.au/pdf/47/ajc_v47_p265.pdf) give restrictions on the largest sets $M_i$ omitting each point. None is a basis member. The top cannot be a basis member either, since deleting it lowers every degree by one.
- For a nonempty collection $\mathcal B$ of nonempty basis members put $b_i=|\{B\in\mathcal B:i\in B\}|$ and $\delta_i=t-d_i$. Some $i$ must satisfy $2b_i+2\delta_i\le|\mathcal B|-1$. Indeed removing the collection preserves union closure and keeps the top. Apply minimality to $d_i-b_i$ in the remaining family. In particular any two basis rows jointly miss a critical point of degree $t$.
- [Carvalho and Machiavelo, Theorem 3.3](https://arxiv.org/pdf/2408.11213) already show that each direction has at least three edges $A,A\cup\{i\}$. The additional restriction in the [project’s coordinate-deletion note](https://github.com/long-mathematics/frankl-union-closed-sets/blob/2711ed46e434b5f293715d8cf8d6cf1a8dec611d/sparse/height.md) is that after deleting the top and all $M_j$, at least $\lfloor r_i/2\rfloor$ of the $r_i$ edges remain in each direction.

There is a further normalization if we maximize total incidence after minimizing $m,q$ **without** a height constraint. Suppose the support of $y$ is properly contained in that of $x$. Move every row containing $x$ and missing $y$ up by adjoining $y$ when its partner is absent. This preserves row count and closure. To see closure, a union with $y$ is available if one input was moved, by applying the same rule to the old union. If both inputs are unchanged and their union would have moved, an input containing $x$ already has its upper partner, so the union has a partner too. The new $y$-degree is at most $d_x$. Minimality forbids newly identical columns and maximality rules out any move. This is the restricted compression argument associated with Lo Faro in the [Bruhn–Schaudt survey](https://arxiv.org/abs/1309.3297). Consequently every $x$-row missing $y$ is paired, so $r_y=d_x-d_y$ and $d_x/2\le d_y\le d_x-3$. Two distinct strict dominators would be impossible, since adjoining $y$ to any row in either support forces the other dominator too.

### Height, density and scope

- [Tian](https://arxiv.org/abs/2608.25147) counts members along a strict chain in the family of nonempty sets and asks for a strict majority. Adjoining the empty set increases that height by one and converts the question to the usual at-least-half formulation. Tian proves height four in the former convention. [Shimizu](https://zenodo.org/records/23244603) reports the next height. The latter verification was not rebuilt here.
- [Bhattacharjee and Bhattacharya](https://zenodo.org/records/23645724) give the Liu–Jiang entropy endpoint used in the project. The separate [strict 0.3850905 frequency preprint](https://hexagonmath.org/2612.00374v1) gives a stronger frequency statement. One cannot directly substitute this number for a scalar functional inequality in the project’s sparse proof.
- The [project drafts at the audited revision](https://github.com/long-mathematics/frankl-union-closed-sets/tree/2711ed46e434b5f293715d8cf8d6cf1a8dec611d) give $m>5.26931742202774\,q$ and $m<(17/48)2^q$. Their separate small-size exclusion gives $m\ge95$ with the [twelve-point result](https://ipsitransactions.org/journals/papers/tir/2017jan/p9.pdf) and $m\ge109$ with the fourteen-point input. These statements are recorded for context. Sections 1–3 require none of them.

### Consequence for the next search

On fifteen distinct columns the search for a counterexample of at most 230 members needs only disjoint triples. There can be at most five. Up to relabelling, the triple layer in this range has just six possibilities according to its cardinality from zero to five. For 231–268 members the triples form a linear hypergraph of maximum degree at most two. Above those sizes, the parity and linear cuts remain available. A search covering only the overlapping cases would leave a potentially large part of the problem untouched.
