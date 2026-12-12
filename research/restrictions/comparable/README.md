# Comparable generators in large restrictions of union-closed families

[Manuscript](frankl-strict-half.pdf) · [LaTeX source](frankl-strict-half.tex) · [All restriction results](../README.md)

Research draft for independent review, 12 December 2026.

If a restriction retaining at least half of a strict counterexample has any comparable pair among its $g$ nonempty union-irreducible generators, it has strictly fewer than $2^{g-1}$ distinct unions. The empty row is included. This excludes equality. The [antichain draft](../antichains/README.md) treats the remaining case under additional hypotheses.

The proof builds on the [Frankl project's restriction notes at revision 092d517](https://github.com/long-mathematics/frankl-union-closed-sets/tree/092d5173a0d7842083b21df90e3c4fe36521522d/research/restrictions). It includes the reduction, the entropy argument and the cases for multiple comparisons. The main new argument is in Sections 3–11. The checker is self-contained and uses arithmetic routines adapted from the earlier five-eighths verifier.

## Exact numerical checks

Run from this directory with Python 3.10 or later, without optimization. Only the standard library is needed.

~~~sh
python3 -IB check_half.py > actual.txt
diff -u half_checks.txt actual.txt
~~~

The checker bounds logarithms, square roots and entropy by rational intervals. It covers every parameter value in the stated pair and triple domains, and every required core preorder at sizes four and five. It does not check the logical steps that reduce the theorem to those inequalities.

## Optional independent test of the combinatorial counts

~~~sh
c++ -std=c++17 -O2 -Wall -Wextra -pedantic check_small.cpp -o check_small
./check_small > small_actual.txt
diff -u small_checks.txt small_actual.txt
~~~

There are three labelled ordinary generators and the two chain members A and B. Fix the first two or all three ordinary generators as a maximal mask. Include one point with that mask and try all possible subsets of the other allowed nonzero masks. A mask containing A must contain B, and no strict superset of the distinguished mask is allowed. Repeated masks can be identified without affecting the number of unions or any point omission count.

The program retains connected patterns with the specified comparison as the only one and at least 16 distinct unions. This needs no assumption that the families are counterexamples. For each difference it uses the least omission count over all points of the difference as an upper bound on its containment probability multiplied by the number of rows. It tests the two alternatives in Section 6 and the three partial sums in Section 10. The pair enumeration covers 131,072 patterns and retains 82,230, including 48 in the special B-only case. The triple enumeration covers 1,048,576 patterns and retains 708,175. These finite tests are additional checks on the reasoning and do not replace the proof for arbitrary generator counts.

## Manuscript

Use pdfLaTeX with Latin Modern. Run twice for the bookmarks.

~~~sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error frankl-strict-half.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error frankl-strict-half.tex
~~~

Both transcript comparisons should be empty. The proof is a research draft and has not been formally verified.
