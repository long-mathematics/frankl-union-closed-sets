# Hamming magnitude from the distribution of the largest contained member

Let $F$ be a nonempty finite union-closed family. How does the Hamming geometry of its members affect the number of rows through a point? We compute the magnitude of each coordinate section from two probability laws, and give a sparse separating family on which comparing the two magnitudes would identify a rare point as abundant.

For $0<q<1$, put $K_q(A,B)=q^{|A\triangle B|}$. Its magnitude is the signed energy capacity
$$
 M_q(F)=\mathbf1^T K_q^{-1}\mathbf1
 =\left(\min_{\sum_A x_A=1}x^T K_qx\right)^{-1},
 \qquad x\in\mathbb R^F .
$$
The weighting that solves $K_qw=\mathbf1$ can have negative entries. For the empty set, the four three-point subsets of a four-point ground, and the full set, its entries at $q=1/2$ are $176/243$ at the bottom, $140/243$ on each intermediate row, and $-16/81$ at the top. The minimum formula follows by completing the square in the positive definite form. [Leinster, *The magnitude of metric spaces*](https://arxiv.org/abs/1012.5857) · [Meckes, *Magnitude, diversity, capacities, and dimensions of metric spaces*](https://arxiv.org/abs/1308.5407)

## A formula using union closure

For an independent Bernoulli-$p$ subset $R$ of the ground, take the union of all members of $F$ contained in $R$. If none is contained, assign a separate cemetery value. Let $\rho_p(C)$ be the probability of output $C\in F$. Each mass is positive since $R=C$ suffices. Then
$$
 \boxed{\quad M_q(F)=\sum_{C\in F}\frac{\rho_q(C)^2}{\rho_{q^2}(C)}.\quad}
$$
When the empty set belongs to $F$, the two laws are probability distributions on $F$ and the right hand side is the exponential of their order-two Rényi divergence.

To prove the formula, let $Z_{A,C}=1_{A\subseteq C}$ and $D_{A,A}=q^{-|A|}$. A member $A$ lies below the output exactly when $R$ contains $A$. Consequently $(Z\rho_p)_A=p^{|A|}$. Simultaneous containment of $A,B$ has probability $p^{|A\cup B|}$. It follows that
$$
 K_q=D Z\operatorname{diag}(\rho_{q^2}) Z^T D .
$$
In a linear extension of inclusion, $Z$ is upper triangular with diagonal one. All three factors defining the quadratic form are invertible, and the middle diagonal is positive. Inverting and using $DZ\rho_q=\mathbf1$ proves the identity.

Every summand is at most one. Indeed the intersection of two independent Bernoulli-$q$ inputs has law Bernoulli-$q^2$. If both inputs give output $C$, their intersection also gives $C$. Thus $M_q(F)\le |F|$, and $M_q(F)\to |F|$ as $q\downarrow0$ because the kernel tends to the identity.

## What the capacity measures near unit similarity

Delete coordinates fixed throughout the family and let $n$ count those that vary. For an omission set $S$, take the largest member inside $U\setminus S$, with the cemetery convention above. Let $T_2$ count the unordered pairs whose output is an actual member that **cannot** also be obtained by omitting just one point. Then as $t\downarrow0$,
$$
 M_{1-t}(F)=1+\frac n2t+\frac{n+T_2}{4}t^2+O_F(t^3).
$$
The first coefficient sees only the number of variable coordinates. The second detects exactly which pairs force a genuinely new omission section in the sense of the [sparse closure bound](../sparse/). A chain of consecutive prefixes gives $T_2=0$ and the full cube gives $T_2=\binom n2$.

For each member $C$, let $P_C(z)=\sum_{S:\,\mathrm{output}(S)=C}z^{|S|}$. With $z=(1-q)/q$, the summand for $C$ in the magnitude formula is exactly $P_C(z)^2/P_C(2z+z^2)$. The top contributes one. If $P_C(z)=az+bz^2+O(z^3)$ with $a>0$, its contribution is $az/2-az^2/4+O(z^3)$, independent of $b$. If the lowest degree is two, the contribution is $bz^2/4+O(z^3)$. All other terms have order at least three. Exactly $n$ singleton omissions have a non-cemetery output since each variable coordinate is omitted somewhere. Summing and using $z=t+t^2+O(t^3)$ gives the expansion.

For example, suppose $F$ contains the empty set and all its points vary. Let $D_j$ denote the set of rows containing $j$. Fix $i$ and erase $i$ from each section. The right derivative at $t=0$ of the containing magnitude minus the omitting magnitude equals
$$
 \frac{\#\{j:D_j\subseteq D_i\}-\#\{j:D_i\subseteq D_j\}}2 .
$$
In the containing section, a point is fixed if every $i$-row contains it, since the top belongs to this section. In the omitting section, fixed points are those absent from every row of the section, since the empty set belongs to it. Taking the difference of the two variable-coordinate counts proves the formula. In particular an antichain of distinct columns has zero first derivative in every direction. The pair statistic $T_2$ is the first coefficient that can distinguish its two sections.

## A sparse obstruction at every fixed scale

Take a Boolean cube on $k$ old points. Add $s+1$ marked rows consisting of all old points, a new flag $i$, and the first $j$ of $s$ fresh points in a fixed order, for $0\le j\le s$. Unions of marked rows stay in the chain, and joining a cube row to a marked row leaves the latter fixed. The family is separating.

Erase $i$ in its containing section. The omitting section is the cube and has magnitude $(2/(1+q))^k$ by the product kernel. The containing section is a chain and has magnitude $1+s(1-q)/(1+q)$. For $s\ge1$, the weights $1/(1+q)$ at the endpoints and $(1-q)/(1+q)$ in the interior solve the chain equations, by summing a geometric progression on either side of a vertex.

At $q=1/2$, $k=3$, $s=6$, the marked section has magnitude $3$ and the unmarked section has magnitude $64/27$, although just seven of fifteen rows are marked. More generally take $s=\lfloor c2^k\rfloor$ for fixed $0<c<1$. The flag frequency tends to $c/(1+c)$, the ratio of marked to unmarked magnitudes tends to infinity at every fixed $q\in(0,1)$, and $|F|/|\bigcup F|\to(1+c)/c$. A larger slice magnitude at a prescribed scale therefore cannot, by itself, certify abundance of the specified coordinate, even under linear sparsity.

[Exact checker](check.py) · [Recorded output](replay.txt). Run `python3 -IB check.py` followed by `python3 -IB expansion.py` here. The first checker compares the Bernoulli formula with direct rational matrix inversion on every nonempty labelled union-closed family on three points at two scales, including families missing the empty set. The [second checker](expansion.py) independently recovers the first two coefficients by integer determinant evaluation and rational interpolation on all 121 families.
