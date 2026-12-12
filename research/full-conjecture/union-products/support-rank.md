# A rank bound for a partition into blocks

Research draft for independent review · 11 December 2026 · [Averaged inequality](equivalence.md) · [Restriction profiles](restriction-profiles.md) · [Integer checks](support_checks.txt)

**Theorem.** Partition the ground of a finite union-closed family $F$ into $b\ge1$ nonempty blocks. Write $m=|F|\ge2$. Draw a uniform member $X$ and write $S$ for the set of blocks it meets. In bits, set
$$
 L=\log_2 m,\quad K=H(S),\quad c=\max_i\Pr(i\in S).
$$
Let $r$ be the affine dimension over the reals of the incidence vectors of the possible $S$. Then
$$
 \boxed{\qquad
 2(1-c)(L-K)\ \le\ \frac{r}{r+1}L .
 \qquad} \tag{1}
$$
In particular if every block meets at most half the members,
$$
 \boxed{\qquad \log_2 m\ \le\ (r+1)H(S)\ \le\ r(r+1)\ \le\ b(b+1).\qquad} \tag{2}
$$
The blocks may be split in arbitrary ways within members. The empty set need not be present.

The [eight-block theorem](eight-blocks.md) excludes strict counterexamples altogether for $b\le8$.

A block with a union of incidence columns of size at most $m/2$ is eligible for (2). Every strict counterexample admits a partition of this kind into singletons. Even after grouping columns subject to the same cap, the number of remaining blocks must be at least
$$
 \left\lceil(\sqrt{1+4\log_2 m}-1)/2\right\rceil .
$$
The restriction is most useful when many points can be grouped. For example any partition into three blocks forces some block to meet more than half the members once $m>4096$. A block meeting more than half need not have an abundant point. In a counterexample this gives an obstruction to the **partition**.

## 1. A general interaction inequality

The proof works with any finite list of nonempty subfamilies $A_s\subseteq F$. For each give a set of allowed blocks $S_s$ such that every member of $A_s$ is contained in their union. Let $\mu$ be any probability law on the indices. Discard zero probabilities. Define
$$
 h_s=\log_2|A_s|,\quad p_i=\sum_{s:i\in S_s}\mu_s,\quad
 c=\max_i p_i .
$$
Here $r$ denotes the affine dimension of the incidence vectors of the $S_s$.

For each index read a uniform member of $A_s$ block by block in a fixed order. Write $w_{si}$ for the conditional entropy of its trace on block $i$ given all preceding traces. Thus $w_{si}\ge0$, it vanishes off $S_s$ and $\sum_i w_{si}=h_s$. For a specified subcollection of blocks their charges sum to at most the entropy of the projection there, by conditioning on fewer preceding traces. Consequently, for every pair $s,t$,
$$
 w_s(\overline{S_t})+w_t(\overline{S_s})
 \le\log_2 |A_s\vee A_t|\le L .
$$
Indeed the projections onto $S_s\setminus S_t$ and $S_t\setminus S_s$ can be chosen independently and both are visible in the output union. Only the last inequality uses closure.

Form the symmetric matrix
$$
 R_{st}=L-w_s(\overline{S_t})-w_t(\overline{S_s}).
$$
Its entries lie in $[0,L]$ and its diagonal is $L$. Write $W=(w_{si})$ and let $B$ have rows the indicators of the complements of $S_s$. Then
$$
 R=L{\bf1}{\bf1}^{\mathsf T}-WB^{\mathsf T}-BW^{\mathsf T}.
$$
The column span of $[{\bf1}\ B]$ has dimension $r+1$. On its orthogonal complement the quadratic form of $R$ vanishes. Therefore $R$ has at most $r+1$ strictly positive eigenvalues. Otherwise its positive eigenspace would intersect that orthogonal complement nontrivially.

