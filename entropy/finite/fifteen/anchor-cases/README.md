# Anchored rank counts on fifteen points

A normalized fifteen-point counterexample with **147 members cannot have minimum nonempty size four**. Together with the earlier exclusion at minimum size at least five, this closes the zero-triple case at 147. The separate integer-rank proof closes the remaining triple counts as well. A second set of exact certificates excludes **245 members at minimum size five**, raising the lower bound for this case from 245 to **247**. Both conclusions use Frankl's theorem through fourteen points. [All cases at 147](../integer-ranks/README.md) · [Fourteen-point proof](../../fourteen/README.md) · [Earlier fixed-size exclusions and normalization](../../rank-extension/README.md) · [Five-set interval bounds](../minimum-five-intervals/README.md)

Here normalization takes an odd-size family containing the empty set, separates its incidence columns and applies the upward compressions of the rank argument. Those compressions may increase a member's size. They preserve strict failure and the normalized family size, and they cannot introduce a new set below the original minimum nonempty size. If a minimum-five family lost every five-set, it would contradict the size-six exclusion. An original family of even size can be reduced to odd size one smaller while preserving the minimum-size lower bound. Thus the new **total size lower bound of 247** applies before normalization too. The rank-count restrictions in the table apply to the normalized family. [Rank argument, pp. 2–5](../../rank-entropy/frankl_rank_entropy.pdf) · [Exclusion at minimum size six](../README.md)

| Normalized size | Minimum | What the exact replay excludes |
| --- | --- | --- |
| 147 | Four | All 1 through 138 four-sets, in six intervals. |
| 149 | Four | All four-set counts outside 26 through 30, in thirteen intervals. |
| 151 | Four | All four-set counts outside 23 through 32, in eight intervals. |
| 245 | Five | All 53 through 991 five-sets, in nineteen intervals. |
| 247 | Five | All five-set counts outside 69 through 72, in eight intervals. |

The outer count ranges use the existing four- and five-set upper bounds and the five-set lower bound. [Upper bounds](../moments/README.md) · [Lower bound](../minimum-five-intervals/README.md)

## Why fixing a rank count helps

In the fixed-size rank model, $F_a$ counts the residual members of size $a$ and $S_b$ counts the marked members of size $b$. The marked members are the top and the fifteen distinct maximal sets omitting each point. The empty set is set aside. Among ordered pairs with residual first member of size $a$, the variables $Y_{abu}$ and $W_{abu}$ count residual and marked second members of size $b$, respectively, with union of size $u$. If the family has $q$ members of size $k$, then

$$
\sum_u (Y_{aku}+W_{aku})=qF_a.
$$

A branch $l\le q\le h$ therefore has two linear constraints for each $a$, bounding that sum between $lF_a$ and $hF_a$. On a singleton branch both sides coincide. The model also uses the lower bound of 55 members through rank six. [Variable definitions](../../rank-entropy/frankl_rank_entropy.pdf) · [Five- and six-set bounds](../ranks-through-six/README.md)

For each residual anchor $A$ of size $a\in\{4,5\}$ at or above the branch minimum $k$, group all its partner sets by their fixed exterior part $E\subseteq U\setminus A$ of size $e\ge1$. Within this fibre the traces on $A$ form a union-closed family. If the fibre is occupied, it contains the full trace $A$ by taking union with the anchor. All traces have size at least $\max(0,k-e)$. A valid linear inequality on its rank counts can be summed over exterior bases and over residual anchors. The constant for one occupied fibre is multiplied by its top-trace indicator, so an empty fibre contributes zero. The checker enumerates every allowed trace profile on four and five points and tests each proposed local inequality before applying it. [Trace catalogue](../moments/check.py)

## Exact replay

Run the following here with Python 3.10 or later and assertions enabled.

```bash
python3 -IB check.py
```

The checker reconstructs the active rank, entropy, Gram, conditional-count and fibre rows. It multiplies them by the saved positive integers, checks a strictly positive contradiction margin on every leaf and checks that the count intervals cover exactly the ranges in the table. The residual bound uses $L^2$ for the total residual-pair count, $16L$ for pairs with marked second member, 16 marked members, and a bound $L$ for the earlier cube variables, where $L=m-17$. The source input consists of 54 leaves. The leaf at 149 with 31 four-sets also uses the marked-row inequality $\sum_{a=3}^{13}(15-a)S_a\le15$. After compression, each point has at most one strict successor. The omitted blocks of marked rows omitting at least two points are disjoint stars in the column order, so their sizes sum to at most 15. [Marked-row proof](../integer-ranks/README.md) No optimization software is needed for this replay. [Checker](check.py) · [Integer multipliers](certificates.json.gz)

## Gurobi rank-product experiment

The rank model also satisfies the identities

$$
\sum_uY_{abu}=F_aF_b,\qquad\sum_u W_{abu}=F_aS_b.
$$

The left sides count every pair of the indicated ranks exactly once. Requiring all $F_a,S_b$ to be integers and imposing these quadratic identities gives a stronger relaxation. The bundled driver reconstructs the existing entropy and Gram directions and the local fibre inequalities, then solves this nonconvex model in Gurobi. With two threads on the workstation, Gurobi reported infeasibility for four-set counts 26 through 31 at 149 (455 nodes, 56.34 seconds) and for five-set counts 69 through 73 at 247 (53 nodes, 18.31 seconds). These are solver results. The 54 exact linear certificates above verify only their stated ranges. Gurobi found feasible rank variables for the minimum-four model at sizes 151, 153 and 155. A feasible rank profile does not establish a union-closed family with those counts.

```bash
python3 -IB gurobi.py 149 4 26 31 --seconds 120 --threads 2
python3 -IB gurobi.py 247 5 69 73 --seconds 120 --threads 2
python3 -IB gurobi.py 151 4 1 138 --seconds 120 --threads 2
```

The positional arguments give normalized size, minimum nonempty size, and the lower and upper bounds on the number of minimum-size members. Gurobi's Python package and a suitable license are required for this experiment. [Gurobi driver](gurobi.py) · [Trace inequalities used in discovery](trace-normals.json)

The variable-size model rescales pair variables by the residual count $L=m-17$ and imposes the products between raw integer counts and these scaled variables. It uses the interval entropy bounds, which have a weaker secant when the size range is wide. Covering $130\le L\le32750$ at minimum four gave a feasible aggregate solution in 65.7 seconds. Covering $228\le L\le5798$ at minimum five did so in 55.7 seconds. The returned sizes were 149 and 245, illustrating the loss in the broad-interval model relative to the fixed-size cuts. The two runs can be reproduced with `python3 -IB gurobi_interval.py 4 130 32750 --threads 2` and `python3 -IB gurobi_interval.py 5 228 5798 --threads 2`. At fixed sizes 249, 251 and 253 with minimum five, the 120-second workstation runs ended without a feasible solution or a proof of infeasibility. At sizes 301 and 501 the fixed-size relaxation returned feasible rank variables. [Interval driver](gurobi_interval.py) · [Interval rank model](../../rank-entropy/interval.py)
