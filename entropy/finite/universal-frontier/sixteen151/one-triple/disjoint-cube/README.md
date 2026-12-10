# Counting pairs with the cube above the maximal disjoint member

For a normalized smallest counterexample with exactly one triple, six cases of the rank of a distinguished member suffice on 16 points. The six cases exclude each of 143, 145, 147 and 149 members. On **17 points and 141 members**, seven cases exclude the entire one-triple class. Each model covers all compressed column orders and all four-set counts simultaneously. All 31 exclusions have exact integer certificates. The remaining triple counts on 17 points have separate checks. [Complete 17-point exclusion](../../seventeen141/README.md) [Model](cube.py) · [Checker](check.py) · [Saved verdicts and integer multipliers](runs.json.gz)

## Why there is a distinguished cube

Write $T=\{a,b,c\}$ for the unique triple and let $B$ be the union of the rows disjoint from $T$. This union is a family member. Group the rows by their exact exterior part outside $T$. Every occupied fiber contains its top trace $T$. The number of rows missing both $a,b$ exceeds the number containing both by $m-d_a-d_b>0$, where $d_x$ is the frequency of $x$. If no fiber contained both traces $\varnothing$ and $\{c\}$, each would have at most one row missing the pair and at least one containing both. Thus some exterior $D$ has both traces. Since $D\subseteq B$, taking unions with $B$ produces $B\cup\{c\}$. Permuting $a,b,c$ and taking unions yields all eight rows $B\cup P$, $P\subseteq T$. This is the full-fiber lemma used in the earlier ground-size work. [Full-fiber and avoidance proofs](../../../../fourteen/context/frankl_restrictions.md)

Write $r=|B|$. At least 29 nonempty rows avoid $T$, and for each $x\in B$ at least 14 nonempty rows avoid $T\cup\{x\}$. Their ranks are at least four. Thus $r\le5$ is impossible by counting subsets. At $r=6,7$, the sum over these nonempty rows $D$ of $r-|D|$ is at least $14r$. The Frankl-complete rank caps bound it above by $2\cdot6+6=18$ at $r=6$, or $3\cdot9+2\cdot13+7=60$ at $r=7$. This leaves precisely $8\le r\le n-3$. [Rank caps](../../../../rank-extension/check.py)

The normalized column order is a union of stars. The triple consists of three isolated centers at all sizes treated here. The isolation proof uses $3d_0>(m-3)/2$ for $d_0\ge30$ disjoint rows including the empty row. Every ordinary omission mark contains at least $(m+1)/2\ge71$ members. A row of rank seven can contain at most $1+1+35+21+7+1=66$ members when there is only one triple. Hence the marked rows have rank at least eight, and all contain $T$ except for the three coatoms that miss distinct points of $T$. [Proof of isolation and marked-row normalization](../../../sixteen149/one-triple/README.md)

## Populations and forced partners

Let $C$ be the part outside $T\cup B$. Count the nonempty marked and residual rows separately by the triple $(i,j,h)=(|A\cap B|,|A\cap C|,|A\cap T|)$. Write $X_{ijh}$ for their sum. Every row disjoint from $T$ is contained in $B$, and the population $X_{r,0,h}$ equals $\binom3h$. The type capacities are $\binom ri\binom{|C|}j\binom3h$. The populations reproduce the residual and marked rank counts against $T$. Their index-weighted sums on $B,C,T$ satisfy the point-frequency bounds. The 14 omission bounds and the Frankl-complete caps also apply to their disjoint part.

For any $g\ge h$, adjoining suitable cube rows to each row of type $(i,j,h)$ forces rows with the same $C$ part, all of $B$, and every $g$-trace extending its $h$-trace. Each forced row has at most $\binom ri\binom gh$ preimages in this incidence count. Double counting and cancelling binomial factors gives
$$
\binom3g X_{ijh}\;\le\;\binom ri\binom3h X_{r,j,g}.
$$
The empty row is excluded from the type counts. Its forced images already occur in the eight prescribed rows. At any fixed exterior, adjoining $T$ supplies the top trace, and $k$ singleton traces force $\binom k2$ pair traces. The model also retains the [exterior-fiber and five-/six-point output restrictions](../README.md).

A residual row $A$ of type $(i,j,h)$ has exactly $\binom hk\binom{3-h}{p-k}$ partners $B\cup P$ with $|P|=p$ and $|P\cap A|=k$. The union has rank $r+j+h+p-k$. Summing these counts determines **every** residual-to-cube pair coordinate. Since all cube rows are explicit, their mutual harmonic Gram entries are known integers. The model appends their projected layer sums to the residual harmonic Gram matrix. Ordinary marked-to-residual coordinates at the same ranks retain separate variable names and their original constraints. [Gram exporter](../../../../fifteen/solver/conic_build.py)

The cube layers $p=0,1$ consist entirely of residual rows. The same holds for $p=2$ unless $B$ is the full exterior, when its three rows are the marked coatoms missing triple points. The $p=3$ layer can coincide with an ordinary mark. The pair bounds use just the residual rank-pair count for layers known to be residual, just the ordinary marked pair count for ranks $n-1,n$, and their sum otherwise. When both layers are residual, the two tests “first row is in the cube” and “second row is in the cube” overlap. The model subtracts exactly the ordered pairs of cube rows of those layers with the specified union size. The checker independently enumerates the eight traces and all 64 ordered trace pairs.

## Replay and comparisons

The 31 exact certificates combine integer inequalities with nonnegative integer multipliers. The twelve 16-point cases with $r=8,9,10$ use the linear model without harmonic or entropy cuts. Other cases add rigorously rounded Shannon tangents or integer harmonic Gram inequalities. At $(n,r)=(16,13)$ and $m=147,149$, the latter include directions on the joint residual and cube layers. The checker constructs their coefficients from $$-\left\|\sum_a v_a R_a+\sum_b t_b C_b\right\|^2\le0,$$ where $R_a$ and $C_b$ are the corresponding projected rank vectors. It evaluates the constant cube–cube term from all 64 ordered pairs. Summation with the archived multipliers gives a contradiction using only $0\le x\le m^2$ for each count. No optimizer is required to replay any case. [Certified entropy and Gram inequalities](../../../../rank-extension/check.py)

Separately, MOSEK 12.0.1 returned primal-infeasibility solution and problem statuses on 30 of the 31 conic inputs. COPT 8.0.7 returned infeasible on 27, including the one where MOSEK returned unknown, and numerical difficulty on four. Both engines returned explicit infeasibility for every 17-point input. An independent regeneration verified all 31 solver-input hashes. The earlier full order/orbit computations supply a separate route at all four sixteen-point sizes. [143–147 by column orders](../README.md) · [149 by column orders](../../../sixteen149/one-triple/README.md)

Run the first command with standard Python. The second regenerates each solver input and compares its SHA-256, using Python with MOSEK Fusion. For an individual case, the third command exports a CBF that can be passed to the [single-threaded solver driver](../../../marked/stress149/solve_primal.py).

```sh
python3 -B check.py
python -B check.py --rebuild
python -B cube.py /tmp/cube.cbf 17 141 14
```
