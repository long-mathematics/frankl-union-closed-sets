# Directional witnesses and block compression

Research draft for independent review, 10 December 2026. The results below do not establish the terminating face-or-compression lemma or Frankl's conjecture. They complement the [recursive residual entropy note](recursive.md).

## 1. Exact projection accounting

For a regular counterexample with m rows and common frequency p<1/2 put γ=m(1/2−p). Project onto a nonempty retained coordinate set, obtaining m−r distinct rows. Pick one original representative per projected row. If z_i counts discarded rows omitting retained coordinate i, its new degree is pm−r+z_i. The projection remains a counterexample if z_i<r/2+γ for every retained coordinate. It has strictly smaller maximum frequency if z_i<(1−p)r for every retained coordinate. The same deficit bound with γ=m/2−max_i d_i applies to irregular counterexamples.

A vertex-disjoint full b-face with s surviving directions accounts for at least 2^b−2^s duplicate rows; these lower bounds add over disjoint faces.

## 2. Directional edge multiplicities

For any Boolean family of m distinct rows, let r_i be the number of edges in direction i. Then
```math
\sum_{i:r_i>0} f(r_i)\le m-1,\qquad f(s)=\frac{2s-1}{1+\log_2 s}. \tag{1}
```
Apply downward coordinate compressions until obtaining a downset D. A compression preserves edge counts in its own direction and cannot decrease them in another (the intersection size of two binary fibers cannot decrease when both become initial segments). Each nontrivial compression decreases total row size, so the procedure terminates. The link of i in D has s_i≥r_i members. For a nonempty downset L of size s and t∈[0,1],
```math
\sum_{A\in L}t^{|A|}\ge s^{\log_2(1+t)}.
```
Split into two downsets of sizes a≥b and induct. For λ=log_2(1+t) the needed inequality is 1+t x^λ≥(1+x)^λ, x=b/a∈[0,1]. At 0 and 1 equality holds, and the derivative has at most one interior sign change, from positive to negative, as seen by comparing t with (x/(1+x))^{1−λ}. The cases t=0,1 are immediate. Integrating over t from zero to one gives ∑_{A∈L}1/(|A|+1)≥f(s). Sum this inequality over links: every nonempty member of D contributes exactly one. Monotonicity of f follows also from its integral representation. This proves (1). Disjoint equal-size Boolean blocks sharing only the empty row give equality.

In particular |{i:r_i≥K}|≤(m−1)/f(K); hence most directions of a sparse family can be forced to have bounded multiplicity by taking K large enough.

### Linear compression at fixed deficit

Assume a counterexample has all co-singletons and the top (true of a regular separating counterexample), m≤Cn and p≤1/2−ε, ε>0. Deleting coordinate i merges exactly r_i pairs, including the top and its i-co-singleton. Every retained degree loses at least one, so the new absolute deficit is ≥γ+1−r_i/2. Co-singletons persist under projection, even if regularity does not.

Choose an integer K>2 with f(K+1)>2C. By (1), while at least n/2 coordinates remain there is a direction with at most K edges. Successively delete
```math
\ell=\min\{\lfloor n/2\rfloor,\lfloor\varepsilon m/(K-2)\rfloor\}
```
directions, keeping a nonempty ground set (for n=1 there are no deletions). The total deficit loss is ≤ℓ(K−2)/2≤εm/2. The projected counterexample has maximum frequency at most 1/2−ε/2. For fixed positive ε and bounded C this removes a linear number of coordinates and rows. It spends part of the frequency deficit; repeated application alone does not guarantee a contradiction.

## 3. Multiple-witness compression

Assume a regular separating family, and for each witness direction i∈I choose an edge (T_i\{i},T_i). Let
```math
B=\bigcap_{i\in I}(U\setminus T_i),\qquad G=\{A\in F:I\nsubseteq A\}.
```
Here I is nonempty and disjoint from B. For rows avoiding i, union with its edge gives another i-edge; the projection to B has at most r_i values, and the i-co-singleton supplies the common value B for every witness. Thus
```math
|\pi_B G|\le h:=1+\sum_{i\in I}(r_i-1).
```
Partition the columns of B by their signatures on these at most h distinct projected rows. There are at most 2^h classes. Retain one coordinate per class and all coordinates outside B, deleting k≥|B|−2^h coordinates.

The projection is injective on G because every row in G is homogeneous on these classes. All witness directions are retained, so a row in G cannot collide with a row containing I. Let E=F\{U,U\{i}:i∈U} and
```math
K_I=|\{A\in E:I\subseteq A\}|.
```
Choose the top and surviving co-singletons as representatives of shell fibers. Exactly k discarded shell rows contain every retained coordinate; every other discarded row is exceptional and counted by K_I. In fact, a good residual row cannot collide with any shell row: a shell row with I present has the wrong witness pattern, and one missing a witness belongs to G, on which projection is injective. If s≤K_I additional rows are discarded, the projected family has m−k−s rows and every retained degree is at most pm−k. Thus
```math
\gamma'\ge\gamma+(k-s)/2,\qquad
p-p'\ge\frac{(1-p)k-ps}{m-k-s}. \tag{2}
```
When k>0, the projection preserves a counterexample if K_I<k+2γ, and strictly improves the frequency if p K_I<(1−p)k. This construction bounds the exceptional rows by one joint containment event, rather than by the union of many pairwise clone defects.

