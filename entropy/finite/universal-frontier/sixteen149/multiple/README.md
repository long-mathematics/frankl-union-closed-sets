# At most one triple on 16 points and 149 members

A counterexample minimizing the number of members and then the number of distinct nonzero incidence columns, with 149 members and 16 points, has **at most one triple**. The triples are disjoint at this size, so there are at most five before the rank restrictions. The initial rank certificate excluded five. The three new certificates below exclude two, three and four across all column orders. [Disjointness](../../../fourteen/context/frankl_restrictions.md) · [Initial rank screen](../../rank-screen.tsv) · [Initial certificates](../../rank-certificates.json.gz)

| Number of triples | Positive integer multipliers | Additional inequalities used |
| ---: | ---: | --- |
| 2 | 434 | Disjoint-triple completion and 27 refined trace inequalities |
| 3 | 520 | Disjoint-triple completion |
| 4 | 560 | Disjoint-triple completion |

The normalized family has one empty member, 131 nonempty residual members and 17 marked members. The completion inequalities record how many triple blocks a member meets in $0,1,2,3$ points and how many exterior points it contains. The union of a member with any selection of the triples gives another member. Counting the ways to produce it yields the earlier completion rows. [Orbit model](../../../fifteen/integer-ranks/orbits.py) · [Earlier exact verifier](../../size137/check.py)

## Refining the three-point trace

Fix one of the triples $T$ and an exterior set $E\subseteq [16]\setminus T$. The traces $B\cap T$ of members with $B\setminus T=E$ form a union-closed family. If this fibre is occupied, it contains $T$ as a trace, because $B\cup T$ is a member with the same exterior. Let $x_h$ count its traces of size $h$. The inequalities used in the two-triple certificate are
$$
x_2\le3x_3,\qquad x_1-x_2\le x_3,\qquad 2x_1-x_2\le3x_3.
$$
For an occupied fibre $x_3=1$, and every pair of distinct singleton traces forces a different doubleton trace. Thus $x_2\ge\binom{x_1}{2}$, which proves both lower bounds for $0\le x_1\le3$. In an empty fibre all counts vanish. The checker also verifies these inequalities against all three-point trace families with the required closure and top condition.

To retain information about the other triples, fix their occupancy counts $c=(c_0,c_1,c_2,c_3)$ and the number $o$ of exterior points outside all triples. Write $N_{p,o}$ for the number of family members of full triple profile $p$ with $o$ exterior points. For a trace inequality $\sum_{h=1}^3 v_hx_h\le0$, summing over choices of $T$ and exterior sets with the specified $c,o$ gives
$$
\sum_{h=1}^3 v_h(c_h+1)N_{c+e_h,o}\le0.
$$
Here $e_h$ increments component $h$. A member in that profile has exactly $c_h+1$ choices for the distinguished triple. Its exterior set is then fixed. The extra rows require no choice of a column order or of the largest member avoiding a triple.

Run `python3 -B check.py` here using the Python standard library. Gurobi selected the nonnegative multipliers. The checker rebuilds the rank, Gram, entropy, completion and trace inequalities, sums the integer coefficients and checks a strict contradiction in every case. [Checker](check.py) · [Integer multipliers](certificates.json.gz)
