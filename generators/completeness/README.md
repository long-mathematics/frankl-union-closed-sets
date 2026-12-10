# Frankl-completeness of linear set systems

The six-page draft is a standalone note for review. Build it with
`tectonic linear-frankl-completeness.tex` or a current LaTeX installation.

Run `python3 verify.py --all-pairs` with Python 3.10 or later and assertions enabled.
No external packages are required. Omitting the flag skips only the full union
closure check of the 7,371-row example. The expected output is in verification.txt.

The negative tests give integer multiplicities for whole-petal extensions,
in increasing order of the centers. Their weighted signed counts are negative
at every old point. See the first section for the construction of one joint
witness by adding tags and repeating the list as needed.

The script checks finite examples and arithmetic. The general results and
the structural reductions require mathematical review.
