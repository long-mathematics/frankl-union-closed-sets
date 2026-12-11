# Frankl-completeness of linear set systems

The paper proves a polynomial-size recognition criterion for explicitly listed linear set systems. The criterion gives an exact degree threshold for regular uniform systems, a sufficient average-degree test, and the maximum size of a non-Frankl-complete linear triple system on at most (n) points. The [companion paper](../../entropy/finite/fifteen/triples/) treats triple systems with arbitrary intersections and obtains sharp frequencies on their support.

Build the manuscript by running the first command twice. Run the second command to check the three exhibited linear weights, the four-triple obstruction, the radical estimates and every ordered union in the 7,371-member example.

```sh
pdflatex -interaction=nonstopmode -halt-on-error linear-frankl-completeness.tex
python3 -B verify.py --all-pairs
```

The checker uses Python 3.10 or later and the standard library. Its [expected output](verification.txt) includes 54,331,641 ordered unions. For the four-triple obstruction it takes the specified whole-petal extensions in the listed integer multiplicities and obtains a strictly negative balance at each of the nine points. Section 1 explains how to combine these counts into a single union-closed extension. The general theorems are proved in the manuscript.

## Iterating the capacity map

The [feedback note](../../research/feedback/feedback/README.md) proves that normalized iteration of the local capacity map raises the minimum coordinate ratio and lowers the maximum ratio. Starting with uniform weights, exact rational iteration certifies non-completeness of the four-triple path after five updates and completeness of the five-triple path after six. For arbitrary generator intersections, local allocation programs give the same monotonicity and a sufficient completeness criterion. General convergence remains open.

Run the independent example verifier from the repository root.

```sh
python3 -B research/feedback/feedback/verify.py
```
