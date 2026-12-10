# A local frequency bound at incidence girth fourteen

The starting point is the [high-girth argument in the linked repository](https://github.com/1337isnot1337/solved-conjectures/blob/c55315795107a6066f6203446ec8d0b6c2398fc2/results/frankl-generator-families/HIGH-GIRTH.md). It gives a frequency of at least $.518208$ under incidence girth at least 16, with a separate theorem for large linear generators. We allow the outer branches to meet, while giving up eight millionths in the common bound.

**Theorem.** Suppose all generators have size $k\ge3$, each ground point occurs in exactly three generators and the bipartite incidence graph has girth at least 14. Every point belongs to more than $2591/5000=.5182$ of the distinct unions, counting the empty union.

**Local version.** It suffices for the individual point $o$ that its radius-six ball is a tree and every vertex at distance seven has at most one neighbor in each of the three branches at $o$. The degree must be three at distances $0,2,4$, and $k$ at distances $1,3$. Degrees from distance five onward are arbitrary. Girth at least 14 implies the two graph conditions. Two paths to distance six could create a cycle of length at most twelve, and a shared neighbor at distance seven within a single branch would also give a cycle of length at most twelve.

## 1. A distribution that keeps the boundary dependence

For a union, take all the points outside it and all generators contained in it. These form a maximal independent set in the incidence graph. Conversely, in a maximal independent set every unselected point is covered by a selected generator, and all generators avoiding the selected points must be selected. This is a bijection. Occupation of $o$ therefore means absence from the union.

Condition on the occupation bits of all vertices at distances at least seven, using an extendible exterior configuration. In a branch, let $a$ count configurations with the top vertex occupied, $b$ those with it unoccupied and dominated by a child, and $c$ those with it unoccupied and requiring domination by its parent. For children with triples $(a_i,b_i,c_i)$ the triple is

$$
 a=\prod_i(b_i+c_i),\qquad
 b=\prod_i(a_i+b_i)-\prod_i b_i,\qquad
 c=\prod_i b_i. \tag{1}
$$

An occupied distance-seven vertex forces each adjacent distance-six vertex unoccupied and dominates it. A distance-seven vertex unoccupied and undominated from farther away requires at least one adjacent distance-six vertex to be occupied. This last condition can couple distinct branches.

Temporarily pin all distance-six bits. For each of the three branches use the pins and the exterior occupations to compute its triple at distance one by (1), initially ignoring domination requirements of distance-seven vertices. At distance six the pinned triple is one of the three coordinate vectors or zero in case of a conflict. Keep just pin patterns satisfying all distance-seven requirements. For each remaining pattern, write

$$
 v_j=a_j+b_j,\quad x_j=(b_j+c_j)/v_j,\quad y_j=b_j/v_j
$$

at branch $j$. All nonzero triples here have $v_j>0$ by the cones below. A zero branch contributes nothing and may be omitted. Give each pin pattern probability proportional to $\prod_{j=1}^3 v_j$. Under this auxiliary law the actual conditional occupation probability of $o$ is

$$
 \frac{\mathbb E\prod_j x_j}
 {\mathbb E\prod_j x_j+1-\mathbb E\prod_j y_j}.
$$

Indeed the numerator before normalization counts occupied-root extensions, and the other term counts unoccupied-root extensions with at least one occupied child. Thus it suffices to show, for $\alpha=2591/2409$,

```math
\alpha\,\mathbb E\prod_j x_j+\mathbb E\prod_j y_j<1. \tag{2}
```

## 2. Two different polygons

Let $P$ denote the polygon of normalized branch vectors $(x,y)$ obtained by starting with the three coordinate rays at distance six and propagating the generated cones inward using (1). Let $Q$ denote the corresponding polygon starting at distance seven. The coordinate chart divides by $a+b$, so normalized cone vectors are convex combinations of normalized rays.

For completeness, one inward step with any positive number of children sends the full nonnegative cone into the cone of $(1,0,0),(0,1,0),(1,0,1)$. A second step sends these rays into the cone of $(0,1,0),(1,0,1),(1,1,0)$. In both steps these are exactly the possible nonzero output rays on coordinate choices or previous rays, as is seen by multiplying $(b_i+c_i,a_i+b_i,b_i)$ componentwise. Zero children give $(1,0,1)$, already included. Thus for both $P$ and $Q$ the arbitrary degrees at distances five and six may be replaced by the nominal regular degrees when computing an enclosing cone. In the second cone all nonzero triples have $a+b>0$, a property preserved by (1).

The two polygons have different roles. For $Z_j=(x_j,y_j)$,

$$
 Z_j\in P,\qquad
 \mathbb E[Z_j\mid\text{pins in the other two branches}]\in Q. \tag{3}
$$

The first inclusion is immediate. For the second, after fixing the other branches any unsatisfied distance-seven condition forces a single bit in branch $j$ or makes that conditioning impossible. This uses the absence of repeated distance-seven neighbors within a branch. The conditions on the remaining distance-six bits thus act separately. Summing over them gives each distance-six vertex one of the messages $(1,0,0),(0,1,0),(1,0,1)$ or zero, depending on whether it is forced occupied, forced unoccupied with domination, or free. By multilinearity the branch triple summed over the admissible pins belongs to the cone defining $Q$. Normalizing this sum by its total $a+b$ gives exactly the conditional mean in (3) because the auxiliary weight in this branch is $v_j$.

## 3. Exact verification of the dependent product estimate

For $5\le k\le11$, the simple coordinate bounds suffice. Repeatedly condition on the pins in the other branches in (3), using nonnegativity. With $x_* = \max_Q x$ and $`y_*=\max_Q y`$, this gives $`\mathbb E\prod x_j\le x_*^3`$ and $`\mathbb E\prod y_j\le y_*^3`$. The rational calculation in `verify.py` yields $`\alpha x_*^3+y_*^3<1`$.

For $k=3,4$ the coupling between $x$ and $y$ is important. Replace each $Z_j$ by a random vertex of $P$ with conditional mean $Z_j$, using independent randomizations conditional on all pins and using only that branch's vector for the randomization. Multilinearity preserves (2)'s left side. Conditioning on the other two randomized labels still leaves the mean in $Q$ by (3) and convexity.

Write $z_i=(x_i,y_i)$ for the vertices of $P$. For each unordered pair of labels, allowing repetition, the file `dual.json` supplies a two-dimensional vector $d_{ij}$ scaled by $10^{10}$. Define

$$
 C_{ij}(z)=d_{ij}\cdot z-\max_{q\in Q}d_{ij}\cdot q
$$

using the unscaled rational coefficients. The verifier checks for every unordered triple, allowing repetition,

$$
 \alpha x_i x_j x_l+y_i y_j y_l
 <1+C_{ij}(z_l)+C_{il}(z_j)+C_{jl}(z_i). \tag{4}
$$

Each correction has nonpositive expectation by conditioning on its two labels. This proves (2). The maxima of the left side of (4) minus the three corrections, rounded up to billionths, are $.999988560$ and $.993164523$ respectively. The coefficient tables were obtained by linear programming. The proof uses only the exact checks of (4).

The verifier computes cones by multiplying transformed vectors componentwise and retaining the convex hull of rays after each multiplication. Each operation is linear in a single input with the others fixed, so taking these hulls is valid. It uses integer determinants for orientation after dividing by the sum of the coordinates, then converts the final rays to the desired chart. The labels in the coefficient table follow this hull order. Run `python3 verify.py` with assertions enabled and both files in the same directory. No optimization package is required.

## 4. A direct bound for all larger generators

For $k\ge12$ work only with $Q$. Put $d=k-1$, $\tau=(3/4)^d$. If children have normalized coordinates $(x_i,y_i)$ and $r=\prod_i x_i$, $s=\prod_i y_i$, (1) becomes

$$
 x=\frac1{1+r-s},\qquad y=\frac{1-s}{1+r-s}.
$$

At distance five the second cone above gives the three normalized vertices $(1,1),(1,0),(1/2,1/2)$. At distance four each vertex has two children. Substitution of the six unordered pairs gives $x\le1$ and $y\le3/4$. Throughout the propagation $0\le y\le x\le1$.

At distance three we get $x-y\le\tau$ and $y\ge(1-\tau)/2>9/20$. At distance two, $r-s\le2\tau$, and therefore $x\ge(1+2\tau)^{-1}$ and $y/x=1-s<4/5$. At distance one this implies

```math
r\ge (1+2\tau)^{-d}\ge e^{-2d\tau}>1/3,
 \qquad s\le(4/5)^d r\lt r/10.
```

Indeed $2d(3/4)^d<1$ at $d=11$ and decreases thereafter. Thus every vector in $Q$ has $y\le x<10/13$. The coordinate bounds from Section 3 now prove (2) since $(1+\alpha)(10/13)^3<1$. They even give frequency greater than $1197/2197$ for these sizes under the local hypotheses.

Finally, averaging over exterior configurations proves the result for the uniform distribution on distinct unions. Omitting the empty union can only increase the frequencies.
