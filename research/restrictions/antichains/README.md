# Antichains in large restrictions of union-closed families

[Manuscript](frankl-antichains.pdf) · [LaTeX source](frankl-antichains.tex) · [All restriction results](../README.md)

Research draft of 12 December 2026. The [earlier restriction results](https://github.com/long-mathematics/frankl-union-closed-sets/tree/092d5173a0d7842083b21df90e3c4fe36521522d/research/restrictions) supply the historical context. The manuscript includes the mathematical arguments it uses.

For a restriction retaining at least half the rows of a strict counterexample, include the empty row and assume the nonempty union-irreducible generators form an antichain. The first theorem bounds the proportion of distinct unions by strictly less than $59/100$. The second gives the strict half bound under either of two explicit hypotheses on the traces on points appearing in at least three generators. The first trace condition allows up to two exceptional generators per component. Section 12B gives a more general sufficient condition. The [subsequent graph argument](../degree-two/README.md) handles the case of all traces empty and gives a mixed case in Section 8. The general half bound remains open.

## Replay

Run these commands from this directory. Python 3.10 or later with assertions enabled suffices. Only the standard library is needed.

~~~sh
set -e
python3 -IB check_pairs.py > actual_pairs.txt
python3 -IB check_triples.py > actual_triples.txt
python3 -IB check_large.py > actual_large.txt
python3 -IB check_high_classes.py > actual_high_classes.txt
diff -u pair_checks.txt actual_pairs.txt
diff -u triple_checks.txt actual_triples.txt
diff -u large_checks.txt actual_large.txt
diff -u high_class_checks.txt actual_high_classes.txt
~~~

All four comparisons should be empty.

| Check | Purpose |
| --- | --- |
| check_pairs.py | Entropy cost, joint-event split, tangent and ordered correction in Sections 2, 5 and 6 |
| check_triples.py | Three-label probability estimates and simplex subdivision in Sections 7 and 8 |
| check_large.py | Relative entropy tangents, preorders on four and five labels, larger masks and the analytic inequalities in Section 12A |
| check_high_classes.py | Exact hit-pattern counts and entropy comparisons for Section 15 |

The first and third checks use bounds.py, adapted from the repository's five-eighths verifier. The numerical certificates support the mathematical reductions in the manuscript. The reductions require separate review.

## Typeset

Use pdfLaTeX with the Latin Modern fonts, AMS packages, microtype, xcolor, fancyhdr, array, geometry and hyperref.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error frankl-antichains.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error frankl-antichains.tex
~~~
