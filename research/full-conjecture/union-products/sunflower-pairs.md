# Fixed weights for two sunflowers

Research draft for independent review · 11 December 2026 · [Sunflower theorem](sunflowers.md) · [Exact checks](sunflower_checks.txt)

Here we prove the simultaneous part of the [sunflower theorem](sunflowers.md). It gives one fixed weighting per family in an arbitrary mixture. This proof does not require the near-equality argument in that note.

Let $A,B$ consist of all unions of two sunflowers, each with nonempty core and at least 16 nonempty petals. Write $n_A,n_B$ for their numbers of petals, $\delta_i=2^{-n_i}$ for $i=A,B$, and $u=|A\vee B|$. Give each family weight $4\delta_i$ on a core marker and $1-4\delta_i/n_i$ on one marker from each petal, all chosen in advance. We prove
$$
 \log u\ge w(A)\cdot q(B)+w(B)\cdot q(A) \tag{1}
$$
in bits, with $q$ the vector of omission probabilities. Cores, petals and the two supports may overlap in arbitrary ways across the pair.

## 1. The counts to be proved

Classify the petals of $A$ relative to $B$.

* $e_A$ exterior petals have a point outside the support of $B$.
* $k_A$ hidden petals are contained in the core of $B$.
* $r_A$ internal petals are the rest. Each is contained in the support of $B$ and has at least one point in a petal of $B$.

Put $t_A=k_A+r_A$. Define the counts for $B$ symmetrically. Let $I_A=1$ if the core of $A$ has a point outside the support of $B$, and zero otherwise. Define $I_B$ symmetrically. Put
$$
 D=e_A+e_B+\tfrac12(r_A+r_B).
$$
The petal markers of $A$, before the discount in their weights, contribute at most $e_A+r_A/2+k_A\delta_B$. The core marker has omission probability at most $(1+I_A)/2$ in $B$. Hence
$$
 w(A)\cdot q(B)\le e_A+r_A/2+k_A\delta_B+2\delta_A I_A t_A/n_A .
$$
Here if $I_A=0$ we dropped the nonpositive correction, and if $I_A=1$ we used $1-(e_A+r_A/2+k_A\delta_B)/n_A\le t_A/n_A$.

After adding both bounds, it therefore suffices to prove
$$
 \log u-D\ \ge\ 2\delta_B(k_A+2 I_B t_B/n_B) \tag{2}
$$
and its version with $A,B$ exchanged, then average. We handle the case of no internal petals and hidden petals on at most one side directly at the end, without requiring (2).

## 2. Erasing both cores

Delete the union of the cores, retaining only points in the two supports. Let $N$ be the number of distinct projected outputs. We show
$$
 N\ge2^D. \tag{3}
$$
In addition, if a specified internal petal meets **at least two** opposite petals, we may raise the exponent by $1/4$.

Each exterior petal has a private point after projection, so its selection bit is observed in the output. Create a bipartite graph on the exterior and internal petals with an edge for each intersecting pair from opposite sides. Projected outputs record the Boolean OR of the two endpoint bits on every edge. Hidden petals have disappeared. All the bits may be chosen freely.

Fix independent fair bits on the exterior vertices. Call an internal vertex loose if all its neighbors are exterior. It can be read whenever any of its neighbors has bit zero. With $d$ neighbors this happens with probability $1-2^{-d}\ge1/2$, at least $3/4$ for $d\ge2$. The visible loose bits may be chosen independently of one another and of all remaining internal bits.

In the graph on the remaining internal vertices, consider a connected component with $a,b$ vertices on its two sides. All its edge patterns together admit at least $2^{\max(a,b)}$ possibilities, since we may set either side to zero and read all bits on the other side. This pays $(a+b)/2$ bits with at least $1/2$ extra when $a\ne b$.

For $a=b\ge2$ there is a gain of at least $1/4$ bit. Degrees in this paragraph are within the component. If every vertex of degree at least two has at least two leaf neighbors, there are more than $a$ leaves. Set all nonleaves to zero and read the leaves independently. Otherwise, after exchanging sides if needed, take a second-side vertex $y$ of degree at least two with at most one leaf neighbor. Take a nonleaf neighbor $x$. In addition to the $2^a$ patterns with the second side zero, set $y$ to one and the remaining second-side bits to zero. Set $x$ and any leaf neighbor of $y$ to zero. Two edges at $x$ now disagree, separating the new patterns from the old. Each remaining first-side bit can be read on an edge avoiding $y$. Thus there are at least $2^{a-2}$ new patterns and $\log(5/4)>1/4$.

