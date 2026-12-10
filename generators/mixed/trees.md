# Mixed generator sizes at incidence girth 16

**Claim.** Let a finite nonempty set of points and a family of generators have bipartite incidence graph of girth at least 16. Each point belongs to exactly three generators, and each generator has between three and nine points inclusive. Among the distinct unions, including the empty union, **some point occurs with frequency at least 0.5005**. If the sorted triple of incident generator sizes is the same at every point, the bound holds at every point.

This adapts [Davis's high-girth argument](https://github.com/1337isnot1337/solved-conjectures/blob/59ce1092a81f2fa8a6bb0f371c577007a6cbeae6/results/frankl-generator-families/HIGH-GIRTH.md). The extra step keeps track of which triples of sizes can occur under the hypothesis that no point reaches the target frequency. In particular one need not bound the frequency at an arbitrarily chosen point for the mixed-size conclusion.

For any union, its missing points and the generators it contains form a maximal independent set of the incidence graph. Conversely, each maximal independent set contains every generator missing all its selected points, and every unselected point must be covered by a selected generator. Hence these maps are inverse, and frequency is the unoccupied probability for a uniform maximal independent set.

Fix a point as root. Its radius-seven ball is a tree, as any extra edge would yield a cycle of length at most 15. Condition on any extendible occupancy assignment at distance seven or farther. Each boundary vertex is occupied, unoccupied and already dominated from outside, or unoccupied and requiring its parent. These three states give the three unit vectors of branch counts $(a,b,c)$ respectively. At interior vertices the same classes count choices on the descendant subtree, with domination from children in the second class. Independence and domination give

$$
 a=\prod_i(b_i+c_i),\qquad b=\prod_i(a_i+b_i)-\prod_i b_i,
 \qquad c=\prod_i b_i.
$$

At distance six the nonzero triples are $(1,0,0),(0,1,0),(1,0,1)$. At distance five, in coordinates $(r,s)=((b+c)/(a+b),b/(a+b))$, the possibilities are $(1,0),(1/2,1/2),(1,1)$. These seed all the generator messages at that distance. Above that level put $(x,y)=(\prod_i r_i,\prod_i s_i)$. The message to the parent is

$$
  T(x,y)=\left(\frac{1}{x+1-y},\frac{1-y}{x+1-y}\right).
$$

At the root there is no parent, so we seek a lower bound on $(1-y)/(x+1-y)$.

Let $P$ be a list of allowed point profiles, each a sorted triple of sizes. For each size $k$ present in $P$, keep a convex polygon $A_k$ enclosing all messages from a generator of size $k$ to its parent. Start with the seed triangle. Repeat the following pair of operations twice.

1. For a point whose parent generator has size $k$, for each allowed profile containing $k$ delete one copy of $k$. For the two remaining entries $i,j$, take coordinatewise products from $A_i,A_j$ and apply $T$. Enclose the union of these possibilities by a convex polygon $B_k$.
2. For each generator of size $k$, take coordinatewise products of $k-1$ messages from $B_k$ and apply $T$, giving the next enclosure $A_k$.

The final polygons concern the three children of the root. For any profile $(i,j,k)$ compute the root bound from $A_i,A_j,A_k$. Delete all profiles certified to meet the target. In a hypothetical counterexample to the claimed existence, none of the deleted profiles could occur, since the bound survives averaging over the conditioned exterior. Recompute with the smaller list. For a constant profile, when that profile is deleted the bound applies at every point.

**Integer verification.** Run `python3 trees.py` with assertions enabled. Each polygon stores vertices in units of $1/100000$. Coordinatewise products are separately affine, so it suffices to enclose products of vertices. The map $T$ sends any convex combination into the convex hull of the images since its affine denominator is positive on the vertices and reweights the combination proportionally to that denominator. Each generated rational point is enclosed by all four corners of its grid cell before taking a convex hull. The script checks denominator positivity. A hull is obtained by splitting each side of a baseline at a point of maximum signed height and recursing on the two outside regions. Remaining points lie inside the resulting triangle or on its boundary. At the root the target test is affine in $(x,y)$ after clearing the positive denominator. Vertices dominated in both coordinates may be skipped since increasing either coordinate can only lower the bound. The reported integer bounds round down in millionths.

For target 500500 the sizes of the lists before the successive deletions are
84, 83, 82, 79, 75, 71, 68, 65, 61, 57, 53, 50, 46, 40, 35, 27, 18, 11, 3.

**Larger range.** With girth at least 20, the same conclusions hold for sizes three through fourteen with target frequency 0.500001. The radius-nine ball is now a tree. When the radius-seven calculation cannot remove any profile, condition on occupancy at distance nine or farther instead, start from the same seed triangle at distance seven, and apply the pair of operations three times. This fallback is used only in the second verification. The 364 profiles are removed in 51 steps.
