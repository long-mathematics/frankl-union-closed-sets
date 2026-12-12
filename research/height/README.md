# Pair closures and Frankl at bounded height

Research drafts, 11–12 December 2026. The mathematical arguments and software were prepared with AI assistance and are available for independent review. The unrestricted conjecture, including the unrestricted seven-level case, remains open in this work.

Height counts the nonempty members of a longest strict inclusion chain, including both endpoints. The strict-majority formulation assumes the empty member is absent; removing it before applying a theorem gives the ordinary at-least-half conclusion by integrality.

## Results

- [Height seven with a triple](../feedback/triple-lines.md) gives an upper bound of 20,737 members and 303 distinct nonzero incidence columns for a strict counterexample containing a three-element member. It sharpens the [earlier rank argument](../feedback/triple-rank.md) by pairing supersets of a line with rows that must inherit their traces. [Rational checks](../feedback/triple_lines_checks.txt)

- For a counterexample minimized at height at most seven, the [five-edge restriction](../full-conjecture/projection/five-edges.md) forces rank four for some pair closure whenever a coordinate deletion merges exactly five pairs. That projection has exactly two points at half frequency. The [completion test](../full-conjecture/projection/completion.md#5-if-minimality-is-restricted-to-height-seven) then forces a chain of eight nonempty members after completing any maximal defective base. With all pair ranks at most three, every deletion in such a minimum merges at least six pairs.
- [Five-point lines](five-lines.md) extends the seven-level result when all complementary pair closures have rank two and at most five points. The [local version](local-lines.md) allows longer lines outside four specified configurations. [Five-point arithmetic check](check_five.py) · [Local arithmetic check](check_local_lines.py)
- The [five-column test](../full-conjecture/entropy-cubes/profiles.md#3-the-five-column-test-at-height-seven) applies to height-seven candidates with at least $2^{29}$ nonempty members. Every five distinct columns must contain a pair omitted together on at least a fifth of the nonempty members. Every pair at that frequency has complementary closure of rank at most three.

- The [fixed-height cutoff](../full-conjecture/entropy-cubes/cutoff.md) gives an upper bound on counterexample size at every height and a limiting frequency strictly above half at bounded height. At height seven, [counting low-rank generators](../full-conjecture/entropy-cubes/trimming.md) reduces the upper bound to fewer than $2^{32}$ nonempty members. [Exact checks](../full-conjecture/entropy-cubes/trimming_checks.txt) The [chain and projection bounds](../full-conjecture/entropy-cubes/supersets.md) also apply at growing heights.

- [Triple support and height](../feedback/triple-support.md#disjoint-members-need-four-nonempty-levels) shows that in any seven-level counterexample the nonempty members disjoint from a given triple have height exactly four and cover its entire exterior. All eight subsets of the triple must be closed in the complementary family. [Local arithmetic](../feedback/check_support.py)

- [New seven-level transfer](seven-lines.md) proves the claim when every pair generates a line of at most four points in the complementary family. The proof permits arbitrarily many such lines through one point. It combines all possible choices of a third generator and counts lines meeting a rank-three core. [Arithmetic check](check_transfer.py)

- [Six-level manuscript](frankl-height-six.tex), Theorem 1: Frankl holds for at most six nonempty levels, without a degree or ground-size bound. The proof transfers missing pair-closure lifts to surplus lifts at the same upper member. Theorem 5 gives an arbitrary-height sufficient condition: after identifying equal incidence columns, in the complementary intersection-closed family, adjoining one point increases rank by one throughout each closed interval having two successive strict supersets. Proposition 6 identifies a necessary configuration in a counterexample: a properly pair-generated closure with a missing lift, upper rank at least six, at least three exterior generators, and failure of unit rank growth below the upper member. Proposition 7 rules out fixed signed polynomials preserving positive semidefiniteness of normalized avoidance matrices on all Cartesian powers of a family with a nonconstant incidence column.
- [Seven-level manuscript](frankl-height-seven.tex), Theorem 1: Frankl holds at seven nonempty levels if the exceptional-pair graph has maximum degree at most three. A pair is exceptional when its complement is absent from the empty-set-free union-closed family on the reduced ground. The count transfers surplus between upper members and accounts for undefined joins; it permits triangles and four-cliques in the exceptional graph. The rank-six example in the manuscript shows why the earlier count at a single upper member is insufficient.
- Theorem 6 of the seven-level manuscript: for a strict-majority counterexample at seven levels on $n\ge96$ distinct columns, writing $d$ for the number of exceptional pairs and $k=\max(3,\lfloor n/48\rfloor)$, we have $d>k(n-24(k+1))$. For $n\ge144$, this gives $d>n(n-48)/96$. If every closed set of rank at most two contains at most two points, the stronger bound $d>31n^2/512-161n/32$ holds for $n\ge96$.
- Theorem 8 of the seven-level manuscript: in any strict-majority counterexample, let $R\ge5$ upper-bound the maximum rank of the complementary family. For a closed member $K$ of rank at least $R-3$, the sum of the sizes of its principal ideal and principal filter (both including $K$) is strictly less than $m/2+2$. Every singleton closure has rank at most $R-4$. Thus at seven levels three strictly nested distinct incidence columns are impossible.

The earlier [coordinate-deletion argument](../../sparse/height.md) gives independent necessary conditions. The [regular linear generator refinements](../../generators/two-laws/refinements/README.md) from the same research are stored with the generator proofs, not repeated here.

## Build and checks

Use a standard TeX Live installation. Run pdfLaTeX twice on each manuscript for cross-references, for example:

```sh
cd research/height
pdflatex -interaction=nonstopmode -halt-on-error frankl-height-six.tex
pdflatex -interaction=nonstopmode -halt-on-error frankl-height-six.tex
pdflatex -interaction=nonstopmode -halt-on-error frankl-height-seven.tex
pdflatex -interaction=nonstopmode -halt-on-error frankl-height-seven.tex
```

From the repository root, run `bash research/height/check.sh` with Python 3.10 or later, assertions enabled. All scripts use the standard library.

| Diagnostic | Recorded output | Scope |
| --- | --- | --- |
| [check_intervals.py](check_intervals.py) | [checks6.txt](checks6.txt) | 12,625 five-point intervals containing bottom, top, singletons and pairs; local transfers and two examples |
| [checks7.py](checks7.py) | [checks7.txt](checks7.txt) | 220 admissible four-point intervals and 18 constructed examples, tested in two tie orders; assumes applicable core size bound |
| [checks_lines.py](checks_lines.py) | [checks_lines.txt](checks_lines.txt) | Lines of sizes three and four, overlapping contributions, 2,639 capped integer partitions, set-pairs example with 20 triples, rank-three core arithmetic |
| [checks_bounds.py](checks_bounds.py) | [checks_bounds.txt](checks_bounds.txt) | Numerical estimates and 641 four-point intersection-closed systems with bottom and singletons and rank at most three; the ambient-family argument excludes equality |

These are finite local diagnostics. The height proofs do not depend on their enumeration, and the checks do not mechanically verify the full arguments or exhaust all families of bounded height.
