# Frankl-complete triple systems and sharp marked frequencies

The [23 December paper](../../../../research/triple-systems/) presents the classification and sharp frequencies with a self-contained verification bundle. This longer draft also covers small grounds.

The draft classifies which collections of triples force an element of their support into at least half the members of every union-closed extension. It gives the 17 inclusion-minimal configurations that suffice. The other triple systems have components of seven possible types. The paper determines the sharp infimum of the largest frequency among the marked points for each type and gives extensions approaching it. Its references credit Pulaj’s extremal theorem and earlier marked-frequency estimates. [Manuscript](morris_triples.pdf) · [LaTeX](morris_triples.tex) · [Related linear-system recognition theorem](../../../../generators/completeness/README.md)

## Consequences on fifteen points

If a counterexample has at most sixteen points, each component of the triples’ intersection graph is a path of at most three triples. Edges record one shared point, except that a single end edge may record two. Sections 7–8 exclude both four-triple paths with the integer certificates included here. Sections 8–10 extend the exclusion to seventeen points using the cited external bounds on four-set configurations.

On fifteen points this leaves **49 possible triple layers up to relabelling**, including the empty layer. One can count them by taking multisets of component types. The five permitted types use 3, 4, 5, 6 and 7 points respectively, so the total support must be at most 15. Six of the 49 types have pairwise disjoint triples (including zero triples), 13 others have only single intersections and 30 have a double intersection. The four- and five-element members remain to be considered. [List of types](patterns_15.csv) · [Separate restrictions for overlapping triples](../../fourteen/context/frankl_restrictions.md)

Two three-triple components further restrict the size of a counterexample containing them. For the path with single overlaps, Section 6 gives at least 425 members at odd sizes and 582 at even sizes. For the path with a double overlap the bounds are 473 and 660. These inequalities apply at any ground size. [Base-score verifier](verify_base.py) · [Recorded output](replay.txt)

## Reproduction and provenance

From this directory use Python 3.10 or later with assertions enabled. The checkers use the standard library.

```sh
sha256sum -c SHA256SUMS
python3 -B run_all.py
```

The replay checks the 17 certificates for Frankl-completeness, the seven sharp marked-frequency bounds with their matching constructions, both four-path exclusions, the classification data and the 15-point count. The final line is `PASS 14 triple-system checks`. The general arguments that turn these checks into theorems are in the manuscript. Build the paper by running `pdflatex -halt-on-error morris_triples.tex` twice with `components.pdf` beside the source.

The manuscript, diagram, data and original checkers were recovered from the 10 December research chat’s `frankl_proofs.zip` (SHA-256 `57aac0d003b946167e725fef1af231067df9116f49ec68c75a55f36248f86774`). The 60 hashes in this directory are the corresponding entries from its original manifest. Its companion entropy paper is already in the repository. The complete original package passed its 18 Python checks and C++ search on the workstation. The local driver above runs the triple-system checks separately. [Research chat](https://chatgpt.com/c/6b1a9a6a-a884-83e9-a810-e143c71e85da) · [Companion entropy paper](../../../deletion/frankl_general.pdf)
