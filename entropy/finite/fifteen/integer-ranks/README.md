# Using integer rank counts on fifteen points

Every fifteen-point counterexample to Frankl’s conjecture has **at least 151 distinct members**, using the fourteen-point theorem. The earlier rank argument reduces the remaining size checks to normalized odd families with 147 or 149 members. Their triples are pairwise disjoint, so their number $J$ ranges from zero to five. At 147, this archive excludes $J=0,1,2,3$ and the earlier certificates exclude $J=4,5$. At 149, this archive excludes $J=0,1,2,3,4$ and the earlier certificates exclude $J=5$. The checks with $J=0,1$ at 149 split according to whether the residual four-set count is at most 26 or at least 27. The verifier checks coverage of that split. Minimizing the member count over ground sizes at most fifteen gives the result for all fifteen-point families, including those initially lacking the empty set. [Normalization, earlier cases and bound of 147](../../rank-extension/README.md) · [Fourteen-point theorem](../../fourteen/README.md) · [Exact replay output](replay.txt)

The following higher-size exclusions are exact for normalized odd families in the indicated branches.

| Number of triples | Further excluded odd sizes |
| ---: | --- |
| 2 | 151, 153, 155 |
| 3 or 4 | Every odd size from 151 through 171 |
| 5 | Every odd size from 157 through 229, extending the earlier range through 155 |

At $m=151$, $J=1$, a Gurobi run also found every possible size of the maximal triple-avoiding set infeasible. The three sizes 8, 9 and 10 failed in the initial LP. Sizes 11 and 12 failed after one round of integer rank-bound propagation. This five-case solver result is additional to the exact coverage used for the bound of 151. The zero-triple case at size 151 remains open. [Base-size definition and coverage](../../rank-extension/README.md)

## Products often constrain the counts twice

Use the compressed rank model and its $L=m-17$ residual members. Let $F_a$ be the number of residual members of size $a$, and let $Y_{abu}$ count ordered residual pairs with input sizes $a,b$ and union size $u$. For each pair of sizes,

$$
P_{ab}=\sum_u Y_{abu}=F_a F_b.
$$

This identity can be used after obtaining bounds on the integer counts. If $l_a\le F_a\le h_a$ and $l_b\le F_b\le h_b$, each of the four products formed by choosing one of $F_a-l_a,h_a-F_a$ and one of $F_b-l_b,h_b-F_b$ is nonnegative. Expanding gives four linear inequalities in $P_{ab},F_a,F_b$. Restricting these quantities can in turn give narrower integer intervals, so the next round can use stronger inequalities. The checker validates the endpoints of each product inequality against bounds proved in previous rounds. [Ordered rank model](../../rank-entropy/rank.tex)

We also use integer counts over fixed subsets. Choose a consecutive group $I$ of residual ranks. For each $d$-set $D$, let $X_D$ count residual members with rank in $I$ that contain $D$. At any integer $t$,

$$
\sum_{|D|=d} (X_D-t)(X_D-t-1)\ge0.
$$

The first moment equals $\sum_{a\in I}\binom{a}{d}F_a$. The second moment weights each ordered pair by $\binom{a+b-u}{d}$, the number of $d$-sets in its intersection. For $X_D$ counting members disjoint from $D$, the weights are $\binom{15-a}{d}$ and $\binom{15-u}{d}$. This gives another set of linear inequalities. At $d=0$ it uses the integrality of the total number of residual members with rank in $I$.

Three additional inputs apply to every case in the archive.

* At least 55 members have size three through six. [Small-member bounds](../ranks-through-six/README.md)
* Every triple has at least 32 nonempty members disjoint from it on fifteen points. [Triple avoidance](../avoidance/README.md)
* Let $S_a$ count marked rows of size $a$, including the maximal row $M_i$ avoiding each point $i$. After compression each point has at most one strict successor in the incidence-column order. The nontrivial connected components are stars. A center with $k$ strict predecessors has $|M_i|=14-k$, and that component contains $k+1$ points. Summing over the nontrivial centers yields $\sum_{a=3}^{13}(15-a)S_a\le15$. [Compression and marked rows](../../rank-entropy/rank.tex)

## Completing disjoint triples

Fix the $J$ disjoint triples. A member has profile $p=(r_0,r_1,r_2,r_3,t)$ when it meets $r_i$ of those triples in $i$ points and contains $t$ exterior points. The LP tracks residual and marked counts per profile. For a residual member, the $r_i$ give exactly the numbers of triple partners producing each union size.

Choose $s_i$ of its $r_i$ blocks for $i=0,1,2$, and complete them by taking the union with the corresponding triples. This yields $w=\prod_i\binom{r_i}{s_i}$ distinct supersets of the member. Each output has profile $q=(r_0-s_0,r_1-s_1,r_2-s_2,r_3+s_0+s_1+s_2,t)$. A fixed output has at most

$$
\binom{q_3}{s_0}\binom{q_3-s_0}{s_1}\binom{q_3-s_0-s_1}{s_2}3^{s_1+s_2}
$$

preimages of the required type. Reverse a completion by choosing its blocks and restoring a singleton or pair in each partially filled block. Double counting bounds the number of source members in terms of the number of possible outputs. The same completions give lower bounds for residual-to-family containment counts of each size. Finally, one may add any $h$ of the $r_3$ triples already present without changing the output. There are $w\binom{r_3}{h}$ residual-anchor pairs with one of these particular unions of $h+s_0+s_1+s_2$ triples. They count towards the existing rank-pair entries. [Profile and completion inequalities](orbits.py)

## Verification and discovery

Run `python3 -B check.py` here with Python 3.10 or later and assertions enabled. The verifier reconstructs the rank, Gram, entropy and integer inequalities, computes every objective bound with exact integers and fractions, rounds it in the direction valid for an integer count, and checks the final contradiction in every case. The bound uses the same block-mass estimates as the earlier rank verifier. [Certificates](certificates.json.gz) · [Independent checker](check.py) · [Recorded output](replay.txt)

The optional Gurobi driver starts with archived entropy, Gram and integer-moment directions, optimizes the residual rank ranges, and adds the four product inequalities. If the LP propagation leaves a feasible relaxation, it can try a mixed-integer model with a binary expansion of each bounded $F_a$ and exact products of each bit with $F_b$. For example, run `python3 -B discover.py 147 3 --rounds 2 --seconds 20` with Gurobi available. The driver uses one solver thread. Add `--bases 11` for a specified one-triple avoidance branch. Pass `--export FILE.mps` to save the final solver model before optimization. The time limit applies to the final mixed-integer solve. The published exact replay uses the integer multipliers directly. [Discovery program](discover.py)