## 4. Moment criterion and uniform improvement

Let L be a nonempty set of directions having r_i≤R and choose an edge with top T_i in each direction. Define scores
```math
a_j=\frac{|\{i\in L:j\notin T_i\}|}{|L|},\qquad
b_A=\frac{|A\cap L|}{|L|}.
```
Sample t≥1 witnesses independently, with replacement, and let I be their distinct directions. Then E|B|=∑_j a_j^t and E K_I=∑_{A∈E} b_A^t, while h≤1+t(R−1). In particular, if
```math
\sum_{j=1}^n a_j^t>2^{1+t(R-1)}+\frac{p}{1-p}\sum_{A\in E}b_A^t, \tag{3}
```
some witness sample has a positive frequency-improving numerator in (2), and k>0. Equivalently every family resistant to strict frequency-decreasing projection must satisfy the reverse moment inequality for every t and every such witness selection.

For a sequence with m/n≤C and p≤1/2, suppose at least αn coordinates have a_j≥a, and all but o(n) residual rows have b_A≤b, where α>0 and a>b≥0 are fixed, and R is bounded. Choose fixed t so αa^t>Cb^t. Equation (3) then has a linear positive margin, so some projection improves the maximum frequency by an amount bounded away from zero (divide the linear margin in (2) by at most Cn). This statement avoids the need for an attained frequency infimum, provided the hypotheses and the margin are uniform along the sequence. Neither those hypotheses nor the reverse alternative follow merely from bounded m/n.

## 5. Affine-rank compression

Use the residual incidence matrix augmented by the constant column. If its rank is below n+1, choose a nonempty coordinate subset J whose columns together with the constant span the residual affine column space. (For a counterexample the residual contains at least two distinct rows; in approximate versions explicitly retain a nonempty J.) Write k=n−|J|>0. Projection is injective on the residual. Prefer residual representatives, then shell representatives. At least k shell rows must be discarded; the number of discarded rows missing a retained coordinate is at most one. If r=1, the only discarded row lies in the top projection fiber, so z_i=0. Otherwise z_i≤1≤r/2. In both cases p'<p for p<1/2. A projection-resistant regular counterexample therefore has full residual affine rank.

For the robust version, remove K exceptional residual rows and choose k>0 coordinates dispensable in the affine column space of the remaining good rows. Keep good representatives first, shell second, exceptional last. Exactly k shell redundancies arise from deleted-coordinate co-singletons; there may also be s further discarded shell rows colliding with good rows, and t≤K discarded exceptional rows. Thus r=k+s+t. For any retained i, its discarded shell omissions are at most one and are zero if s=0. Hence
```math
\gamma'\ge\gamma+(k+s-t)/2-\mathbf1_{s>0}
\ge\gamma+(k-K-1)/2. \tag{4}
```
A conservative sufficient condition is K<k+2γ−1; when s=0 it improves to K<k+2γ. The exact criterion in Section 1 is preferable at the boundary. This one-row correction is necessary in the accounting proof: a surviving co-singleton might collide with a good residual row. The unqualified strict condition K<k+2γ is not established for arbitrary affine compression. The stronger witness criterion (2) does not have this extra collision problem.

## 6. Cyclic obstruction to single-coordinate deletion

On Z/10Z, let H be the intersection closure generated by the translates of {1,2,4,7,9}, all singletons, the empty set and the full set. Take F={U\A:A∈H}. The independent verifier constructs these families directly. It finds m=42 and all ten degrees equal to 29. Every direction has five edges, three of the direction-i edges omitting i+3 (mod 10). Deleting i gives 37 rows and degree 27 at i+3, and 27/37>29/42. Thus no single-coordinate deletion is frequency-nonincreasing, even in a regular separating union-closed family. This example is above half; it is not a counterexample to a possible safe-deletion theorem restricted to sub-half frequencies.

## 7. Open face-or-compression problem

The remaining task is to turn failure of the moment criterion into strata that carry a large incidence credit on the coordinates carrying residual entropy, or a robust affine-rank reduction. Equations (2)–(4) in [recursive.md](recursive.md) retain the needed entropy-weighted statistics. One possible route is a weighted, adaptive witness selection and a majorization inequality relating the high moments of b_A to those weighted incidence scores. The existing tournament argument is a first instance of that type.

A terminating proof must show either an entropy contradiction or an indefinitely repeatable progress measure, such as a strict frequency improvement uniform in an extremizing sequence. A smaller projection with a deteriorating frequency bound does not by itself suffice, and projection may lose regularity. Re-regularizing without tracking size or a suitable potential does not establish termination. No such global progress theorem is proved here.
