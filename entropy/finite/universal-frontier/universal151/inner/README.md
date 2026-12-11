# The 18- and 19-point antichains at 149 members

**The two antichain cases at 149 members are excluded by 89 numerical conic inputs.** The 18-point case uses one small-count model, 18 models with three four-sets and 35 with four. The 19-point case uses one, 19 and 15 respectively. MOSEK 12.0.1 gave the first decisive primal-infeasibility status for 83 inputs, COPT 8.0.7 for six. Independent MOSEK runs in dual form with presolve disabled confirmed all six COPT decisions. Two required disabling automatic scaling. COPT also independently excluded the other 83 inputs. Two of those runs required the barrier ordering parameter `BarOrder=2`. **Both solvers reported infeasibility on all 89 inputs.** The archive includes the inconclusive attempts. [Solver decisions and input hashes](runs.json.gz)

Consider a normalized 149-member counterexample whose distinct incidence columns form an antichain and which has no three-set. In this family the marked sets are the top and the $n$ coatoms, each missing one point. Removing those $n+1$ sets and the empty set leaves $L=147-n$ residual members of size 4 through $n-2$. Their point degrees lie between 2 and $74-n$. The normalization includes the smaller-projection hypothesis of the [directional edge lemma](../../../rank-entropy/rank.tex). We use the established [rank, entropy and small-output constraints](../../universal147/ground19/README.md).

## Choosing four-sets that must occur

Let $Q$ count the four-sets. An ordinary conic model excludes $Q\le9$ on each ground. If every pair of distinct four-sets meets in at most one point, every subcollection of at most three four-sets is determined by its union. Indeed, any different four-set would meet that union in at most three points. With ten four-sets this would force $1+10+45+120=176$ members, including the empty set. Thus some two four-sets meet in two or three points.

Choose $A,B$ whose intersection $t$ is as large as possible. From the other four-sets choose $C$ maximizing the number of points in the union $A\cup B$. The four labelled blocks consist of $A\cap B$, $A\setminus B$, $B\setminus A$, and the rest of the ground. Within each block the points may be permuted, and interchanging $A,B$ swaps the middle two blocks. This gives ten possible placements of $C$ for each of $t=2,3$.

All ten cases at $t=2$ are excluded directly on both grounds. At $t=3$ two placements on 18 points and one on 19 points require a fourth four-set. The common placement has respective counts $(0,0,1,3)$. The additional 18-point placement is $(2,1,1,0)$, so all three sets fit in a five-set. In these branches choose $D$ maximizing its number of points in $A\cup B\cup C$, among the four-sets distinct from $A,B,C$. The earlier upper bound on intersection with $A\cup B$ remains in force for every four-set except $A,B$. The new upper bound applies to every four-set except $A,B,C$. The checker enumerates each concrete four-subset of the ground, counts it on the blocks, and checks every resulting placement.

## Counting against the known unions

Each nonempty union of the chosen four-sets is itself a known residual row. Use it once regardless of how many subcollections generate it. Partition the ground by membership in the chosen sets. The variable for a block-count vector $s$ counts residual members taking $s_i$ points in block $i$ of size $v_i$. Its capacity is the product of the binomial coefficients for those choices. Every known row is a union of whole blocks, so its vector has capacity one and must occur. Every block satisfies the residual point-degree bounds after summing over its points.

Joining an arbitrary row of vector $s$ to a known row $H$ fills all blocks of $H$ and leaves the other counts unchanged. Each image has at most the product of the binomial coefficients on the filled blocks as preimages of that vector. When the union is residual, its population therefore bounds the source population. Summing these counts gives the exact rank-by-union variables $W$ against all known rows of the specified rank. A residual pair with one fixed endpoint can be counted from either endpoint when both are known. The exporter subtracts precisely that duplicate count, computed from the actual known masks. The Gram blocks include their exact intersections. The original residual rank populations still include the known rows. [Model generator](model.py) · [Single-anchor construction](../../universal147/higher/anti17/README.md)

## Directional constraints used with four anchors

Let $F_{n-2}$ count the residual members of size $n-2$, and $E$ the residual edges (pairs differing in one point). For a point $i$, write $b_i$ for the number of its omissions of size $n-2$, and $e_i$ for the number of residual edges in direction $i$. Exactly $r_i=1+b_i+e_i$ full edges occur in direction $i$. The coatom omitting $i$ joins the top, and every size-$n-2$ row missing $i$ joins a coatom. The other edges are residual. Since $r_i\ge5$, summing gives $E+2F_{n-2}\ge4n$.

For $z\ne i$, let $j_z$ count lower endpoints of these $r_i$ edges containing $z$, and let $\delta_z=74-d_z$ be the full degree deficit. The coatom missing $i$ contains $z$. Of the $b_i$ lower endpoints of size $n-2$, at most one omits $z$, namely the complement of $\{i,z\}$. Hence $j_z\ge b_i$ for every $z\ne i$. Deleting $i$ gives a union-closed family of $149-r_i$ rows and maximum degree $74-\min_{z\ne i}(\delta_z+j_z)$. It satisfies Frankl by the smaller-projection hypothesis, so $r_i\ge1+2\min_{z\ne i}(\delta_z+j_z)\ge1+2b_i$. This gives $e_i\ge b_i$, and summation gives the other row $E\ge2F_{n-2}$.

## Replay

The compact archive stores each input's dimensions and SHA-256 digest together with its solver decisions. The checker requires an explicit COPT infeasibility status or both MOSEK's primal-infeasibility certificate status and its primal-infeasible problem status. These are floating-point conic exclusions. Run the first command for coverage and receipt verification, or the second with MOSEK Fusion installed to regenerate every input. [Receipts](runs.json.gz) · [Checker](check.py)

```sh
python3 -B check.py
python3 -B check.py --rebuild
```
