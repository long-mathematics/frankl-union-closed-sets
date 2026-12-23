# Simultaneous transport after revealing a partition

Research draft for independent review · 23 December 2026 · [Two sides of a split](README.md) · [Universal order law](../README.md) · [Earlier reweighting](../traces.md)

We give a common system of probability laws satisfying additional conditions for every union-preserving observation. It keeps the full input distributions within each cell. In particular it distinguishes two cells of equal size even if their ordinary mixed union product fills the target cell. The result is a necessary condition at the true infimum, with no assumption that the infimum is attained.

## 1. Feasible output laws

Use the [notation of the split argument](README.md) and write $L=\ln m$, $U=U_F$, $\epsilon=p/c-1$. Let $R$ be any partition of $F$ into union-closed cells. Cells can come from a decision tree with different queried coordinates along different paths. Entropies of partitions refer to a uniform input. Refinement means retaining all the earlier cell information.

At order $s$ draw $s$ independent cell names $\mathbf a=(a_1,\ldots,a_s)$ from their uniform-row frequencies. Write $F_a$ for the cell with name $a$. Given the names allow an output law $K_s(\cdot\mid\mathbf a)$ satisfying both requirements.

1. Its support is contained in $F_{a_1}\vee\cdots\vee F_{a_s}$.
2. It is reachable upwards from every $U_{F_{a_j}}$ in the sense of [§1](README.md#1-the-cost).

The couplings may depend on all the names. Conditional independence of the inputs given the output joins the couplings, so these are exactly the constraints in the [product rate theorem](../../../../../research/full-conjecture/union-products/product-rates.md). Write $\mathcal C_s(R)$ for this compact convex set of conditional laws, ignoring null names. It is nonempty by the independent union.

If $D$ refines $R$, average the conditional laws at $D$ over the finer names given the coarse names. Denote this map by $P_R$. It sends $\mathcal C_s(D)$ into $\mathcal C_s(R)$ since each finer cell is inside the coarse cell and each arm averages back to uniform on its own coarse cell. In particular this gives a stronger requirement than just prescribing the output name.

Use the same order law $\beta$ as in [the order transfer](../README.md#2-transferring-to-an-arbitrary-frequency) at $P=p$. It is fixed across all partitions. For systems of conditional laws write
$$
 \mathcal D(K\Vert N)=\sum_s\beta_s\mathbb E_{\mathbf a}
       D_{\rm KL}(K_s(\cdot\mid\mathbf a)\Vert N_s(\cdot\mid\mathbf a)).
$$
Use only the orders with positive weight. The reference $U$ denotes the kernel always returning a uniform row.

**Basic inequality.** For every such $R$ there is a feasible system with
$$
             \mathcal D(K\Vert U)\le H(R)+\epsilon(L-H(R)).        \tag{1}
$$
Indeed take the upward type families for each cell on $N$ disjoint copies with selection probabilities as above. Their normalized one-draw mean log size tends to $L-H(R)$. Each point has limiting frequency at most $p$, equally on all its copies. For each tuple the normalized log product size tends to the greatest feasible conditional entropy by the rate theorem. There are only finitely many different subsets of participating cells. Repetitions have no effect on either rate or product, since families are union-closed and identical inputs in the optimization may be taken equal. To enforce the exact cap $p$, when needed mix in the empty-row singleton with probability tending to zero. This changes each fixed order expectation by $o(1)$ after normalization. All normalized log sizes are bounded by $L$ when $\varnothing\in F$, and by $\ln(m+1)$ in general. Bounded convergence and the order transfer give (1) on choosing entropy-maximizing kernels. The same proof works for any partition into union-closed cells.

## 2. One system for every additional observation

An observation $B$ is a partition whose name on a union is determined by the names on the inputs. Examples include simultaneous hit tests on arbitrary lists of sets of coordinates. Write $B^{(s)}$ for the observation on the union of $s$ iid uniform rows, and $D^s$ for their separate names under a partition $D$. Let $R+B$ record both names on one row. Set
$$
 a_R(B)=\max_{D\text{ refining }R}
 \left[(1-\epsilon)H(B\mid D)
    -\sum_s\beta_s H(B^{(s)}\mid D^s)\right],                      \tag{2}
$$
where the cells of $D$ must be union-closed. Both $D$ and $D+B$ qualify, since a union of two rows with the same observation retains that name. The maximum is nonnegative by taking the singleton partition.

**Theorem.** There is a single feasible system $K$ satisfying (1) and, simultaneously for every $B$, a feasible system $N^B$ on $R+B$ such that
$$
                        \mathcal D(P_R N^B\Vert K)\le a_R(B).       \tag{3}
$$
Thus when $a_R(B)=0$, the same laws given the original names can be realized by transports even if each arm's additional name must first be sampled independently given its original name. The refinements for distinct observations can use different transports.

**Proof.** Fix nonnegative numbers $\lambda_B$ with sum $a>0$. Draw a list $I$ of $\lfloor a\rfloor$ independent observations with choice probabilities $\lambda_B/a$ and an independent last position that is null with probability $1-\{a\}$ and otherwise has the same law. Draw all names on the same $s$ iid rows, independently of the list. For each list use (1) on the final refinement and draw the output $Z$ from that feasible kernel. At fixed $s,I$, denote by $K_{s,I}$ its projection to the original names.

The divergence on the left in (1) before projecting equals the divergence for $K_{s,I}$ plus the information $Z$ carries about all finer names given the original ones. Read the list in order. Given the preceding names $D^s$, the contribution of the next observation $B$ to that information is at least $H(B^{(s)}\mid D^s)$. Indeed the new names determine $B^{(s)}$, and the product support condition makes it a function of $Z$ as well. On the right in (1) the corresponding increment is $(1-\epsilon)H(B\mid D)$. Thus averaging over orders and lists gives
$$
 \mathbb E_I\mathcal D(K_I\Vert U)\le H(R)+\epsilon(L-H(R))
                                      +\sum_B\lambda_B a_R(B).
$$
Let $K=\mathbb E_I K_I$. The left side equals $\mathcal D(K\Vert U)$ plus the mean information about the list carried by $Z$ given the original names. The independent positions remain independent given those names. By conditional subadditivity this information is at least the sum of the individual informations. Given that one position selects $B$, the conditional law averaged over the other positions is a projection of some feasible system on $R+B$. This follows by averaging the finer kernels first over names and then over lists. Drop the nonnegative contributions of the null value. Consequently
$$
 \mathcal D(K\Vert U)+\sum_B\lambda_B
       \min_{N^B}\mathcal D(P_R N^B\Vert K)
 \le H(R)+\epsilon(L-H(R))+\sum_B\lambda_B a_R(B).                  \tag{4}
$$
For $a=0$ this follows from (1).

There are finitely many partitions of $F$. The vector of costs in (1) and (3), with all feasible systems variable, has a closed convex upper image in finite-dimensional real space. Indeed use compactness of the product of the kernel spaces, lower semicontinuity of nonnegative sums of divergences, and joint convexity. A strict separating vector has nonnegative entries. If its first coefficient is zero, make it slightly positive, preserving strict separation since every cost is nonnegative and the target is finite. Normalizing gives a contradiction to (4), proving the theorem.

## 3. Consequences

For any upper event $G$ every kernel in $\mathcal C_s(R)$ satisfies
$$
 K_s(G\mid\mathbf a)\ge\max_{j\le s} U_{F_{a_j}}(G).
$$
For example, let $\mu$ be the output law averaged over orders and original names, and let $V,V'$ be independent copies of $\Pr_U(G\mid R)$. Then
$$
 D_{\rm KL}(\mu\Vert U)\le H(R)+\epsilon(L-H(R)),\qquad
 \mu(G)\ge U(G)+\tfrac12\mathbb E|V-V'|.
$$
These inequalities hold simultaneously for every upper event. More strongly, if $V_B,V'_B$ are the corresponding independent conditional probabilities after revealing $R+B$, (3) and Pinsker give
$$
 \mu(G)\ge U(G)+\tfrac12\mathbb E|V_B-V'_B|-\sqrt{a_R(B)/2}.
$$
One can use the exact binary divergence in place of Pinsker by data processing. For $p\to c$ and $H(R)=o(L)$ the single output law has entropy $L-o(L)$.

**A zero-cost class.** Suppose $p(1-2c)\le c^2/2$, as holds eventually when $p\to c>2/5$. Then $\beta$ has mean at most $5/2$. Let $B$ record any list of hit indicators, each with probability at most $1/3$. For every $D$ in (2),
$$
 \sum_s\beta_s H(B^{(s)}\mid D^s)\ge1.001 H(B\mid D).
$$
To see this, read the list in order and condition a union bit further on all preceding individual bits. The omission forecasts are iid across inputs with the original unconditional mean, since the preceding names are sampled independently. The [fixed-entropy comparison](../traces.md) and [scalar inequality (1)](../scalar.md) apply at every position with $D$ included in the history. Thus $a_R(B)=0$. One can even impose all such hit tests together. This preserves conditional transport inside every original cell, beyond matching the joint trace.

The common-law theorem uses the true infimum symbolically. It imposes a necessary condition and leaves the question $c=1/2$ unresolved.
