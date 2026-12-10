# A smallest counterexample below 151 has at most one triple after normalization

**If a globally smallest counterexample has fewer than 151 members, its normalized triple layer has at most one member.** Choose the minimum first by member count, then by number of distinct nonzero incidence columns, and apply stable compression. The universal lower bound, oddness and the sixteen-point result reduce the remaining sizes to 143, 145, 147 and 149 on at least seventeen points. The prefix bound allows at most 20 points at the first three sizes and 21 at the last. All triples are disjoint in this range. The table covers every remaining branch with at least two triples. [Finite bounds and normalization](../../README.md) · [Prefix cutoffs](../../prefix/README.md) · [Triple disjointness](../../../fourteen/context/frankl_restrictions.md)

| Ground points | Triple counts verified | Odd member counts verified | Cases |
| ---: | --- | --- | ---: |
| 17 | 2–5 | 143, 145, 147, 149 | 16 |
| 18–20 | 2–6 on each ground | 143, 145, 147, 149 | 60 |
| 21 | 2–7 | 149 | 6 |

One fixed list of positive integer multipliers per ground size and triple count verifies all the member counts in its row. In total 25 lists cover 82 cases. Fifteen lists were found at 149 members by Gurobi 14.0.0 on one CPU thread. Ten come from earlier rank and completion calculations. The checker rebuilds the priced rows at every claimed member count, evaluates its own outward-rounded entropy bound, and checks a strict positive contradiction for the combined inequality. It requires only the Python standard library. The conclusion applies to a globally smallest counterexample after normalization, which supplies the smaller-projection property. [New price lists](certificates.json.gz) · [Rank-sensitive verification of transferred multipliers](../../sixteen151/structure/transfer.md) · [Earlier higher-dimensional rank certificates](../../higher-ranks/README.md) · [141-member certificates](../multiple/README.md)

## The largest member avoiding a triple

Fix one of the $J$ disjoint triples, $T$, and let $D_T$ be the union of all members disjoint from it. Every other triple is a member disjoint from $T$, so their $3(J-1)$ points all lie in $D_T$. Write $E$ for the $n-3J$ points outside all triples, and $Z_s$ for the number of choices of $T$ with $|D_T\cap E|=s$. Thus $Z_s$ is the existing cube variable at base rank $3(J-1)+s$. We choose the cube over $D_T$: every $D_T\cup H$, $H\subseteq T$, is a member. Smaller base ranks have count zero. [Full-cube lemma](../../../fourteen/context/frankl_restrictions.md#a-full-cube-above-a-disjoint-member)

Let $N_{p,b}$ count nonempty family members meeting $p_i$ triples in $i$ points and containing $b$ exterior points. Include both residual and marked members. For $h=0,1,2,3$, take the profile with $J-1$ complete triples and one further triple met in $h$ points; call it $p(h)$. Then

$$
\binom3h Z_s\le \begin{cases}N_{p(h),s},&h<3,\\ JN_{p(h),s},&h=3.\end{cases}
$$

For $h<3$ the produced row identifies $T$ as its sole incomplete triple. Its trace on $T$ also identifies $H$. When $h=3$ a produced row can serve up to $J$ focal triples. [Profile rows and independent multiplicity check](triple_bases.py)

If $p_0>0$, a member in profile $(p,b)$ can choose any of its $p_0$ missed triples as $T$. For fixed $T$ it lies in $D_T$. Put $q=(p_0-1,p_1,p_2,p_3)$. Choosing the interior traces on the other $J-1$ labelled triples and then choosing the exterior part gives

$$
p_0 N_{p,b}\le \frac{(J-1)!}{\prod_i q_i!}\,3^{q_1+q_2}\sum_s \binom{s}{b}Z_s.
$$

The checker independently enumerates the profile multiplicities by appending each possible three-bit mask. Summing across all rank-$a$ disjoint rows gives a related bound with right-hand side $\sum_s c_a(3(J-1)+s)Z_s$, where $c_a(r)$ is the existing upper bound on the number of rank-$a$ members on $r$ points, or $\binom ra$ where the trivial bound suffices. [Local rank capacities](../../../rank-extension/check.py)

Two earlier facts supply the other new priced rows. At these sizes each triple point is an isolated component of the compressed column order. A marked row omitting a triple point therefore omits exactly that point, and every other marked row contains all $J$ triples. Also, for any point outside $T$ at least $K=\max(14,\lceil(22(n-3)+30)/23\rceil)$ nonempty members disjoint from $T$ omit it. If $d$ nonempty members avoid $T$, their family with the empty set is union-closed on fewer points. Some point occurs at least $(d+1)/2$ times there and at most $d-K$ times, so $d\ge2K+1$. Summing over $T$ gives $\sum_{p,b}p_0N_{p,b}\ge J(2K+1)$. [Isolation theorem](../../sixteen151/structure/leaf_cubes.md) · [Exterior omissions](../../../fifteen/avoidance/README.md)

Run the first command from this directory to verify all 82 cases. The second verifies the 19 branches needed at 143 members. [Verifier](check.py)

```sh
python3 -B check.py
python3 -B check.py --members 143
```
