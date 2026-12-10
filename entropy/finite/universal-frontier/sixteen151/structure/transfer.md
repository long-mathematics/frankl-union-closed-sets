# Transferring integer certificates between family sizes

**Four price lists originally found at 149 members certify all 32 multiple-triple cases on sixteen points at odd sizes from 135 through 149.** At fixed ground size and triple count, a single set of nonnegative multipliers can often be reused once the verification accounts for how often a row can appear in each pair count. No new solver runs or multipliers are needed. The checker applies 15 archived lists to 103 distinct cases on 16–18 points. [Checker](transfer.py) · [149-member lists for two through four triples](../../sixteen149/multiple/README.md) · [Initial rank certificates](../../rank-certificates.json.gz)

Each entry below is the largest verified endpoint for that particular list. Each interval starts at 135 and contains **every odd size** through its endpoint. The statements concern normalized minimum counterexamples with the smaller-projection property used by the rank model. The ground size and triple count stay fixed during each transfer. In particular the exclusions above 149 use Frankl’s inequality for the smaller-ground projections and subfamilies required by that normalization. [Normalization and entropy](../../../rank-entropy/rank.tex) · [Disjointness at these family sizes](../../../fourteen/context/frankl_restrictions.md)

| Points | Triples | Original size | Verified through |
| ---: | ---: | ---: | ---: |
| 16 | 2 | 149 | 149 |
| 16 | 3 | 149 / 147 | 155 / 157 |
| 16 | 4 | 149 / 145 | 165 / 179 |
| 16 | 5 | 149 | 153 |
| 17 | 2 | 139 | 139 |
| 17 | 3 | 139 | 143 |
| 17 | 4 | 139 | 145 |
| 17 | 5 | 137 | 145 |
| 18 | 2 | 139 | 139 |
| 18 | 3 | 139 | 143 |
| 18 | 4 | 137 | 143 |
| 18 | 5 | 137 | 145 |
| 18 | 6 | 137 | 155 |

At 141 and 143 members the initial rank LP admitted fractional counts with three or four triples on both 17 and 18 points. At 145 it also admitted four or five triples on 17 points and five triples on 18 points. The transfer gives exact exclusions in all eleven of these branches. Other triple counts at the same ground sizes require separate arguments. [Initial screen](../../rank-screen.tsv) · [137-member sources](../../size137/README.md) · [139-member sources](../../size139/README.md) · [143–147 sources](../multiple/README.md)

## Bounding a fixed priced sum

Let $n$ be the ground size, $m$ the family size, $J$ the number of disjoint triples and $L=m-n-2$ the number of residual rows. Summing priced inequalities gives $c\cdot x\le b$. A lower bound for $c\cdot x$ strictly exceeding $b$ excludes the case. A coarse test gives every negative coefficient in the residual pair table access to $L^2$ units of mass. The diagonal variables $Y_{aaa}=F_a$ instead have total mass exactly $L$. The following refinement also uses the types of their partners. [Pair and profile definitions](../../sixteen149/multiple/README.md)

* Every omitted-point mark contains at least $(m+1)/2$ family members as subsets, so a three-set cannot be a mark at these sizes. Exactly $J$ residual rows are triples. Their ordered distinct pairs all have union size six, giving $J(J-1)$ occurrences at a known coefficient. Each other residual row has exactly $J$ triple partners. Charge the least feasible coefficient for its rank and a triple partner.
* Each nontriple residual row also has exactly $L-J-1$ distinct nontriple residual partners. For each input rank charge the least possible coefficient per ordered pair, excluding the diagonal. If the input ranks differ the stored variable represents either orientation, so half its coefficient is available per ordered pair. Equal-rank variables already count both orientations. The checker doubles the entire expression to keep these charges integral.
* At a fixed star order, $S_b$ marked sets have size $b$. Every rank-$a$ residual row has exactly $S_b$ marked partners of this rank. Charge their least possible coefficient over union sizes. The counts in the triple-profile variables sum to the residual or marked population in their rank. Designated cube counts sum to $J$. These give corresponding lower bounds for the remaining coefficients. A star of size $s$ has an omission mark of rank $n-s$. Since ranks at most three provide at most eight possible subsets, every part satisfies $s\le n-4$. The checker considers every partition under this bound and discards an order only when an omission mark cannot hold the required number of subsets under the local rank caps. [Star partitions and marks](../../marked/README.md) · [Capacity bounds](../../../rank-extension/check.py)
* After these charges, let $p_a$ be the cost per residual row of rank $a$. Triple rows contribute $Jp_3$. For other rows minimize $\sum_{a\ge4}p_aF_a$ over nonnegative real counts of total $L-J$ and total incidence at most $nk-4C-3J$, where $k=(m-1)/2-n$ and $C$ counts strict column comparisons in the order. The polytope is a simplex cut by one halfspace. Its vertices are feasible single ranks or intersections of the incidence boundary with an edge joining two ranks. Testing these possibilities and rounding costs downward gives an integer lower bound. [Residual incidence inequality](../../../rank-entropy/rank.tex)

## Reusing the row construction

At fixed $n,J$ the coefficients of every priced row used here are affine in $m$ over odd sizes. The fixed-rank model uses $L$ and $k$ in the coefficients. The Gram, profile, completion and local trace rows have constant coefficients. The only size-dependent row activation is the omission-capacity test. Once active at the left endpoint, that row remains active as $m$ increases. Non-entropy right-hand sides are affine as well. All priced entropy rows share one size-dependent right-hand side; the checker recomputes it at each odd size with the original outward rounding. [Fixed-size model](../../../rank-extension/check.py) · [Completion rows](../../../fifteen/integer-ranks/orbits.py)

The default verifier reconstructs the priced rows from their original definitions at every claimed odd size, verifies the interpolated coefficients and right-hand side against these rows, and checks strict separation. The second command uses endpoint interpolation, evaluates the eligibility of every priced omission-capacity row at each odd size, and checks the same size-specific entropy and strict separation. Both use only the Python standard library.

```sh
python3 -B transfer.py
python3 -B transfer.py --interpolate
```
