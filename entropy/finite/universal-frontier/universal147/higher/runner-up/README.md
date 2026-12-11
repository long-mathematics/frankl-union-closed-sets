# Five points of maximum frequency at 149 and 150 members

**If a union-closed counterexample has 149 or 150 members, at least five distinct incidence columns each have degree 74.** Identify elements with the same column before counting those five. At 149 members the maximum frequency is therefore $74/149$, and at 150 it is $74/150$. This finite result uses the archive's universal lower bound of 149, its dimension and triple reductions, and floating-point conic infeasibility decisions. The general three-maximum result for a minimum-member counterexample was already proved by Norton and Sarvate. [Universal lower bound and frontier](../README.md) · [Bruhn–Schaudt survey, §7](https://arxiv.org/pdf/1309.3297#page=27)

The complete 149-member exclusion now covers both sizes in the title. The argument below records the earlier conditional result and its transfer under compression. [Universal 151](../../../universal151/README.md)

## Why the rank tests apply to an original family

Suppose a 149-member counterexample has at most $s$ distinct columns of degree 74. Choose one with the fewest distinct nonzero columns among such counterexamples. All of its degrees are at most 74. At least one is 74, since deleting an inclusion-minimal member from a family with all degrees at most 73 would give a 148-member counterexample. At these sizes the family has other nonempty members and the nonempty top survives.

If necessary replace a minimal member by the empty set. Closure survives because no union of two retained proper subsets equals the deleted member. This can only decrease degrees, so it cannot add a degree-74 column. Quotient equal columns and remove unused points whenever necessary. These operations preserve all distinct rows and union closure. Any loss of ground size within the class contradicts its choice.

In a restricted Lo Faro compression, a column $y$ contained in $x$ is moved upward on the $x$-rows. Only the degree of $y$ can rise; its new support is still contained in the support of $x$. If it reaches 74, it coincides with $x$, already of degree 74. Identifying the two leaves the number of distinct saturated columns unchanged. This reasoning concerns the maximum allowable degree. A cap below 74 on an ordinary column need not survive compression. Every effective compression increases total incidence, and the procedure terminates. With the ground size minimal and the family stable, its top and all maximal omission rows are distinct. Each omission row is nonempty because at least 75 distinct members omit its point. [Restricted compression in the survey, §6.4](https://arxiv.org/pdf/1309.3297#page=25) · [Normalization and marked-set proof](../../../../rank-entropy/rank.tex)

The smaller-projection assumption used by the rank proof also holds for this choice. A projected subfamily of fewer than 149 members satisfies Frankl by the universal bound. If one had 149 members, projection must have been injective on the original rows and every image must have been retained. All surviving column degrees would be unchanged and there could be at most $s$ distinct ones of degree 74. A failure on that smaller ground would contradict the defining choice. These statements apply again after compression. The existing exclusions then remove smaller grounds, grounds above 21, positive triple counts, and the 21-point triple-free case. Only the stabilized triple-free grounds $17\le n\le20$ remain. An original family can have more points than the selected representative. [Prefix verification](../../../prefix/README.md) · [Disjoint triples](../../../universal143/interval-multiple/README.md) · [One triple](../../../sixteen151/structure/disjoint-stars/README.md) · [Ground and antichain coverage](../README.md)

At 150 members a strict failure again has all degrees at most 74. Deleting a minimal member gives a strict failure at 149. Five columns attaining 74 after deletion must come from five distinct columns that already attained 74 in the 150-member family.

## Entropy with a small set of exceptional points

Write $m=149$, $t=74$, $L=m-n-2$ and $k=t-n$. The residual family consists of the $L$ rows left after removing the empty set, top and maximal omissions. Write $d_i$ for its point degrees. Suppose at most $s$ full-family degrees exceed $c$. Choose $s$ exceptional points containing all of them. A nonexceptional center has residual degree at most $c-n$. A nonexceptional leaf has residual degree at most $c-n+1$ and at most $k-4$ by the projection and compression lemmas. Hence every nonexceptional point satisfies $k-d_i\ge b$, where
$$
b=\min\{t-c,\max(4,t-c-1)\}.
$$

For $X$ uniform on the residual rows, let $H_i$ be the conditional entropy of its $i$th revealed bit. We have $\sum_i H_i=\log L$, and each $H_i\le\log2$. The earlier entropy argument for the union of two independent copies gives a scalar excess of at least $\varphi L\sum_i(k-d_i)H_i$ in units of $L^2H$, in addition to the deterministic-absence correction. Since every point has at least two residual edges, $\varphi L H_i\ge4\varphi\log2>4.48$. First charge $4.48\sum_i(k-d_i)$, a linear rank statistic. On the nonexceptional coordinates the remaining excess is at least
$$
b\left[\varphi L\max\{0,\log L-s\log2\}-4.48(n-s)\right].
$$
The calculator rounds down using certified integer logarithm bounds. [Degree and forced-absence argument](../../ground18/leaf-entropy.md) · [Estimator and exporter](model.py)

If a comparable center and leaf are revealed first, use their previously certified exact-prefix gain. Their joint input entropy is at most $\log3$, since there are three possible patterns. On the remaining nonexceptional coordinates the same argument uses $\log L-s\log2-\log3$ in place of $\log L-s\log2$. Subtracting $4.48(n-s)b$ still overestimates the amount charged on those coordinates; each discarded residual contribution is nonnegative. This gives a valid incremental improvement on the comparable-pair bound. [Comparable-pair calculation](../../ground19/README.md)

All models also impose the full incidence budget $\sum_A |A|\le st+(n-s)c$. The original single-exception tests at $c=67$ additionally use the directional-edge bound. For the exceptional maximal point, choose a maximal minimizer $z$ in the projection proof and let $j_z\ge2$ count lower endpoints containing it. The full directional edge count satisfies $r\ge m-2c+2j_z$, and at least $r-j_z-1\ge m-2c+1$ edges survive in the residual family. The other directions retain at least two edges each. [Projection argument](../../../../rank-entropy/rank.tex)

## Numerical coverage and replay

For the final result take $s=4$ and $c=73$. All four antichains have explicit numerical infeasibility decisions. On the 18-point ground three disjoint models with 86, 43 and 43 non-antichain orders cover the entire non-antichain remainder after packing. On 19 points the corresponding groups have 117, 58 and 59 orders. Earlier models already exclude all 17- and 20-point non-antichains at this member count, independently of degree restrictions. Thus no selected family has four or fewer saturated columns. [Earlier all-order exclusions](../broad.py) · [Four-set and leaf constraints](../../ground19/ground19.py) · [Solver receipts](runs.json.gz)

The archive also records four separate all-order exclusions for one exception and $c=67$. They test the initial 45-percent question on the normalized representative. The deletion argument in the separate frequency note gives an absolute lower bound of 75 for the second-highest incidence count in a counterexample of *any* size. Thus a runner-up frequency strictly below $45\%$ requires at least 167 members. Combining the same deletion with the finite $4/9$ frequency guarantee gives at least 72,955,523 members for a runner-up below $40\%$. [Frequency and deletion arguments](../../../../../frequency/runner-up.md)

Run the first command for the integer packing, order coverage, parameter and status checks. The second additionally uses MOSEK Fusion to regenerate the 14 inputs, including the four initial tests, and verify their model dimensions and SHA-256 hashes. A strict MOSEK certificate status together with its primal-infeasible problem status, or an explicit COPT infeasible status, is required for each input.

```sh
python3 -B check.py
python3 -B check.py --rebuild
```
