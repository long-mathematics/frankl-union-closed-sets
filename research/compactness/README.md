# Noncompact extremizers for union-closed families

Christopher D. Long, 23 December 2026. [Manuscript](main.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Output](checked.txt) · [Research log](../ongoing.md)

Under review at Hexagon. [Submitted source ZIP](source.zip)

[Bruhn and Schaudt, Question 39](https://arxiv.org/pdf/1309.3297v2#page=30) asks whether every family minimizing the maximum degree for its number of sets is compact. The empty set, all four triples and the top on four points give a negative answer. All four points are essential, since deleting any one identifies two rows. The minimum maximum degree of four at size six is already recorded in their equation (15).

The stronger conclusion concerns **how often** this happens. The sizes admitting a noncompact extremizer with all points essential have lower density at least one half. If Frankl fails, eventually every optimizer is noncompact. The existence of compact optimizers at infinitely many sizes is equivalent to Frankl.

[Pulaj, Raymond and Theis, Conjecture 2.3](https://arxiv.org/pdf/1512.00083v2#page=6) asks for existence at every size. A compact optimum exists at six. Nothing here refutes their conjecture. The proof uses the jump bound attributed to Renaud by Bruhn and Schaudt, a disjoint product construction and [Reimer's theorem](https://doi.org/10.1017/S0963548302005230). The product interpolation also occurs in the [companion entropy manuscript](../frequency/conditional/). No priority is claimed for the six-set example in isolation.

Run with Python 3.10 or later, assertions enabled.

~~~sh
python3 -IB check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The script enumerates labelled families on one to four used points. The degree bound for separating families in Theorem 1 handles larger grounds for the minimality assertion. The density and equivalence proofs are analytic.