Let $D$ be diagonal with entries $\sqrt{\mu_s}$. The same bound on positive eigenvalues holds for $DRD$ by the invertible change of variables. This matrix has trace $L$. Its positive eigenvalues thus sum to at least $L$. Cauchy-Schwarz and the entry bounds give
$$
 \frac{L^2}{r+1}\le\operatorname{tr}((DRD)^2)
    =\sum_{s,t}\mu_s\mu_t R_{st}^2
    \le L\sum_{s,t}\mu_s\mu_t R_{st}.
$$
It follows that
$$
 \boxed{\quad
 2(1-c)\mathbb E h_s
 \le 2\sum_i (1-p_i)\mathbb E w_{si}
 \le \frac{r}{r+1} L.
 \quad} \tag{3}
$$
Using just the nonnegativity of each entry would miss the factor $r/(r+1)$. Averaging only the diagonal would give a saving of $\sum_s\mu_s^2$, potentially exponentially small in the dimension.

## 2. Consequences

For the theorem take $A_s$ to consist of all members meeting exactly the blocks $s$, with $S_s=s$ and the label law induced by the uniform row. Conditional on its label the row is uniform in that class. Thus $\mathbb E h_s=L-K$ and (3) gives (1). An affine space of dimension $r$ has an injective projection onto some $r$ coordinates, by choosing independent columns of a basis matrix for its direction space. Its intersection with the Boolean cube has at most $2^r$ points, giving $K\le r$ and proving (2).

More generally let a random label $s$ specify an allowed set $S_s$ containing every block met by $X$, where $X$ stays uniform on $F$. The label need not be a function of $X$. Using all the possible members given each label in (3) gives
$$
 2(1-c)H(X\mid s)\le\frac r{r+1} L .
$$
Thus when the allowed-block probabilities are at most half, the label must reveal at least $L/(r+1)$ bits of the original row.

A useful variant separates blocks which meet more than half the rows. With $\bar w_i=\mathbb E w_{si}$ the second half of (3) gives
$$
 2\sum_i(p_i-1/2)\bar w_i\ \ge\ \frac L{r+1}-(L-\mathbb E h_s).
$$
For the exact-support partition, the parenthesis on the right is $K$. If a few blocks exceed the half threshold, only the within-class entropy charges on those blocks can contribute positively.

## 3. A finite reduction by maximal incidence columns

The incidence column of a point is the set of rows containing it. Call such a column maximal if it is contained in no strictly larger column. Count distinct nonzero columns, ignoring repetitions. Let $b_*$ count just the maximal ones. In every strict counterexample,
$$
 \log_2 m\le b_*(b_*+1).
$$
Assign each point to a maximal column containing its column, keeping a representative of each maximal column in its own block. The rows meeting a block are precisely the rows of its representative. Apply (2). There is no initial bound on how many other columns lie below a maximal one.

Conversely suppose the ground has a partition into $b$ blocks, each met by strictly fewer than half the members. Adjoin one fresh marker per block, present in exactly the members meeting that block. This is an injective map on rows preserving unions, since meeting a given block is an OR of the corresponding point indicators. Every original column is contained in a marker column. All frequencies are strictly below half after the extension and the new family has at most $b$ maximal columns. Assume throughout that the original union is nonempty.

Thus testing this partition problem at fixed $b$ is equivalent to testing Frankl with at most $b$ maximal columns. The latter has only finitely many reduced candidates. The row bound is explicit, and after collapsing equal columns and dropping unused points there are at most $2^m-1$ possible distinct nonzero incidence columns. This is a finiteness argument. The resulting search bound is very large.

## 4. Verification and limits

The [checker](check_support.py) tests (1) with exact affine dimensions and integer powers on small families and partitions. The proof is independent of enumeration. The [profile theorem](restriction-profiles.md) describes the strength of a related count using any number of private projections at once.

The estimate uses the probability a block is met, which can exceed every individual frequency inside it. It gives no general upper bound on the number of blocks needed to stay below half. The unrestricted conjecture remains open. This draft and software were prepared with AI assistance for independent review.
