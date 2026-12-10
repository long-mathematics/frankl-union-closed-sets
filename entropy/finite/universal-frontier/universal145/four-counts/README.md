# Eleven inputs for the 18-point, 143-member triple-free case

Let $q$ be the number of four-sets. Every four-set is residual because all omission marks have size at least eight. If $\ell\le q\le h$, summing the ordered residual–marked four-set pairs in marked rank $b$ gives $qS_b$. Bound that sum between $\ell S_b$ and $hS_b$, and impose the analogous bounds on residual pairs and on the four-set population conditional on each star order. Finally let $Q$ be the number of ordered pairs of four-sets, including diagonal pairs, so $Q=q^2$. Two further linear inequalities are
$$
Q\le(\ell+h)q-\ell h,\qquad Q\ge(2j+1)q-j(j+1)\quad(\ell\le j<h,\ j\in\mathbb Z).
$$
They follow from $(q-\ell)(q-h)\le0$ and integrality of $q$. The conditional marked Gram, local union profiles, leaf counts and packing exclusions are the ones used in the earlier 66-input proof. [Base model and independent subdivision](../../universal143/next-zero18/README.md) · [Additional linear inequalities](windows.py)

One input each covers all 173 packing survivors at $q=0$–$13$, $14$–$15$, $16$, $17$, $19$–$22$, $23$–$26$, $27$–$30$, $31$–$34$, and $35$–$123$. At $q=18$ two inputs divide the 173 orders into groups of 86 and 87. The total is eleven inputs covering every one of the 21,452 order–count pairs. Strict COPT or MOSEK infeasibility on each input is numerical evidence. Run `python3 -B check.py` to check statuses and coverage, or `python -B check.py --rebuild` using MOSEK Fusion to verify all eleven input hashes. [Solver records](runs.json.gz) · [Checker](check.py)
