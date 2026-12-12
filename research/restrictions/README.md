# Restrictions and union fibres in Frankl's conjecture

Research draft for independent review, 12 December 2026. The linked project inputs refer to [Christopher D. Long's repository at 82b2e79](https://github.com/long-mathematics/frankl-union-closed-sets/tree/82b2e79995a9d424a83012a6d2f83d138ba99032).

[Manuscript](frankl-restrictions.pdf) · [LaTeX source](frankl-restrictions.tex) · [Earlier overlap bound](../full-conjecture/union-products/overlap.md) · [Replay](#replay)

## Main statements

Include the empty set. A large restriction keeps all rows contained in a fixed set of points and retains at least half of the family. In a strict counterexample, write $a$ for its number of rows and $g$ for its number of nonempty union-irreducible generators.

* The restriction satisfies $a<(2/3)2^g$, improved to $a\le(5/8)2^g$ if two generators are comparable. The proof keeps one representative per union and uses the entropy of the remaining selections to reduce the generator weights at points where they would overload the packing.
* At least two order ideals of the generator poset are missing from the representation by rows. Equation (9) gives a quantitative version.
* With [Knill's theorem](https://arxiv.org/abs/math/9409215), the full family on $t$ generators has fewer than $2^t/6$ rows. Using the [179-set draft](../finite179/README.md), it needs at least eleven generators and every large restriction needs at least eight.
* At nonempty height at most seven, a counterexample containing a triple has at most **11,017 rows and 162 distinct nonzero columns**. The [proof](height_triple.md) gives the precise upstream hypotheses. Neither the remaining range nor the case without a triple is excluded.

## Guide

* Pages 1–9 give the proposed strict two-thirds bound for the fraction of distinct unions in every restriction retaining at least half of a strict counterexample. Pages 8–9 show how the entropy of repeated selections adjusts the generator weights. The [first Python check](check_constants.py) certifies the numerical comparisons by rational arithmetic, using the positive logarithm series with a geometric remainder bound.
* Pages 10–11 address missing order ideals and the earlier principal-ideal ratio test.
* Page 12 and [finite179.md](finite179.md) prove additional constraints on a normalized 179-member minimum. The latter specifies the local pair and triple score hypotheses and the table enumeration. These are conditional restrictions on branches of the finite proof. The general 179 threshold and the 199 threshold through 15 columns have not been raised.
* Page 13 and [height_triple.md](height_triple.md) give the proposed height-seven upper bound with a triple. The Markdown file is part of the proof. It derives the inequalities used by the covering program and specifies which earlier results are assumed.

## Replay

Use Python 3.10 or later with assertions enabled. Only the standard library is needed. Run from this directory. All three comparisons should have empty output.

```sh
python3 -IB check_constants.py | diff -u constants.txt -
python3 -IB verify179.py | diff -u checks.txt -
python3 -IB check_height_triple.py | diff -u height_triple_checks.txt -
```

To typeset the note with pdfLaTeX and Latin Modern, run the following command twice.

```sh
pdflatex -interaction=nonstopmode -halt-on-error frankl-restrictions.tex
```

The scripts verify constants, tables and inequality covers. The mathematical deductions require review. This package does not include a replay of the earlier repository certificates or a formal proof. The height verifier adapts the repository's [check_triple_lines.py](https://github.com/long-mathematics/frankl-union-closed-sets/blob/82b2e79995a9d424a83012a6d2f83d138ba99032/research/feedback/check_triple_lines.py).
