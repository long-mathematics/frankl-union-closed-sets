# Union-closed events of probability at least half on a biased cube

[Paper](main.pdf) · [Source](main.tex) · [Bundle](source.zip) · [Checks](check.py) · [Output](checked.txt) · [Ongoing research](../../ongoing.md)

Research draft for independent review, 26 December 2026.

Start with independent bits of probabilities $p_i\in[0.47,0.5]$. Let $F$ be a union-closed event with probability at least one half. If conditioning on $F$ raises no marginal, the only possibilities are

* the whole cube,
* the event that one particular bit is zero, or
* the event that two particular bits agree.

In particular, for a common bias $p$ in the stated range, the largest possible probability of a proper event that uses every coordinate and raises no marginal is $p^2+(1-p)^2$ in dimension at least two. The equality case is unique up to relabelling. If all the points are used and have distinct incidence columns, every proper event of probability at least half strictly raises some marginal.

The comparison with [Gendler, Theorem 2.5](https://arxiv.org/pdf/2504.13347v3#page=4) uses the inclusion probability $p_i$ after complementing the event. The draft combines a weighted form of Reimer’s rising map, a count of missing sets with two uncovered points and an estimate for integer first differences. The starting bits must be independent. The result does not extend the unrestricted frequency guarantee or replace the [ordinary density theorem](../../../density/).

## Verification

From this directory or an extraction of the bundle, run

~~~sh
python3 -IBS check.py | diff -u checked.txt -
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The standard-library checker verifies the scalar inequalities using rational bounds, including the trigonometric and logarithmic estimates. It also tests all 405,192 pairs of a labelled union-closed family on one through four points and a vector of biases from $\{0.47,0.49,0.50\}$. This includes empty families. These tests supplement the proof in arbitrary dimension. The clean build and replay passed. The draft and software were prepared with AI assistance.