Finally, on a single internal edge, if an endpoint also meets an exterior petal, half the time its bit is read from that exterior edge. This gives at least three possibilities instead of two on that event, gaining $\tfrac12\log(3/2)>1/4$ in expectation.

For each fixed exterior assignment the counts multiply since the selected observations in the different pieces depend on disjoint sets of remaining bits. Sum the counts over the $2^{e_A+e_B}$ exterior assignments, bounding their mean below by their geometric mean. This proves (3) and the claimed improvement.

## 3. Lifting some projected outputs

To bound the excess in (2), write
$$
 k=k_A,\quad n=n_B,\quad \delta=\delta_B,\quad
 z=k_B+\tfrac12(r_A+r_B),\quad
 \alpha=\delta\min(8,2^z),\quad
 c=\tfrac12\,{\bf1}_{\{I_B=1,\ t_B>0\}} .
$$
We claim
$$
 \frac{u}{2^D}\ge1+\alpha(2^k-1+c). \tag{4}
$$

Set all $B$ bits to zero. The $2^{n_A-k}$ projections of $A$ alone each lift to at least $2^k$ distinct outputs, by choosing the hidden $A$ bits. We may thus add $2^{n_A-k}(2^k-1)$ to $N$. Since $2^{n_A-k-D}=\delta\,2^z$, this gives (4) when $c=0$.

If $c=1/2$, the core of $B$ has a point outside the support of $A$. Thus any nonempty choice on $B$ yields a lift distinct from all those just counted for the same projection of $A$.

* If $k_B>0$, choose a hidden $B$ petal for every projection of $A$.
* Otherwise, if an internal $B$ petal has only one neighbor, choose it whenever that neighbor is selected. It changes no projected bit in half the projections of $A$.
* In the remaining case there is an internal $B$ petal with at least two neighbors. Section 2 gives an extra $(2^{1/4}-1)2^D$ projected outputs beyond the base bound, more than $\alpha 2^D/2$.

This proves (4) in all cases.

## 4. The scalar estimate

Put $F(v)=\log(1+\alpha(2^v-1+c))$. Since $0<\alpha\le8/65536$, this function is convex with $F'(0)\ge\alpha$. For $z\ge1$,
$$
 F(k)\ge\alpha k+\log(1+\alpha c)\ge2\delta k+\alpha c.
$$
If $c=1/2$, then $\min(8,2^z)\ge 8t_B/n$. Indeed $z\ge t_B/2$ and, until the cap is reached, $2^{t_B/2}\ge t_B/2\ge8t_B/n$ for $n\ge16$. Thus (4) implies (2).

For $z=1/2$ we have $t_B\le1$ and $\alpha=\sqrt2\,\delta$. At $k=0$ the possible extra term $4\delta I_B t_B/n$ is at most $\delta/4$, covered by $\alpha c$. At $k=1$ use
$$
 F(1)=\log(1+\sqrt2\,\delta(1+c))\ \ge\ 2\delta+ \tfrac12\delta c.
$$
This follows from $\ln(1+y)\ge y/(1+y)$, $\ln 2<7/10$, $\sqrt2>141/100$ and $y=\sqrt2\,\delta(1+c)<1/1000$. Also $F'(1)=2\alpha/(1+\alpha(1+c))>2\delta$. Convexity gives the result for every integer $k\ge1$.

**One-sided hidden petals.** If either exponent $z$ is zero, exchange labels so that $k_B=r_A=r_B=0$. Now (1) only needs
$$
 log u-Dge kdelta+2I_A kdelta_A/n_A .
$$
For $k=0$ this follows from (3). For $k>0$ improve (4) by counting lifts when the exterior $A$ bits are all zero and the $B$ bits are not all zero. If $I_A=1$, turning on one hidden $A$ bit changes the core of $A$ outside the support of $B$ while leaving the projection unchanged. This gives $2^{n_B}-1$ additional lifts disjoint from those counted with $B$ empty. Since $D=n_A-k+n_B$, we have
$$
 u/2^Dge 1-delta+2^k(delta+(1-delta)I_Adelta_A).
$$
The log of the right side as a function of $k$ is convex, nonnegative at zero, with derivative there
$$
 delta+rac{(1-delta)^2 I_Adelta_A}{1+(1-delta)I_Adelta_A}
 gedelta+I_Adelta_A/2 .
$$
This suffices since $n_Age16$. In every other case both exponents are positive and we average the two instances of (2), completing the proof.

The [checker](check_sunflowers.py) includes the scalar comparisons and exhausts small bipartite graphs for the projection estimate. This AI-assisted research draft and software need independent review. The argument establishes the pair inequality for these fixed weights within the stated class. The unrestricted [averaged conjecture](equivalence.md) remains open.
