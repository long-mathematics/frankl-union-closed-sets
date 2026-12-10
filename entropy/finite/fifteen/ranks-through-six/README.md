# At least 55 members of sizes three through six on fifteen points

Suppose a finite union-closed counterexample has exactly fifteen distinct nonzero incidence columns. Identify equivalent columns before measuring set sizes, and let $f_j$ count distinct members of size $j$. Using Frankl’s conjecture through fourteen points,

$$
f_3+f_4+f_5+f_6\ge55.
$$

Normalize as on pp. 2–3 of the rank paper. Adding the empty set, removing an inclusion-minimal nonempty row in the parity reduction, and moving a row upwards in a compression cannot increase the number of nonempty members of size at most six. The resulting counterexample has exactly fifteen points by the fourteen-point theorem and has $m\ge143$ members by the rank paper. Removing the empty set, the top and each of the fifteen distinct maximal avoiding members leaves $L=m-17\ge126$ residual members. [Rank paper, pp. 2–3 and 10–11](../../rank-entropy/frankl_rank_entropy.pdf) · [Fourteen-point replay](../../fourteen/README.md)

Use the rank paper’s compressed interval relaxation with the same raw counts $P_a,Q_a$ for residual and marked members. Add two valid inequalities. The rank paper gives $\sum_{a=3}^5(P_a+Q_a)\ge30$. On every interval with upper endpoint $h\le213$ the family has at most 230 members, so the overlap theorem forces the triples to be disjoint. This gives $P_3+Q_3\le5$. On the other intervals use $P_3+Q_3\le7$, which follows from Pulaj’s extremal three-set theorem on fifteen points. All these bounds apply to the normalized counterexample. [Rank certificates](../../rank-entropy/README.md) · [Overlap argument](../../fourteen/context/frankl_restrictions.md) · [Pulaj, Corollary 12](https://arxiv.org/abs/1903.02317)

Set $T=\sum_{a=3}^6(P_a+Q_a)$. For a nonnegative integer combination $c\cdot x\le B$ of the relaxation rows and a positive integer $D$, let $b$ be the coefficient vector of $c\cdot x+DT$. Every variable is in $[0,h+15]$ except the auxiliary variable fixed at zero. With that variable omitted,

$$
T\ge\frac{(h+15)\sum_i\min(0,b_i)-B}{D}.
$$

The eleven certificates cover $126\le L\le32768$. The smallest lower bound is greater than $54.16639$, on $126\le L\le150$. Integrality of $T$ yields the claim. Neither the small-member count nor the triple bounds imply it alone.

Run `python3 -B check.py` from this directory using Python 3.10 or later with assertions enabled. The verifier reconstructs the existing rank inequalities and checks the multipliers with exact rational arithmetic. Gurobi supplied candidate multipliers during discovery. The [rank replay](../../rank-entropy/README.md#reproduction) checks the trace-profile and smaller-family inputs. [Integer certificates](duals.json) · [Recorded output](replay.txt)
