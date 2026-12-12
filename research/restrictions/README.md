# Restrictions and union fibres in Frankl's conjecture

Research draft for independent review, 12 December 2026. The linked project inputs refer to [Christopher D. Long's repository at 82b2e79](https://github.com/long-mathematics/frankl-union-closed-sets/tree/82b2e79995a9d424a83012a6d2f83d138ba99032).

[Five-eighths theorem](five-eighths.md) · [Comparable generators](comparisons.md) · [Two-thirds manuscript](frankl-restrictions.pdf) · [LaTeX source](frankl-restrictions.tex) · [Earlier overlap bound](../full-conjecture/union-products/overlap.md) · [Replay](#replay)

## Main statements

Include the empty set. A large restriction keeps all rows contained in a fixed set of points and retains at least half of a strict counterexample. Write $a$ for the number of retained rows and $g$ for their number of nonempty union-irreducible generators. Count strict comparisons among those generators, including all transitive pairs.

| Comparisons | Distinct unions | Maximum $a$ when $g=8$ | Proof |
| --- | --- | ---: | --- |
| No assumption | $a<(5/8)2^g$ | 159 | [Ordered entropy of repeated selections](five-eighths.md) |
| Exactly one | $a<(21/40)2^g$ | 134 | [One strict comparison](comparisons.md#exactly-one-strict-comparison) |
| Two or more | $a\le 2^{g-1}$ | 128 | [Weighted pairs](comparisons.md#two-or-more-strict-comparisons) |

The half bound remains open for antichains and for a single comparison. The general bound keeps one representative per union and orders the remaining selection bits by the conditional entropy of the corresponding generator fibres. The proof also uses the inclusion order of the parts still missing from a sampled row.

* With [Knill's theorem](https://arxiv.org/abs/math/9409215), the full family on $t$ generators has $m<(5/32)2^t$ rows. Using the [179-set draft](../finite179/README.md), it needs at least eleven generators and every large restriction needs at least eight. For $m\ge319$, every large restriction needs at least nine.
* At $m=179$, if exactly eight generators avoid a specified point, its degree must be at least **20**, **45** or **51**, respectively, in the three rows of the table. Subtract the maximum omission count from 179. These are constraints on a putative counterexample.
* At least two order ideals of the generator poset are missing from the representation by rows. Equation (9) of the manuscript gives a quantitative version.
* At nonempty height at most seven, a counterexample containing a triple has at most **11,017 rows and 162 distinct nonzero columns**. The [proof](height_triple.md) gives the precise upstream hypotheses. Neither the remaining range nor the case without a triple is excluded.

## Can the fraction tend to zero?

The [connected-omission construction](vanishing-fraction.md) shows that even a uniform $a=o(2^g)$ estimate for connected single-point omissions would imply Frankl. Given any hypothetical counterexample it constructs omissions with $g\to\infty$ and a positive limiting fraction of distinct unions. This leaves room for improvements to the constant in the table.

## Earlier manuscript and finite arguments

* Pages 1–9 give the proposed strict two-thirds bound for the fraction of distinct unions in every restriction retaining at least half of a strict counterexample. Pages 8–9 show how the entropy of repeated selections adjusts the generator weights. The [first Python check](check_constants.py) certifies the numerical comparisons by rational arithmetic, using the positive logarithm series with a geometric remainder bound.
* Pages 10–11 address missing order ideals and the earlier principal-ideal ratio test.
* Page 12 and [finite179.md](finite179.md) prove additional constraints on a normalized 179-member minimum. The latter specifies the local pair and triple score hypotheses and the table enumeration. These are conditional restrictions on branches of the finite proof. The general 179 threshold and the 199 threshold through 15 columns have not been raised.
* Page 13 and [height_triple.md](height_triple.md) give the proposed height-seven upper bound with a triple. The Markdown file is part of the proof. It derives the inequalities used by the covering program and specifies which earlier results are assumed.

## Replay

Use Python 3.10 or later with assertions enabled. Only the standard library is needed. Run from this directory. All six comparisons should have empty output.

```sh
python3 -IB check_constants.py | diff -u constants.txt -
python3 -IB check_five_eighths.py | diff -u five_eighths_checks.txt -
python3 -IB check_comparisons.py | diff -u comparison_checks.txt -
python3 -IB check_vanishing.py | diff -u vanishing_checks.txt -
python3 -IB verify179.py | diff -u checks.txt -
python3 -IB check_height_triple.py | diff -u height_triple_checks.txt -
```

To typeset the note with pdfLaTeX and Latin Modern, run the following command twice.

```sh
pdflatex -interaction=nonstopmode -halt-on-error frankl-restrictions.tex
```

The scripts verify constants, tables and inequality covers. The mathematical deductions require review. This package does not include a replay of the earlier repository certificates or a formal proof. The height verifier adapts the repository's [check_triple_lines.py](https://github.com/long-mathematics/frankl-union-closed-sets/blob/82b2e79995a9d424a83012a6d2f83d138ba99032/research/feedback/check_triple_lines.py).
