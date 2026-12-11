# The 19-point antichain at 147 members

**Six conic inputs exclude the triple-free antichain order on 19 points at 147 members.** Write $Q$ for the number of four-sets. The first three inputs exclude $Q=0$, $1\le Q\le13$ and $19\le Q\le126$. The remaining inputs treat $14\le Q\le18$. One excludes minimum residual degree at most 52. The final two exclude the case in which all 19 residual degrees are 53 or 54. Every input has a strict floating-point infeasibility decision from MOSEK 12.0.1 or COPT 8.0.7. Four inputs have both decisions. [Receipts](runs.json.gz) · [Coverage checker](check.py)

Removing the empty set, 19 coatoms and top leaves $L=126$ residual rows. The maximum residual degree is $k=54$, so $q=L-k=72$ residual rows or more omit each point. At least two residual edges in each direction give minimum residual degree at least two. For $Q>0$ a chosen four-set gives an additional known Gram vector. The tuple counting a residual row uses its rank and its intersection size with this anchor. [One-four-set exporter](../anchor.py) · [Anchor incidence explanation](../anti17/README.md)

## Minimum residual degree

When the minimum residual degree is in $[r,s]$, the total number of residual incidences lies between $19r$ and $18k+s$. Summing the degrees on, or outside, any residual row $A$ gives lower bounds $r|A|$ and $r(19-|A|)$. The rank variables count those sums by adding $|A\cap B|$ and $|B\setminus A|$ over residual partners $B$.

Choose a point of minimum residual degree and reveal its coordinate first. Its degree is some integer $d\in[r,s]$, so its exact input and union-bit entropies are known functions of $d$. Reserving this coordinate in the forced-absence recurrence and minimizing over $d$ gives an added entropy lower bound. On the input with $14\le Q\le18$ and $2\le d\le52$ that bound, the rank inequalities and the exact small-output multiplicities give both solver exclusions. [One-coordinate entropy argument](../../ground18/leaf-entropy.md) · [Local multiplicities](../../output-entropy.md) · [Exporter and finite calculation](../two_points.py)

## Revealing two coordinates

For two points, let $a$ and $b$ denote their residual degrees and $c$ their common residual frequency. Their four joint bit-pattern counts are
$$
x=(L-a-b+c,a-c,b-c,c).
$$
The corresponding union counts among all ordered pairs of residual rows are
$$
y_0=x_0^2,\quad y_1=(L-b)^2-y_0,\quad y_2=(L-a)^2-y_0,\quad y_3=L^2-y_0-y_1-y_2 .
$$
These formulas allow both incomparable occupancy patterns. In the antichain, $a+b-2c\ge3$. Indeed, the full family has at least five edges in the first point's direction. Each edge contains exactly one endpoint on which the two points differ, and those endpoints are distinct. Exactly two of the discarded sets have differing bits, namely the two relevant coatoms. [Five-edge bound](../../../../rank-entropy/rank.tex)

Reserve these two coordinates for the first reveal block. Their contribution to $L^2H(X\cup X')$ is exactly $\sum y_i\log(L^2/y_i)$, with zero terms omitted. Replace the scalar estimate for their contribution to the base by this exact entropy. Subtract $4.48(2k-a-b)$ because the global degree-deficit term already charges both points. Include the cost of reserving two coordinates in the deterministic-absence recurrence. The resulting integer $g(a,b,c)$ is a rounded-down additional gain over the original lower bound and the common degree-deficit term. The checker uses independently bounded logarithms and enumerates every integer $a,b\in\{53,54\}$ with $a\le b$ and every permissible overlap. [Two-coordinate recurrence](../../ground19/comparable.py) · [Entropy and profile calculations](../two_points.py)

If some pair has $g(a,b,c)\ge225$, the model can add 225 to the unnormalized entropy lower bound. In the other case, let $T_{abc}$ count unordered pairs of coordinates with that profile. Give zero mass to profiles with $g\ge225$. Because the additional gain bound holds for each pair individually, it also holds for their average, so the model can add
$$
\binom{19}{2}^{-1}\sum_{a,b,c} T_{abc}g(a,b,c).
$$
The split uses the calculated integer scores. Fractional $T$ values in the relaxation retain every integer population arising from a family.

Seven exact identities connect the profile counts to the rank model. Below, $A,B$ range over residual rows, pairs of rows are ordered, and $h=|A\cap B|$. The left column is summed over unordered point pairs with multiplicities $T_{abc}$. The right column gives the same count using the residual rank populations and ordered pair counts. For example, squaring the common frequency $c$ chooses an ordered pair of rows containing both points, so its sum counts the point pairs in $A\cap B$.

| Point-pair statistic | Residual rank expression |
|---|---|
| $1$ | $\binom n2$ |
| $c$ | $\sum_A \binom{\lvert A\rvert}2$ |
| $c^2$ | $\sum_{A,B}\binom h2$ |
| $a+b$ | $(n-1)\sum_A \lvert A\rvert$ |
| $(a+b)c$ | $\sum_{A,B}(\lvert A\rvert-1)h$ |
| $2ab$ | $\sum_{A,B}(\lvert A\rvert\lvert B\rvert-h)$ |
| $a^2+b^2$ | $(n-1)\sum_{A,B}h$ |

The threshold branches together cover every family with minimum residual degree at least 53. MOSEK reports a primal infeasibility certificate status and primal infeasible problem status on both. COPT independently reports infeasible in the low-score branch and a numerical status in the high-score branch. Run the first command to verify the case partition and receipt statuses. The second also uses MOSEK Fusion to regenerate the six CBFs and compare their dimensions and SHA-256 hashes.

```sh
python3 -B check.py
python3 -B check.py --rebuild
```
