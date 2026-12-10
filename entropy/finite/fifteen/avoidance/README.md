# Members disjoint from a triple

In a fifteen-point strict counterexample, every three-element member $S$ would have **at least 32 nonempty members disjoint from it**, with union of size **at least eight**. This conclusion holds on any normalized ground of $q\ge15$ points whenever this union has at most twelve points. Without the twelve-point support bound the argument gives at least **30** disjoint nonempty members, with stronger dimension-dependent bounds below. The count 32 uses the four-point avoidance lemma, Peng’s small-family results and the 25 finite exclusions in this directory. [Four-point avoidance, §4](../../fourteen/context/frankl_restrictions.md) · [Peng’s paper and certificates](https://doi.org/10.5281/zenodo.24386036)

Normalize the original union-closed family by identifying identical nonzero incidence columns, discarding points outside its union and adjoining the empty set. These operations preserve strict failure and all nonempty rows up to relabeling and twin identification. A singleton member would force its point into at least half the rows. For a two-element member, taking unions injects the rows missing both points into the rows containing both, so the two frequencies sum to at least the family size. Thus any triple in a strict counterexample survives as a triple on the normalized ground. An exterior twin of one of its points is impossible because the triple itself separates them.

Let $e=q-3$ be the number of exterior points. Let $H$ consist of the $d$ nonempty members disjoint from $S$, together with the empty set. Write $B=\bigcup H$ for its support **before** identifying points that are twins only in $H$. Write $r$ for the number of distinct nonzero columns **in** $H$. Thus $r\le |B|\le e$, and identifying those twins preserves $|H|=d+1$ and its maximum degree $\Delta(H)$.

## Omission bounds in larger dimensions

For an exterior point $x$, let $u_x$ count nonempty members of $H$ omitting $x$. Choose $p$ of maximum frequency in $H$, breaking ties by full-family frequency. Then $u=u_p=d-\Delta(H)=\min_x u_x$. The original Asaka-Astronage affine certificate on at least ten exterior columns excludes $23u-22e\le29$ for $u\ge1$. The preceding trace inequality excludes $u=0$. The number of columns in this bound is $e$ in the normalized original family. All exterior columns remain distinguishable on the exterior projections of all members, whereas restriction to $H$ may merge columns. The separate transfer at $e=12$ excludes $u=13$, which the affine bound alone allows. Consequently, for every exterior point in a strict counterexample with $q\ge15$,

$$
 u_x\ \ge\ K(e)=\max\!\left(14,\left\lceil\frac{22e+30}{23}\right\rceil\right).
$$

The original 53-leaf affine certificate and the twelve-exterior-point transfer support this formula. The shorter 1,776-leaf certificate specializes to eleven exterior points. [Original proof and archives](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/RESEARCH-2026-11-28.md) · [Transfer proof](../../fourteen/context/frankl_restrictions.md) · [Row audit](../../fourteen/context/audit_avoid_four_14_15.py)

Whenever Frankl’s inequality holds for $H$, combining $\Delta(H)\ge(d+1)/2$ with $\Delta(H)\le d-K(e)$ gives $d\ge2K(e)+1$. Two consequences follow.

* If $r\le14$, the fourteen-point theorem applies directly to the compressed $H$. In particular, $r\le12$ suffices using the published twelve-point theorem. [Fourteen-point replay](../../fourteen/) · [Twelve-point theorem](https://ipsitransactions.org/journals/papers/tir/2017jan/p9.pdf)
* In arbitrary dimension, validity through $C$ members gives $d\ge\min(C,2K(e)+1)$. Indeed, either $d+1\le C$ and the argument applies, or $d\ge C$. One may take $C=50$ by the twelve-point theorem and the Roberts–Simpson lower bound, or $C=62$ with Peng’s verified supplement. Also $d\ge K(e)+1$, since a point in $B$ occurs at least once. [Roberts–Simpson, Theorem 4](https://ajc.maths.uq.edu.au/pdf/47/ajc_v47_p265.pdf) · [Peng, Theorem 1.1 and the small-family bound](https://doi.org/10.5281/zenodo.24386036)

In particular $d\ge29$ with no restriction on $|B|$. Peng’s five-column argument below excludes $d=29$ in every dimension, giving $d\ge30$. At $q=17$, $K(14)=15$ already implies $d\ge31$. Equality would give $|H|=32$ and $\Delta(H)\le16$, hence exactly five distinct nonzero columns by Peng’s theorem. All 32 masks on those columns would occur. Each of the five singleton masks would require at least three points in $B$, exceeding the fourteen exterior points. Thus $d\ge32$ also holds at $q=17$. For $q\ge18$, the inequality $K(e)\ge16$ gives $d\ge33$. For each $x\in B$ there are at most $2^{|B|-1}-1$ nonempty subsets of $B$ missing $x$. Thus $|B|\ge1+\lceil\log_2(K(e)+1)\rceil$, in addition to the uniform support bound below.

### Consequences for the other bounds in this repository

The general counterexample-size bound of 137 gives $d\ge\min(136,2K(e)+1)$. Indeed, $H$ either satisfies the conjecture or is itself a counterexample of size $d+1\ge137$. At $q=60$, for example, $e=57$, $K(e)=56$ and $d\ge113$. If $r=15$ the corresponding cutoff is 146, and at $r=16$ it is 138. The rank certificates themselves use the older bound $d\ge29$. The density theorem also gives $d\ge 2K(e)+1$ whenever $d+1\ge (17/48)2^r$. [Rank certificates](../../rank-extension/README.md) · [Density theorem](../../../../density/README.md)

Any guaranteed largest frequency $\alpha$ for families the size of $H$ yields $d-K(e)\ge\Delta(H)\ge\alpha(d+1)$. Thus $d\ge\lceil(K(e)+\alpha)/(1-\alpha)\rceil$, without the saturation at a fixed member-count cutoff. The published dimension-free bound permits $\alpha=(3-\sqrt5)/2$ at all sizes. The strict finite-size bound in the weighted-pairs work gives $d>(5K(e)+2)/3$ whenever $d+1\le10^{46}$. These are further consequences for large exteriors. [Alweiss–Huang–Sellke](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v31i3p35) · [Finite-size frequency table](../../../README.md)

## Size of the union

Asaka-Astronage used the following 98-versus-72 count for fourteen points in the section on the intersections of triples (line 35 of the archived 三元成員の交わり.md). It applies whenever the exterior omission bound is at least 14. If $|B|\le7$, enlarge $B$ to a seven-point set $W$ disjoint from $S$. Summing the 14-omission bound over $W$ gives $\sum_{\varnothing\ne A\in H}(7-|A|)\ge98$. On these seven points there are at most three three-element members, nine four-element members and thirteen five-element members. Exceeding any of these counts would give a Frankl-complete subsystem. At most seven members have size six. The same sum is therefore at most $4\cdot3+3\cdot9+2\cdot13+7=72$, a contradiction. The full cube $\{B\cup A:A\subseteq S\}$ supplied by the triple-fibre lemma thus starts at rank at least eight. [Asaka-Astronage’s fourteen-point archive](https://github.com/Asaka-Astronage/frankl-union-closed/blob/f6c5304624a72fa9197aeb635c99405a8d496ed9/frankl-14-publication.zip) · [Pulaj, Corollary 12](https://arxiv.org/abs/1903.02317) · [Pulaj and Wood, four- and five-set bounds](https://arxiv.org/abs/2301.01331) · [Full-cube argument](../../fourteen/context/frankl_restrictions.md)

## Excluding 29 universally and 30–31 on support of size at most twelve

In $H$ identify points with identical nonzero columns. Each remaining point corresponds to a nonempty block of original points, and the sum of block sizes equals $|B|$. Only the exclusions of $d=30,31$ below use $|B|\le12$. This identification preserves row counts, degrees and union closure. If $d=29$ or $30$, Peng’s Theorem 1.3 applies because $\varnothing\in H$, $|H|\ge29$ and $\Delta(H)\le16$. It gives exactly five distinct nonzero columns. [Peng, Theorem 1.3](https://doi.org/10.5281/zenodo.24386036)

* At $d=29$, two rows of the five-dimensional cube are missing. Neither can have size at least three. Otherwise at most one of its immediate predecessors is present, since any two have union equal to that missing row. This would require at least three missing rows including the row itself. Thus the two missing rows cover at most four points, leaving a point of degree 16. The cap is 15.
* At $d=30$, one cube row is missing. It must be a singleton by the same predecessor argument and the presence of the empty set. Each of the four remaining singleton rows represents at least three original points. The fifth block needs another point, requiring at least thirteen points in $B$.
* At $d=31$ and $|B|\le12$, $H$ has 32 rows and maximum degree at most 17. Peng’s Proposition 6.2(a) gives at most seven distinct nonzero columns. At least five columns are needed for 32 rows. Five would give the full cube and require at least fifteen original points from its singleton rows. In each of the remaining dimensions $k=6,7$, Theorem 1.3 forces maximum degree exactly 17. [Peng, Proposition 6.2](https://doi.org/10.5281/zenodo.24386036)

Choose a point $t$ of degree 17. The subfamily omitting $t$ has 15 members. Choose a point $p$ of maximum degree $b$ within that subfamily, with column maximal under inclusion in $H$. Such a choice exists because a strict dominator has at least the same degree there and cannot be $t$. The twelve-point theorem gives $b\ge8$. Let $j$ be the number of rows containing both points. The columns of $p$ and $t$ are maximal. For every $i$, the union $M_i$ of the members omitting $i$ is a member, and it omits $h$ precisely when the column of $h$ is contained in the column of $i$. All $M_i$ and the top are distinct. Thus $p,t$ occur together in the top and in the $k-2$ rows $M_i$ for $i\ne p,t$, so $k-1\le j\le17-b$. These conditions give 15 cases at $k=6$ and 10 at $k=7$. [Peng, Lemma 2.3](https://doi.org/10.5281/zenodo.24386036)

The formula for each case has one Boolean variable per mask on $k$ points. Empty and full masks are selected. Every pair of selected masks forces its union. The four layer sizes, in order of membership in neither point, $p$ alone, $t$ alone and both, are $15-b,b,17-j,j$. Every ordinary point has degree at most 17 overall and at most $b$ in the subfamily omitting $t$. A differing row witnesses each pair of distinct columns. Number the ordinary points in order of nondecreasing degree, followed by $p,t$. The row $M_i$ for an ordinary $i$ contains every later ordinary point, since a distinct column of equal or larger degree cannot be contained in its column. It also contains $p,t$ by maximality. The formula requires a witness row for each such omission.

For each column use two more bits indicating block size at least two and at least three. The second implies the first, their sum over all columns is at most $12-k$, and a selected singleton forces its second bit. For a selected pair at least one column has its first bit. Every putative $H$ supplies these bits from its original blocks, even when some blocks have size greater than three. The independent checker verified unsatisfiability in all 25 cases.

## Reproduction

Use Python 3.10 or newer, `python-sat==1.9.dev27`, `kissat` (tested with 4.0.4) and `drat-trim` on `PATH`. The program builds each CNF, compares its SHA-256 digest with the manifest, asks Kissat for a proof and verifies it with DRAT-trim. It uses a temporary directory by default. `--directory` retains all generated inputs, proofs and logs. [CNF generator and proof replay](check.py) · [CNF digests](cnf.sha256) · [Kissat](https://github.com/arminbiere/kissat) · [DRAT-trim](https://github.com/marijnheule/drat-trim)

```sh
python -m pip install 'python-sat==1.9.dev27'
python check.py --jobs 4
```

The final line is `All 25 DRAT proofs verified.` With retained files the following independently checks any one proof.

```sh
drat-trim generated/q7-b9-j8.cnf generated/q7-b9-j8.drat
```

We also retrieved the eight parts of Peng’s supplement, checked each against Zenodo’s checksum, and ran its unmodified `verify_all.py` on this workstation. It regenerated the cases, verified the chain through 62, and reported `second checker: all 77 proofs accepted`. To reproduce the upstream checks, extract the eight `union-closed-62-part*` archives into the same directory, install `python-sat` and `scipy`, then run `python union-closed-62/verify_all.py` with `g++` on `PATH` and Python assertions enabled. The arguments deriving the reductions remain mathematical inputs to these certificate checks. [Versioned supplement](https://doi.org/10.5281/zenodo.24386036)
