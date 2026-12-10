# Gram bounds with a choice of known vectors

Suppose an object belongs to one of finitely many cases $i$. In case $i$ let $v_{i,a}$ denote vectors with unknown Gram entries, and let $w_{i,b}$ denote vectors with a known Gram matrix $K_i$. The vectors compared within a case belong to a common real inner-product space. A missing vector is represented by zero. Let $Y$ denote the unknown-to-unknown inner products and $Z$ the unknown-to-known inner products. These may be linear expressions in the counting variables of the problem.

**Theorem.** Introduce nonnegative selectors $\lambda_i$ with $\sum_i\lambda_i=1$. Every admissible object satisfies
$$
\begin{pmatrix}
Y & Z\\
Z^\mathsf{T} & \displaystyle\sum_i\lambda_i K_i
\end{pmatrix}\succeq0
$$
with the selector of its actual case equal to one. The same condition holds for every convex combination of admissible conditional moment data with those weights.

For a single object the displayed matrix is its Gram matrix. For a convex combination, use the direct-sum vectors $\bigoplus_i\sqrt{\lambda_i}\,v_{i,a}$ and $\bigoplus_i\sqrt{\lambda_i}\,w_{i,b}$. Their pairwise inner products give the three displayed blocks. Thus allowing the selectors to be fractional retains every valid case and its convex combinations. A feasible fractional solution of the relaxation need not arise from actual objects.

Each integer test vector $(x,y)$ also gives a linear inequality
$$
x^\mathsf{T}Yx+2x^\mathsf{T}Zy+\sum_i \lambda_i\,y^\mathsf{T}K_i y\ge0 .
$$
When the unscaled entries are integer counts or linear combinations with integer coefficients, this version can be combined with other rational inequalities and checked in exact arithmetic.

## Known subfamilies

In a union-closed family on $n$ points, fix a harmonic degree $\ell$ of the rank model. For a residual rank $a$, take $v_a$ to be the sum of the projected incidence vectors of its residual members. In case $i$, suppose a finite subfamily $D_i$ of actual members is known, and sum its vectors within each rank $b$ to form $w_{i,b}$. If $g_\ell(a,b,u)$ denotes the integer kernel for two sets of ranks $a,b$ and union rank $u$, then
$$
K_i(b,c)=\sum_{S\in D_i:\,|S|=b}\;\sum_{T\in D_i:\,|T|=c}g_\ell(b,c,|S\cup T|).
$$
Let $P_{a,b,u}$ count residual-to-$D_i$ ordered pairs with those ranks. The cross entry is $Z_{ab}=\sum_u g_\ell(a,b,u)P_{a,b,u}$. The theorem applies whenever the appropriate pair counts are available as linear moments, or counted by additional variables with necessary linear constraints. The $D_i$ may differ in size and shape and may overlap the residual rows. Such overlap affects the calculation of $P$ and any pair-capacity inequalities. The Gram identity itself permits it.

The column-order implementation uses the full set and the $n$ maximal omission rows as $D_i$. Each candidate star partition supplies its own complete layer products $K_i$. The selector is the same variable used for the order’s rank counts and marked pair totals. This retains marked layers whose membership and products vary across candidate orders. A prescribed cube of known family members is another possible $D_i$ if its residual-to-cube counts are available. [Exporter and marked products](../../../fifteen/solver/conic_build.py) · [Linear order and pair constraints](../../grouped-cones/export.py) · [Known cube example](../../sixteen151/one-triple/disjoint-cube/README.md)

## Layer selection and numerical normalization

The exporter computes $K_* = \sum_i K_i$ with equal unit weights to select a common list of independent layers. Exact rational elimination on this positive-semidefinite matrix selects a nonsingular principal submatrix. A dependence in $K_*$ is a dependence of the direct-sum layer vectors, so its coefficients give the same relation in every case. Layers absent in every case drop out. Layers absent only in some cases can remain, and no operation divides by a selector.

Restricting the displayed condition to the retained rows and columns is always necessary. If cross entries for an omitted dependent layer are stored separately and an exactly equivalent full block is wanted, impose the same linear dependence on those cross entries. The implementation uses the retained principal submatrix. The other counting rows continue to constrain all stored pair counts.

For a layer $a$ at harmonic degree $\ell$, write $s_a=\sqrt{g_\ell(a,a,a)}$ in its supported range $\ell\le a\le n-\ell$. If $L>0$ is the number of residual members, the exported entry for layers $a,b$ is the raw entry divided by $L s_a s_b$ in all three blocks. This scales each vector by $1/(\sqrt L s_a)$ and preserves positive semidefiniteness. The emitted constraint is affine in the unknown moments and selectors. [Rank kernel and residual counts](../../../rank-entropy/rank.tex)

## Closed formula for the marked family of a star order

Let $s_b$ denote the number of marked $b$-sets, including the top at rank $n$. For fixed $b,c$ let $T_{bc}(u)$ count ordered marked pairs of those ranks with union size $u$. Put
$$
D=\mathbf1_{b=c}s_b,\qquad
E=\mathbf1_{b<n-1,\ c=n-1}(n-b-1)s_b+
  \mathbf1_{c<n-1,\ b=n-1}(n-c-1)s_c .
$$

| Ordered pairs | Multiplicity | Union size |
| --- | ---: | ---: |
| A mark paired with itself | $D$ | $b$ |
| The omission of a nontrivial star center paired with the omission of a leaf of that star, in the prescribed orientation | $E$ | $n-1$ |
| All other pairs | $s_bs_c-D-E$ | $n$ |

Contributions with the same union size are added. The complement of a mark is either empty (the top), a whole star (when its center is omitted), or a singleton leaf. Distinct nonempty complements are disjoint unless one is a nontrivial star and the other is one of its leaves. In that case their intersection is the omitted leaf, so the union of the two marks has size $n-1$. A star omitted by a rank-$b$ mark has $n-b-1$ leaves. This proves the table, including the diagonal and coatom cases.

In particular, the complete marked block $K(b,c)=\sum_u T_{bc}(u)g_\ell(b,c,u)$ depends only on first and second marked-rank moments. With order selectors, replace $s_b,s_c,s_bs_c$ by their respective weighted averages in the table. The average product is required even when the averages of the two counts are known. An expression assigned to a union size outside $[\max(b,c),\min(n,b+c)]$ has zero multiplicity for a realizable pair of layers. Omit those terms when evaluating the kernel. [Integer coefficients and histogram checker](mark_products.py)

This formula also yields a polynomial-size necessary relaxation with no order selectors. Introduce $s_b$ and symmetric $Q_{bc}$ for the first moments and product moments of the counts, respectively. Substitute $Q_{bc}$ for $s_bs_c$ in the table and impose its histogram nonnegativity and zero at impossible union sizes. Necessary consistency conditions include
$$
\begin{pmatrix}1&s^\mathsf{T}\\s&Q\end{pmatrix}\succeq0,\quad
Q_{bn}=s_b,\quad
\sum_c Q_{bc}=(n+1)s_b,\quad
s_n=1,\quad \sum_b s_b=n+1 .
$$
For one order take $Q=ss^\mathsf T$; averaging proves each condition for mixtures. Substituting the table then supplies the entire marked block in the Gram theorem, using $O(n^2)$ moment variables. Additional valid relations can link these variables to residual-to-marked counts. The 18-point input in this directory uses explicit selectors, which impose the exact realizable first and second moments for its list of orders. The [order-free moment implementation and numerical comparison](../order-moments/README.md) also exclude all three 141-member triple-free cases.
