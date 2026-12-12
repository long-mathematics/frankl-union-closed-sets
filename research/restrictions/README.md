# Restrictions and union fibres in Frankl's conjecture

Research drafts for independent review, 12 December 2026. [Project results](../../RESULTS.md) · [Replay](#replay)

## Main statements

Include the empty set, adjoining it before counting. In a strict counterexample every point occurs in fewer than half of the $m$ rows. Fix a set of points and retain exactly the rows contained in it. A restriction is **large** if its size $a$ satisfies $a\ge m/2$. Let $g$ count its nonempty union-irreducible generators. Of the $2^g$ selections, keep one per distinct union. The other $2^g-a$ selections repeat unions.

| Hypothesis on a large restriction | Distinct unions | Maximum $a$ at $g=8$ | Proof |
| --- | --- | ---: | --- |
| None | $a<(59/100)2^g$ | 151 | Combine the antichain and comparable cases |
| At least one comparable pair | $a<2^{g-1}$ | 127 | [Manuscript](comparable/frankl-strict-half.pdf) · [Source and checks](comparable/README.md) |
| Antichain | $a<(59/100)2^g$ | 151 | [Manuscript](antichains/frankl-antichains.pdf) · [Source and checks](antichains/README.md) |
| Antichain satisfying a trace test below | $a<2^{g-1}$ | 127 | [Sections 12–15](antichains/frankl-antichains.tex) · [Degree two and mixed case](degree-two/README.md) |

The general strict half bound remains open for antichains. More than 41% of selections repeat unions in every large restriction. The antichain proof uses entropy on private points to strengthen the packing when the nonprivate parts of generators are nested.

## High traces

A point is high if it belongs to at least three generators of the restriction. A generator's high trace consists of its high points. Join generators when they intersect. Each connected component can use any one of these tests independently.

1. **Exceptional generators.** Set aside at most two generators, keeping the original traces fixed. All remaining traces must be nonempty and pairwise incomparable. Equivalently, the number of empty traces plus the minimum vertex cover size of the comparability graph on nonempty traces is at most two. Equal traces count as comparable. Section 12B also gives a fractional criterion.
2. **Repeated traces.** All traces are nonempty. Group generators with equal traces. Each class has at least three generators, and each class of size three to five shares a high point with another class.
3. **All traces empty.** Every point belongs to at most two generators. The [graph proof](degree-two/README.md) gives the strict half bound for every such restriction. The [grouped argument](../full-conjecture/union-products/graph-restrictions/pendants/) excludes the restriction altogether, including the case of comparable generators.
4. **Mixed traces.** The nonempty traces are pairwise incomparable, and the graph induced by generators with empty traces admits a fractional perfect matching. See [Section 8](degree-two/README.md#8-an-extension-to-mixed-components).

## Consequences

* Omitting a point belonging to $d$ of the full family's $t$ generators leaves exactly the $t-d$ avoiding generators, since a retained row uses only retained generators in any factorization. Thus $m/2<a<(59/100)2^{t-d}$. By [Knill's degree-two theorem](https://arxiv.org/abs/math/9409215), some $d\ge3$, giving $m<(59/400)2^t$.
* The [incidence-mask argument](../full-conjecture/generator-masks/README.md) gives at least twelve generators independently of the size bounds. With the [203-set bound](../finite203/README.md), the [three-point extension](../full-conjecture/generator-masks/twelve.md) gives at least thirteen in total. Each large restriction needs at least eight. For $m\ge303$ every large restriction needs at least nine. For $m\ge255$ an eight-generator large restriction must be an antichain.
* At $m=179$, a point avoided by exactly eight generators has degree at least **28**, or **52** whenever a strict half criterion applies. Subtract 151 or 127 from 179. The lower bounds on the size of a counterexample are unchanged.
* At least two order ideals of the generator poset are missing from the representation by rows. Equation (9) of the [two-thirds manuscript](frankl-restrictions.pdf) gives a quantitative version.
* At nonempty height at most seven, a counterexample containing a triple has at most **11,017 rows and 162 distinct nonzero columns**. The [proof](height_triple.md) gives the precise upstream hypotheses. Neither the remaining range nor the case without a triple is excluded.

## Can the fraction tend to zero?

The [connected-omission construction](vanishing-fraction.md) shows that even a uniform $a=o(2^g)$ estimate for connected single-point omissions would imply Frankl. Given any hypothetical counterexample it constructs omissions with $g\to\infty$ and a positive limiting fraction of distinct unions. This leaves room for improvements to the constant in the table.

## Earlier manuscript and finite arguments

The [two-thirds manuscript](frankl-restrictions.pdf) and its [LaTeX source](frankl-restrictions.tex) precede the [five-eighths argument](five-eighths.md) and [earlier comparisons](comparisons.md). The table above gives the strongest bounds in these notes.

* Pages 1–9 give the proposed strict two-thirds bound for the fraction of distinct unions in every restriction retaining at least half of a strict counterexample. Pages 8–9 show how the entropy of repeated selections adjusts the generator weights. The [first Python check](check_constants.py) certifies the numerical comparisons by rational arithmetic, using the positive logarithm series with a geometric remainder bound.
* Pages 10–11 address missing order ideals and the earlier principal-ideal ratio test.
* Page 12 and [finite179.md](finite179.md) prove additional constraints on a normalized 179-member minimum. The latter specifies the local pair and triple score hypotheses and the table enumeration. These are conditional restrictions on branches of the finite proof. The general 179 threshold and the 199 threshold through 15 columns have not been raised.
* Page 13 and [height_triple.md](height_triple.md) give the proposed height-seven upper bound with a triple. The Markdown file is part of the proof. It derives the inequalities used by the covering program and specifies which earlier results are assumed.

## Replay

Follow the [comparable-generator replay](comparable/README.md#exact-numerical-checks), [antichain replay](antichains/README.md#replay) and [graph replay](degree-two/README.md#reproduction-and-scope) in their respective subdirectories. All three require only the Python 3.10+ standard library with assertions enabled. An optional independent enumeration for the first draft uses C++17.

For the earlier proofs and finite arguments run the following from this directory. All six comparisons should have empty output.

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
